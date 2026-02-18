from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(text, filename="notes.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    lines = text.split("\n")

    for line in lines:
        if line.strip() != "":
            content.append(Paragraph(line, styles["Normal"]))
            content.append(Spacer(1, 10))

    doc.build(content)

    return filename
