import os
import uuid
import pytesseract
from pdf2image import convert_from_path
from core.datastore import cargar_data, guardar_data
from core.states import EstadoSolicitud

def extraer_texto_pdf(ruta_pdf):
    paginas = convert_from_path(ruta_pdf)
    texto_total = ""

    for pagina in paginas:
        texto = pytesseract.image_to_string(pagina, lang="spa")
        texto_total += "\n" + texto

    return texto_total


def parsear_solicitud(texto):
    """
    Extracción básica (propuesta).
    Luego se mejora con regex.
    """
    solicitud = {
        "id": str(uuid.uuid4()),
        "estado": EstadoSolicitud.INGRESADA,
        "proveedor": {
            "rut": "",
            "nombre": ""
        },
        "finanzas": {
            "total_mensual": None
        },
        "fechas": {
            "inicio": "",
            "termino": ""
        },
        "texto_crudo": texto
    }

    return solicitud


def procesar_pdf(ruta_pdf):
    print(f"📄 Procesando PDF: {ruta_pdf}")
    texto = extraer_texto_pdf(ruta_pdf)
    solicitud = parsear_solicitud(texto)

    data = cargar_data()
    data["solicitudes"].append(solicitud)
    guardar_data(data)

    print("✅ Solicitud cargada desde PDF")