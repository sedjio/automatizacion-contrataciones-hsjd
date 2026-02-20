from enum import Enum

class EstadoSolicitud(str, Enum):
    INGRESADA = "INGRESADA"
    EXCEL_COMPLETADO = "EXCEL_COMPLETADO"
    VALIDADA = "VALIDADA"
    WORD_GENERADO = "WORD_GENERADO"