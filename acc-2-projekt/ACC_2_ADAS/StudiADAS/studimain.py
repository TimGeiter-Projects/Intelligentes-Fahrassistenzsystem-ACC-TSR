import subprocess
import sys
import os

target_dir = ""
script_name = "main.py"

command = [sys.executable, script_name, "--mode", "fasimo"]

try:
    subprocess.run(command, check=True)
except subprocess.CalledProcessError as e:
    print(f"Fehler beim Ausführen: {e}")