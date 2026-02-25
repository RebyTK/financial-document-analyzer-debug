from pathlib import Path
from pypdf import PdfReader


def read_pdf_text(path: str) -> str:
    """Read and normalize text from a PDF file path."""
    pdf_path = Path(path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    reader = PdfReader(str(pdf_path))
    pages = []
    for page in reader.pages:
        text = (page.extract_text() or "").strip()
        if text:
            pages.append(text)

    full_report = "\n".join(pages).strip()
    if not full_report:
        raise ValueError("No readable text found in the uploaded PDF.")

    return full_report
