import re

def extraer_rut(texto):
    match = re.search(r"\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b", texto)
    return match.group(0) if match else ""

def extraer_monto(texto):
    match = re.search(r"\$\s?[\d\.]+", texto)
    if match:
        return match.group(0).replace(".", "").replace("$", "")
    return None

def extraer_fecha(texto):
    match = re.search(r"\b\d{2}/\d{2}/\d{4}\b", texto)
    return match.group(0) if match else ""

def extraer_nombre(texto):
    lineas = texto.splitlines()
    for linea in lineas:
        if "NOMBRE" in linea.upper():
            return linea.split(":")[-1].strip()
    return ""

def construir_solicitud_desde_texto(texto):
    return {
        "proveedor": {
            "rut": extraer_rut(texto),
            "nombre": extraer_nombre(texto)
        },
        "finanzas": {
            "total_mensual": extraer_monto(texto)
        },
        "fechas": {
            "inicio": extraer_fecha(texto),
            "termino": ""
        }
    }