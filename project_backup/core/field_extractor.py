import re
from datetime import datetime

def buscar_regex(pattern, texto, flags=re.IGNORECASE):
    match = re.search(pattern, texto, flags)
    return match.group(1).strip() if match else None


def extraer_campos_desde_texto(texto):
    return {
        # Identificación
        "rut": buscar_regex(r"RUT[:\s]*([0-9.\-Kk]+)", texto),
        "nombre": buscar_regex(r"NOMBRE[S]?\s*[:\-]\s*(.+)", texto),
        "profesion": buscar_regex(r"PROFESI[ÓO]N\s*[:\-]\s*(.+)", texto),
        "nacionalidad": buscar_regex(r"NACIONALIDAD\s*[:\-]\s*(.+)", texto),
        "correo": buscar_regex(r"([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})", texto),

        # Dirección
        "domicilio": buscar_regex(r"DOMICILIO\s*[:\-]\s*(.+)", texto),
        "comuna": buscar_regex(r"COMUNA\s*[:\-]\s*(.+)", texto),

        # Servicio
        "subdireccion": buscar_regex(r"SUBDIRECCI[ÓO]N\s*[:\-]\s*(.+)", texto),
        "servicio": buscar_regex(r"SERVICIO\s*[:\-]\s*(.+)", texto),
        "unidad": buscar_regex(r"UNIDAD\s*[:\-]\s*(.+)", texto),
        "tipo_servicio": buscar_regex(r"TIPO DE SERVICIO[S]?\s*[:\-]\s*(.+)", texto),

        # Financiero
        "valor_hora": buscar_regex(r"VALOR\s*HORA\s*[:\$]*\s*([\d\.]+)", texto),
        "horas_mensuales": buscar_regex(r"HORAS\s*MENSUALES\s*[:\-]?\s*(\d+)", texto),
        "total_mensual": buscar_regex(r"TOTAL\s*MENSUAL\s*[:\$]*\s*([\d\.]+)", texto),

        # Fechas
        "fecha_inicio": buscar_regex(r"FECHA\s*INICIO\s*[:\-]\s*([\d\/\-]+)", texto),
        "fecha_termino": buscar_regex(r"FECHA\s*T[ÉE]RMINO\s*[:\-]\s*([\d\/\-]+)", texto),
    }