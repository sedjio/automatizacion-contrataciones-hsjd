from openpyxl import load_workbook
from core.datastore import cargar_data, guardar_data

COLUMNAS_EXCEL = {
    "RUT": "proveedor.rut",
    "NOMBRES Y APELLIDOS": "proveedor.nombre",
    "TOTAL MENSUAL": "finanzas.total_mensual",
    "FECHA INICIO CONTRATO": "fechas.inicio",
    "FECHA TERMINO CONTRATO": "fechas.termino",
    "ITEM PRESUPUESTARIO": "clasificacion.item_presupuestario",
    "UNIDAD": "clasificacion.unidad"
}

def completar_json_desde_excel(ruta_excel):
    wb = load_workbook(ruta_excel)
    ws = wb.active

    headers = [cell.value for cell in ws[2]]  # fila 2 = títulos
    data = cargar_data()

    for row in ws.iter_rows(min_row=3):
        solicitud = {
            "proveedor": {},
            "finanzas": {},
            "fechas": {},
            "clasificacion": {}
        }

        for col_idx, cell in enumerate(row):
            header = headers[col_idx]
            if header in COLUMNAS_EXCEL and cell.value is not None:
                destino = COLUMNAS_EXCEL[header].split(".")
                ref = solicitud
                for key in destino[:-1]:
                    ref = ref[key]
                ref[destino[-1]] = cell.value

        solicitud["estado"] = "EXCEL_COMPLETADO"
        data["solicitudes"].append(solicitud)

    guardar_data(data)
    from openpyxl import load_workbook
from core.datastore import cargar_data

def completar_excel_desde_solicitudes(ruta_excel, ruta_json):
    data = cargar_data()
    wb = load_workbook(ruta_excel)
    ws = wb.active

    solicitudes = data.get("solicitudes", [])

    fila_inicio = 3  # títulos están en fila 2

    for i, solicitud in enumerate(solicitudes):
        fila = fila_inicio + i

        ws[f"B{fila}"] = solicitud["proveedor"].get("rut", "")
        ws[f"C{fila}"] = solicitud["proveedor"].get("nombre", "")
        ws[f"D{fila}"] = solicitud["finanzas"].get("total_mensual", "")
        ws[f"E{fila}"] = solicitud["fechas"].get("inicio", "")
        ws[f"F{fila}"] = solicitud["fechas"].get("termino", "")

    wb.save(ruta_excel)
    print("✅ Excel completado desde solicitudes")