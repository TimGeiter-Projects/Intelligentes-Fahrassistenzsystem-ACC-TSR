import subprocess
import sys
import os

target_dir = "StudiADAS/"
script_name = "main.py"

try:
    subprocess.run([sys.executable, script_name], cwd=target_dir, check=True)
except subprocess.CalledProcessError as e:
    print(f"Fehler beim Ausführen: {e}")