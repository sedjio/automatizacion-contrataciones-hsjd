import json
import os
import uuid

DATA_PATH = "data/data.json"


def cargar_data():
    if not os.path.exists(DATA_PATH):
        return {"solicitudes": []}

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_data(data):
    os.makedirs("data", exist_ok=True)
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def agregar_solicitud_desde_pdf(data, datos_pdf):
    """
    Agrega una nueva solicitud al data.json usando información extraída del PDF
    """
    solicitud = {
        "id": str(uuid.uuid4()),
        "estado": "INGRESADA",
        "origen": "PDF",
        "proveedor": {
            "rut": datos_pdf.get("rut", ""),
            "nombre": datos_pdf.get("nombre", "")
        },
        "finanzas": {
            "valor_hora": datos_pdf.get("valor_hora"),
            "horas_mensuales": datos_pdf.get("horas_mensuales"),
            "monto_mensual": datos_pdf.get("monto_mensual")
        },
        "fechas": {
            "inicio": datos_pdf.get("fecha_inicio", ""),
            "termino": datos_pdf.get("fecha_termino", "")
        },
        "unidad": datos_pdf.get("unidad", ""),
        "errores": []
    }

    data["solicitudes"].append(solicitud)