from __future__ import annotations
import numpy as np
import cv2 as cv2
import traceback
import time
from fasimo.vehicle import ODDRule
from fasimo.vehicle.sensors.geomap import geomapSensor, GeomapStreetType
from fasimo.vehicle.sensors.tachometer import TachometerSensor
from fasimo.vehicle.sensors.gps import  GPSSensor, GPSDatum
from fasimo.vehicle.sensors.camera import CameraSensor
from fasimo.vehicle.sensors.odometer import OdometerSensor
from fasimo.vehicle.assistants.acc import ACCAssistant
from fasimo.vehicle.components.indicator import IndicatorLight
from fasimo.vehicle.components.display import ImageDisplay
from fasimo.vehicle.sensors.camera import CameraDummy
from fasimo.nn.engines.tfcnn import TFCNNInferenceEngine
from fasimo.nn.engines.yolov5 import YoloV5InferenceEngine
from fasimo.vehicle.sensors.radardistance import RadarDistanceSensor
from fasimo.vehicle.sensors.clock import ClockSensor
from fasimo.vehicle.sensors.weather import WeatherSensorDummy, WeatherSensor
from .studi_sort import Sort
from .studi_util import clampi

# *************************************************************************************************
# * Diese Datei einhält die hauptfunktionen für das ADAS, dazu zählt eine setup-methode           *
# * welche das system initialisiert (z.B. Daten lädt und initiale werte setzt) sowie die          *
# * update Methode welche einmal pro Bild ausgeführt wird. Diese beiden Methoden bekommen         *
# * als erste Eingabe das studi ADAS system sowie alle Systeme von denen es abhängig ist          *
# * also benachbarte eingangs und ausgangs Systeme. Die Namen und Typen verhalten sich            *
# * hierbei so wie im setup (siehe studi_setup.py) festgelegt.                                    *
# *************************************************************************************************

SIGN_SPEED_MAPPING = {
    0: 20,    # Speed limit (20km/h)
    1: 30,    # Speed limit (30km/h)
    2: 50,    # Speed limit (50km/h)
    3: 60,    # Speed limit (60km/h)
    4: 70,    # Speed limit (70km/h)
    5: 80,    # Speed limit (80km/h)
    6: None,  # End of speed limit (80km/h) - aufheben
    7: 100,   # Speed limit (100km/h)
    8: 120,   # Speed limit (120km/h)
    32: None, # End of all speed and passing limits - aufheben
}

CONFIDENCE_THRESHOLD = 0.6
MIN_STABLE_FRAMES = 3

 # F.18 Daytime Check
def get_hour(clk_sensor):
    clk_datum = clk_sensor.read()
    return time.gmtime(clk_datum.seconds_after_epoch).tm_hour
       
def setup(
    adas:"StudiADAS",
    acc: ACCAssistant,
    tachometer: TachometerSensor,
    cnn:TFCNNInferenceEngine,
    yolo:YoloV5InferenceEngine,
    clock: ClockSensor, 
    dist_radar: RadarDistanceSensor,
    map: geomapSensor,      
    weather: WeatherSensor,
    **kwargs) -> None:
    
    # Laden der NN gewichte 
    cnn.load("Weights/alexnet/") # tragen sie hier ihr netzwerk ein, legen sie label.csv parallel dazu ab!
    yolo.load("Weights/gtsrb_reduced_yolov5n6/") # sie können unterschiedlich leistungsstarke netzwerke verwenden
    
    # Konfigurieren des ACC (anpassen der Geschwindigkeit)
    acc.set_active(True)
    acc.set_target_speed(50)
    
    # Konfigurieren des ODD
    # Hier können positive und negative regeln hinzugefügt werden
    # add_positive(name, system, condition) - alle müssen erfüllt sein damit ODD eingehalten
    # add_negative(name, system, condition) - falls eine verletzt ist ODD verlassen
    adas.odd.add_positive(ODDRule("speed", tachometer, lambda v: v.read().speed_in_kmh < 130))
    #adas.odd.add_negative(ODDRule("too_slow", tachometer, lambda g: g.speed < 50.0))  #Eventuell zu niedrig

    # Highway Only  - Getestet, klappt
    adas.odd.add_positive(ODDRule("highway", map, lambda g: g.read().street_type.name == "highway")) #Gab nur highway in geomap, Rest aus ODD Spezifikation konnte nicht umgesetzt werden

   
       
    # ODD Regel: Tagfahrzeit (z.B. 06:00 - 20:00 Uhr) für F.18 
    adas.odd.add_positive(ODDRule("daytime", clock, lambda c: 6 <= get_hour(c) <= 20))#Geht
    
    # F.5, F.14 (Check Germany)
    adas.odd.add_positive(ODDRule("germany", map, lambda g: g.read().country_code.lower() == "de"))#Getestet klappt
    adas.odd.add_positive(ODDRule("no_snow", weather, lambda g: g.read().snowfall == False)) #Getestet geht
    adas.odd.add_positive(ODDRule("no_rain", weather, lambda g: g.read().rain == False))#Nicht einstellbar
    adas.odd.add_positive(ODDRule("no_fog", weather, lambda g: g.read().relative_humidity < 95.0))    #Getestet klappt
    adas.odd.add_positive(ODDRule("calm_weather", weather, lambda w: w.read().wind_speed_kmh < 30.0))  #Getestet klappt
    #Nicht möglich/Nicht abgedeckt: Sichtbarkeit Kamera und Stau 
    #Sichtbarkeit aber mit Wetter halbwegs abgedeckt
    #Stau mit Geschwindigkeit halbwegs
    adas.sort_tracker = Sort()
    adas.tracker_probabilities = {}
    adas.tracker_frames = {}
    
def update(
    adas:"StudiADAS",
    cnn:TFCNNInferenceEngine,
    yolo:YoloV5InferenceEngine,
    gps:GPSSensor,
    acc: ACCAssistant,
    indicator:IndicatorLight,
    camera:CameraSensor,
    tachometer: TachometerSensor,
    dist_radar: RadarDistanceSensor, # F.3
    dashboard: ImageDisplay,
    diagnostic: ImageDisplay, **kwargs) -> None:

    # 1. CHECK ODD STATUS (F.5)
    if not adas.odd.is_satisfied():
        acc.set_active(False)
        indicator.turn_on() # Warn driver (F.21)
    else:
        # Re-activate if ODD is OK 
        if not acc.is_active():
            acc.set_active(True)
        indicator.turn_off()

    # Bild von Kamera lesen, Bilddaten liegen im BGR8 format vor (opencv kompatibel)
    camera_bgr8 = camera.read().bgr_data
    if camera_bgr8 is None:
        camera_bgr8 = CameraDummy.make_test_image()
        camera_bgr8 = np.expand_dims(camera_bgr8, axis=0)

    # YOLO Filtern
    raw_detections = yolo.predict(camera_bgr8[0])[0]
    detections = [d for d in raw_detections if d.conf > 0.6]

    # Edge Filter (weil mich die Tracker nicht mögen)
    img_h, img_w = camera_bgr8.shape[1:3]
    margin = 10
    clean_detections = []
    for d in detections:
        x0, y0, x1, y1 = d.xyxy
        
        is_touching_edge = (x0 < margin) or (x1 > img_w - margin)

        if not is_touching_edge:
            clean_detections.append(d)

    # Sollte jetzt sauber sein
    detections = clean_detections
    
    # Simple Erkennung von Verkehrszeichen
    drawbox = []
    object_permanence = adas.sort_tracker.update(detections)

    display_label = "Nichts da"

    # Aktive ID's sammeln
    current_frame_ids = set()

    # Variable für Speed Limit
    detected_limit = None
    detected_limit_candidates = []
    
    if len(detections) > 0:
        # Gehe durch die Detektions und die zugeordneten Tracker-IDs
        for i, detect in enumerate(detections):
            # 'detect' enthält die ausgaben von yolo5, darunter:
            # xyxy  - die position und ausdehnung der bounding box
            # conf  - die vom model zurückgegeben 'sicherheit'
            # clazz - nummer der erkannten klasse
            # label - name der erkannten klasse
    
            if i >= len(object_permanence):
                break
    
            # Holen der Tracker-ID für die aktuelle Detektion
            tracker_id = object_permanence[i]
            current_frame_ids.add(tracker_id)
            
            x0, y0, x1, y1 = detect.xyxy
            h_img, w_img = camera_bgr8.shape[1:3]
            y0_c = max(0, int(y0))
            y1_c = min(h_img, int(y1))
            x0_c = max(0, int(x0))
            x1_c = min(w_img, int(x1))
    
            sign_image = camera_bgr8[0][y0_c:y1_c, x0_c:x1_c]
            
            # manche erkennungen sind leer (breite | höhe = 0) diese führen zu fehlern deshalb verwerfen
            if sign_image.size == 0:
                continue
            
            # hier wird das erkannte Bild ausgeschnitten und auf 32x32 skaliert   
            sign_image = cv2.cvtColor(sign_image, cv2.COLOR_BGR2RGB)
            sign_image = cv2.resize(sign_image, (32, 32))
            sign_image = sign_image.astype(np.float32) / 255.0
            sign_image = np.expand_dims(sign_image, axis=0)
            
            # aufrufen des TSR netzwerkes
            cls_1hot = cnn.predict(sign_image)      
            
            if tracker_id not in adas.tracker_probabilities:
                # Wenn der Tracker neu ist, starte mit der aktuellen Ausgabe (Index 0, da Batch 1)
                adas.tracker_probabilities[tracker_id] = cls_1hot[0]
                adas.tracker_frames[tracker_id] = 1
            else:
                #Addiere den Vektor zur gespeicherten Summe
                adas.tracker_probabilities[tracker_id] += cls_1hot[0]
                adas.tracker_frames[tracker_id] += 1
    
            # 2. Finde die Klasse mit der höchsten **kumulierten** Wahrscheinlichkeit
            accumulated_probs = adas.tracker_probabilities[tracker_id]
            # cls_int = int(np.argmax(accumulated_probs))
            frame_count = adas.tracker_frames[tracker_id]
            mean_probs = accumulated_probs / frame_count
            cls_int = int(np.argmax(mean_probs))
            confidence = mean_probs[cls_int]
            cls_str = cnn.get_label(cls_int)       # auflösen des names der klasse (e.g. 'Speed limit (50km/h)')

            is_confident = confidence > CONFIDENCE_THRESHOLD
            is_stable = frame_count >= MIN_STABLE_FRAMES

            display_suffix = ""
            if not is_confident:
                display_suffix = " (LOW CONF)"
            elif not is_stable:
                display_suffix = " (UNSTABLE)"

            # F.1, F.2 Speed Adaption
            # if cls_int in SIGN_SPEED_MAPPING:
            if cls_int in SIGN_SPEED_MAPPING and is_confident and is_stable:
                val = SIGN_SPEED_MAPPING[cls_int]
                
                if val is not None:
                    detected_limit = val
                else:
                    detected_limit = 120 # Reset to Richtgeschwindigkeit
                detected_limit_candidates.append(val)

            # display_label = f"ID:{tracker_id} {cls_str}"
            display_label = f"ID:{tracker_id} {cls_str} {confidence:.2f}{display_suffix}"
            
            drawbox.append((display_label, x0, y0, x1, y1))

    current_target_speed = None
    
    # Filter candidates
    valid_speeds = [s for s in detected_limit_candidates if s is not None]
    has_end_of_limit = any(s is None for s in detected_limit_candidates)

    if len(valid_speeds) > 0:
        # Safety first: Niedrigstes Limit gewinnt
        current_target_speed = min(valid_speeds)
    elif has_end_of_limit:
        # Alles aufgehoben
        current_target_speed = 120 # Richtgeschwindigkeit

    # ACC Logik
    if True:
        # 1. Apply Speed Limit (F.2) 
        # if detected_limit is not None:
        #     acc.set_target_speed(detected_limit)
        if current_target_speed is not None:
             acc.set_target_speed(current_target_speed)

        # 2. Apply Distance Control (F.3, F.20)
        # Get distance to object in front (in meters)
        # distance_m = dist_radar.distance
        distance_m = 1000.0
        current_speed = tachometer.speed
        
        # Einfache Distanz-Sicherheit-Logik (Halber-tacho: Distance = Speed / 2)
        required_distance = current_speed / 2.0
        
        if distance_m < required_distance and distance_m > 0:
            # Auto zu nah? Bremsen, abhängig von Geschwindigkeit
            new_target = current_speed * (distance_m / required_distance)
            
            # Nicht unter ODD fallen ?
            new_target = max(50.0, new_target) 
            acc.set_target_speed(new_target)

            display_label = f"BRAKING: {distance_m:.1f}m"
    
    # Garbage Collection
    ids_to_delete = []
    for stored_id in adas.tracker_probabilities.keys():
        if stored_id not in current_frame_ids:
            ids_to_delete.append(stored_id)

    for old_id in ids_to_delete:
        del adas.tracker_probabilities[old_id]
        if old_id in adas.tracker_frames:
            del adas.tracker_frames[old_id]
    
    # Ausgabe der diagnosedaten (z.B. Erkennungen)
    h, w = camera_bgr8.shape[1:3]
    screen = np.copy(camera_bgr8[0])
    for str, x0, y0, x1, y1 in drawbox:
        x0, y0 = clampi(x0, 0, w - 1), clampi(y0, 0, h - 1)
        x1, y1 = clampi(x1, 0, w - 1), clampi(y1, 0, h - 1)
        screen = cv2.rectangle(screen, (x0, y0), (x1, y1), (255, 0, 255), thickness=3)
        screen = cv2.putText(screen, str, (int(x0), int(y0)-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 255), 1)


    diagnostic.get_framebuffer()[:] = cv2.resize(screen, (800, 600))

    # Zeichne auf die Dashboard ausgabe
    screen = cv2.resize(camera_bgr8[0], (800, 600))
    screen = cv2.putText(screen, f"Active: {acc.is_active()}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 0)
    screen = cv2.putText(screen, f"Set Speed: {acc.get_target_speed()}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 0)
    screen = cv2.putText(screen, f"Sign: {display_label}", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 0)

    
   
    dashboard.get_framebuffer()[:] = screen
