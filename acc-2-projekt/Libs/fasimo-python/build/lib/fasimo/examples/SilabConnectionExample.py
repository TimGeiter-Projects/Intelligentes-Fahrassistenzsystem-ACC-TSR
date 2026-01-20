import time
from fasimo.silab import SilabConnection
from fasimo.assistants import SilabACCAssistant
from fasimo.sensors.tachometer import SilabTachometer
from fasimo.adas import ODD

from pathlib import Path

sc = SilabConnection("127.0.0.1", 8081, verbose=True)
acc = SilabACCAssistant(sc, ODD(""))
tacho = SilabTachometer(sc)

sc.generate_dpu_file(Path("generated_dpu.inc"))

i = 1

with sc:
    while True:
        acc.set_target_speed(i)
        if i > 42:
            acc.set_active(True)

        sc.send()
        
        print(sc.receive())
        print("Current speed (km/h):", tacho.get_currrent_v_kmh())

        i += 1
        
        time.sleep(0.2)
