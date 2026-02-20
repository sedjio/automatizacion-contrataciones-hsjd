import pytesseract
from pdf2image import convert_from_path
import os

def extraer_texto_pdf(ruta_pdf):
    paginas = convert_from_path(ruta_pdf)
    texto_total = ""

    for i, pagina in enumerate(paginas):
        texto = pytesseract.image_to_string(pagina, lang="spa")
        texto_total += f"\n--- PÁGINA {i+1} ---\n"
        texto_total += texto

    return texto_total