def validar_solicitud(solicitud):
    errores = []

    if not solicitud.get("proveedor", {}).get("rut"):
        errores.append("RUT del proveedor vacío")

    if solicitud.get("finanzas", {}).get("total_mensual") is None:
        errores.append("Monto mensual no definido")

    if not solicitud.get("fechas", {}).get("inicio"):
        errores.append("Fecha inicio faltante")

    if errores:
        return False, errores

    return True, []