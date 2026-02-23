print("Import OK")

from core.datastore import cargar_data, guardar_data, agregar_solicitud_desde_pdf
from core.pdf_ingestion import procesar_pdf
import os

RUTA_PDFS = "input_pdfs"

def main():
    data = cargar_data()

    if not os.path.exists(RUTA_PDFS):
        print("📂 No existe carpeta input_pdfs")
        return

    archivos = [f for f in os.listdir(RUTA_PDFS) if f.lower().endswith(".pdf")]

    if not archivos:
        print("⚠️ No hay PDFs para procesar")
        return

    for pdf in archivos:
        ruta = os.path.join(RUTA_PDFS, pdf)
        datos_pdf = procesar_pdf(ruta)
        agregar_solicitud_desde_pdf(data, datos_pdf)
        print(f"✅ PDF {pdf} incorporado como solicitud")

    guardar_data(data)
    print("💾 Data guardada en data.json")

if __name__ == "__main__":
    main()