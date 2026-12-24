
import sys
from pathlib import Path

import fitz  # PyMuPDF
from docx import Document


def extract_text_from_pdf(file_path):
    """Extract text from a PDF file with page numbers."""
    extracted_pages = []

    with fitz.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text().strip()

            if text:
                extracted_pages.append({
                    "page": page_number,
                    "text": text
                })

    return extracted_pages


def extract_text_from_docx(file_path):
    """Extract text from a Word DOCX file."""
    extracted_paragraphs = []

    document = Document(file_path)

    for paragraph_number, paragraph in enumerate(document.paragraphs, start=1):
        text = paragraph.text.strip()

        if text:
            extracted_paragraphs.append({
                "paragraph": paragraph_number,
                "text": text
            })

    return extracted_paragraphs


def extract_document(file_path):
    """Detect the file type and extract its text."""
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_text.py <file_path>")
        sys.exit(1)

    try:
        results = extract_document(sys.argv[1])

        for item in results:
            location = item.get("page", item.get("paragraph"))
            print(f"\n--- Section {location} ---")
            print(item["text"])

        print(f"\nExtraction completed. {len(results)} sections found.")

    except Exception as error:
        print(f"Error: {error}")
        sys.exit(1)
