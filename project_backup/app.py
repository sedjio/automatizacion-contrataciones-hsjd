from core.pdf_reader import extraer_texto_pdf
from core.parsers import construir_solicitud_desde_texto
from core.datastore import cargar_data, guardar_data
from core.states import EstadoSolicitud
import uuid
import os

def main():
    data = cargar_data()
    carpeta_pdfs = "input/pdfs"

    os.makedirs(carpeta_pdfs, exist_ok=True)

    for archivo in os.listdir(carpeta_pdfs):
        if archivo.lower().endswith(".pdf"):
            ruta_pdf = os.path.join(carpeta_pdfs, archivo)
            print(f"📄 Procesando PDF: {archivo}")

            texto = extraer_texto_pdf(ruta_pdf)
            solicitud = construir_solicitud_desde_texto(texto)

            solicitud["id"] = str(uuid.uuid4())
            solicitud["estado"] = EstadoSolicitud.INGRESADA

            data["solicitudes"].append(solicitud)

    guardar_data(data)
    print("✅ PDFs procesados y solicitudes creadas")

if __name__ == "__main__":
    main()