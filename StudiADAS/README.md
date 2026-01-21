# StudiADAS
Basis Projekt zur entwicklung der Studentischen ADAS

## StudiLib
Der Ordner ```studilib``` enthält die Projektdatein für das umzusetzende ADAS. Die Datei ```studi_adas.py``` enthält dabei die setup und update funktion welche zu begin sowie einmal pro Bild abgearbeitet werden. ```studi_setup.py``` enthält die Simulations und Fahrzeug-Konfiguration. Gerne können sie den dort Verwendeten Code modifizieren oder weitere Datein in ihr System einpflegen. 

## Neuronale Netzwerke
Im Ordner Weights/ sind einige trainierte Neuronale Netzwerke mit unterschiedlichen Architekturen zu finden, darunter YOLOv5 sowie TSR netze. Diese können im Projekt frei verwendet werden, es bietet sich aber an, auch eigene Gewichte (wir z.B. das trainierte TSR) dort abzulegen. YOLOv5 COCO ist ein YOLOv% Netzwerk welches auf dem COCO Datensatz trainiert wurde und in der Lage ist 40 alltägliche Objekte voneinander zu unterscheiden. Die GTSRB YOLOv5 netzwerke wurden auf speziellen Datensätzen trainiert und erkennen die im GTSRB enthaltenen Schilder, geben als Klassifikation aber nur die Oberklasse (z.B. Prohibitory, Mandatory, etc.) zurück.

## Video auswählen
Mit dem --video %path% Argument kann die Videosimulation auf einer anderen Datei ausgeführt werden. %path% muss dann den Pfad zur gewünschten Aufzeichnung beinhalten. Einige videos sind im Verzeichniss Videos/ zu finden.

## launch4server
Zum ausführen der Web-App muss die lokale launch.py mit der richtigen Konfiguration ausgestattet werden. Für einige gemini-server sowie localhost bieten wir voreingestellte launch.py Datein an. Diese liegen im Ordner 'launch4server'. Dort die entsprechende Datei auswählen und die lokale (parallel zu dieser Datei liegende) launch.py mit der gewünschten Überschreiben.

## StudiADAS und Gemini-Server
Auf den Gemini-Servern ist z.T. die skibcps_tsr Umgebung installiert, diese beinhaltet schon fasimo-python sowie fasimo-serve, daher müssen diese Abhängigkeiten dort nicht mehr installiert werden. Die Umgebungen lassen sich laden mit: ```source /usr/local/share/venvs/skibcps_tsr/bin/activate```.

