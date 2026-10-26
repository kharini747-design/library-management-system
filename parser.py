import pdfplumber
from docx import Document


def extract_text(uploaded_file):
    """Return plain text from an uploaded PDF or DOCX (Streamlit file object)."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        with pdfplumber.open(uploaded_file) as pdf:
            return "\n".join((page.extract_text() or "") for page in pdf.pages)
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.extend(cell.text for cell in row.cells)
        return "\n".join(parts)
    raise ValueError("Unsupported file type. Upload a PDF or DOCX.")
