import pymupdf
import pytesseract
import shutil
from app.core.config import settings 
from PIL import Image 
import io  

tesseract_cmd = settings.TESSERACT_CMD or shutil.which("tesseract")

if tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

def extract_pdf_text(pdf_path: str):

    extracted_pages = []

    # Open the PDF
    pdf_document = pymupdf.open(pdf_path)

    # Read each page
    for page_number, page in enumerate(pdf_document, start=1):

        text = page.get_text()

        # If the page has no extractable text, use OCR
        if not text.strip():
            pix = page.get_pixmap(dpi=300)
            image_bytes = pix.tobytes("png")
            image = Image.open(io.BytesIO(image_bytes))

            text = pytesseract.image_to_string(image)

        extracted_pages.append({
            "page_number": page_number,
            "text": text
        })

    pdf_document.close()

    return extracted_pages    