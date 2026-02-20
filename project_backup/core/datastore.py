import json
import os

DATA_PATH = os.path.join("data", "data.json")

def cargar_data():
    if not os.path.exists(DATA_PATH):
        estructura_inicial = {
            "solicitudes": [],
            "metadata": {
                "version": "1.0",
                "estado": "INICIAL"
            }
        }
        with open(DATA_PATH, "w", encoding="utf-8") as f:
            json.dump(estructura_inicial, f, indent=2, ensure_ascii=False)

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_data(data):
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)