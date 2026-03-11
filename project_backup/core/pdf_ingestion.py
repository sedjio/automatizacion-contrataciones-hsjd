from core.field_extractor import extraer_campos_desde_texto
import os
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import re

def extraer_texto_pdf(ruta_pdf):
    """
    Convierte un PDF escaneado en texto usando OCR
    """
    paginas = convert_from_path(ruta_pdf, dpi=300)
    texto_total = ""

    for i, pagina in enumerate(paginas):
        texto = pytesseract.image_to_string(pagina, lang="spa")
        texto_total += f"\n--- Página {i+1} ---\n{texto}"

    return texto_total


def extraer_campos_desde_texto(texto):
    """
    Extrae campos relevantes desde el texto OCR
    (versión inicial, mejorable)
    """

    campos = {}

    # Ejemplos de patrones (ajustables)
    rut = re.search(r"RUT[:\s]+([\d\.]+-\w)", texto, re.IGNORECASE)
    monto = re.search(r"\$[\s]*([\d\.]+)", texto)
    fecha = re.search(r"(\d{2}/\d{2}/\d{4})", texto)

    if rut:
        campos["rut_proveedor"] = rut.group(1)

    if monto:
        campos["monto_mensual"] = monto.group(1)

    if fecha:
        campos["fecha_inicio"] = fecha.group(1)

    return campos


def procesar_pdf(ruta_pdf):
    """
    Pipeline completo: PDF → texto → campos
    """
    print(f"📄 Procesando PDF: {ruta_pdf}")

    texto = extraer_texto_pdf(ruta_pdf)

    # Extraer campos desde el texto
    campos = extraer_campos_desde_texto(texto)

    print("📋 Campos detectados:", campos)

    return {
        "archivo": os.path.basename(ruta_pdf),
        "texto_extraido": texto,
        "campos_detectados": campos
    }