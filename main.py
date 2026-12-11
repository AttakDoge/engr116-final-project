import tkinter as tk
import os
import json
from platformdirs import user_data_dir
from pathlib import Path

DATA_DIR = user_data_dir('pysweeper', 'AttakDoge')

def init():
    os.makedirs(DATA_DIR, exist_ok=True)
    data_file = Path(os.path.join(DATA_DIR, "data.json"))
    if not data_file.exists():
        try:
            data_file.write_text("{}", encoding="utf-8")
        except Exception as e:
            print(f"Error, program cannot continue: {e}")
            raise SystemExit
