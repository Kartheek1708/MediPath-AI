from pathlib import Path
from app.services.pdf_extractor import extract_pdf_text

# Get all uploaded PDFs
upload_folder = Path("uploads")

for pdf_file in upload_folder.glob("*.pdf"):

    print("/nPDF:", pdf_file.name)

    # Extract text
    pages = extract_pdf_text(str(pdf_file))

    for page in pages:
        print("Page:", page["page_number"])
        print("Extracted Text:")
        print(page["text"])
        print("-" * 40)