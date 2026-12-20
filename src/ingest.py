
from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path):
    reader = PdfReader(str(file_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    return pages


def load_documents(data_folder="data"):
    documents = []
    folder = Path(data_folder)

    # Read PDF files
    for pdf_file in folder.glob("*.pdf"):
        pages = load_pdf(pdf_file)

        for page in pages:
            documents.append({
                "source": pdf_file.name,
                "page": page["page"],
                "text": page["text"]
            })

    # Read TXT files
    for txt_file in folder.glob("*.txt"):
        text = txt_file.read_text(encoding="utf-8")

        if text.strip():
            documents.append({
                "source": txt_file.name,
                "page": 1,
                "text": text
            })

    return documents
