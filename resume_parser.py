"""Extract plain text from a resume PDF.

Kept dependency-light: uses ``pypdf`` and fails with a clear message
instead of a confusing import error deep inside the Flask route.
"""

from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """Return the text of every page in *pdf_path*, joined by newlines.

    Raises:
        FileNotFoundError: if the file does not exist.
        RuntimeError: if ``pypdf`` is not installed, the PDF cannot be
            parsed, or it contains no extractable text (e.g. a scanned
            image-only resume, which would need OCR).
    """
    path = Path(pdf_path)
    if not path.is_file():
        raise FileNotFoundError(f"Resume PDF not found: {path}")

    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError(
            "pypdf is required to read resumes; run: pip install -r requirements.txt"
        ) from exc

    try:
        reader = PdfReader(str(path))
        pages = [(page.extract_text() or "") for page in reader.pages]
    except Exception as exc:
        raise RuntimeError(f"Could not read PDF {path.name}: {exc}") from exc

    text = "\n".join(pages).strip()
    if not text:
        raise RuntimeError(
            f"No extractable text in {path.name}; scanned/image-only PDFs need OCR first."
        )
    return text
