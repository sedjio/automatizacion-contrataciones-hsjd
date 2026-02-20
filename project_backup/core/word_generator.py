from docx import Document

def generar_resolucion(template_path, output_path, campos):
    doc = Document(template_path)

    def reemplazar(texto):
        for k, v in campos.items():
            texto = texto.replace(f"[{k}]", str(v))
        return texto

    for p in doc.paragraphs:
        p.text = reemplazar(p.text)

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                cell.text = reemplazar(cell.text)

    doc.save(output_path)