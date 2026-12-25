from app.core.logger import logger 
from fastapi import APIRouter,UploadFile, File, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from pathlib import Path
from uuid import uuid4
from app.services.pdf_extractor import extract_pdf_text
from app.services.text_chunker import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.qdrant_service import store_embeddings, is_duplicate_file
from app.services.rag_service import get_rag_response
import hashlib
from app.repositories.document_repository import get_all_documents
from fastapi.responses import FileResponse
from app.services.qdrant_service import delete_document_embeddings
from app.services.document_classifier import classify_document

UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Create an API router
router = APIRouter()

# Home API
@router.get("/")
def home():
    logger.info("Home API was called")
    return {
        "message": "Welcome to MediPath AI!"
    }

# Health check API
@router.get("/health")
def health_check():
    logger.info("Health check API was called")
    return {
        "status": "healthy",
        "project": "MediPath AI"
    }   

# Test API for validating chat questions
@router.post("/chat/validate", response_model=ChatResponse)
def validate_chat(request: ChatRequest):

    return {
        "success": True,
        "answer": "Your haemoglobin value is 13.5 g/dL.",
        "sources": [
            {
                "document_name": "Blood_Report.pdf",
                "page_number": 2
            }
        ]
    }     

@router.post("/chat/ask", response_model=ChatResponse)
async def ask_question(request: ChatRequest):

    result = get_rag_response(request.question)

    return {
        "success": True,
        "answer": result["answer"],
        "sources": result["sources"]
    }    

# API for receiving medical PDF files
@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):


    # Check file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Read file and check size
    content = await file.read(10 * 1024 * 1024 + 1)

    file_hash = hashlib.sha256(content).hexdigest()

    print("FILE HASH:", file_hash)

    if is_duplicate_file(file_hash):
        raise HTTPException(
            status_code=409,
            detail="This PDF has already been uploaded."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must be less than 10 MB"
        )    

    # Check actual PDF signature
    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    # Generate a unique filename and maintain original file name
    original_filename = Path(file.filename).name
    stored_filename = f"{uuid4().hex}_{original_filename}"
    

    # Create the file path
    file_path = UPLOAD_DIR / stored_filename

    # Save the PDF
    file_path.write_bytes(content) 

    # Extract text from the saved PDF
    extracted_pages = extract_pdf_text(str(file_path)) 

    full_text = "\n".join(
        page["text"] for page in extracted_pages
    )
    
    classification = classify_document(full_text)
    
    print("DOCUMENT CLASSIFICATION:", classification)

    if not classification["is_medical_document"]:

        file_path.unlink()

        raise HTTPException(
            status_code=400,
            detail="Only medical documents are allowed. Please upload a valid medical report."
        )

    # Split extracted text into chunks
    chunks = chunk_text(extracted_pages) 

    # generate embeddings
    embeddings = generate_embeddings(chunks)

    # storing in qdrant_store
    original_filename = file.filename.replace("\\","/").split("/")[-1]

    stored_count = store_embeddings(chunks, embeddings, original_filename, file_hash, classification["category"], classification["document_type"])


    return {
        "success": True,
        "total_pages": len(extracted_pages),
        "total_chunks": len(chunks),
        "total_embeddings": len(embeddings),
        "embedding_dimension": len(embeddings[0]) if embeddings else 0 ,
        "stored_vectors": stored_count,
        "message": "PDF uploaded and text extracted successfully!"
    }
  
# API for retrieving uploaded medical documents
@router.get("/documents")
def get_documents():

    documents = get_all_documents()

    return {
        "success": True,
        "total_documents": len(documents),
        "documents": documents
    }  

@router.get("/documents/{document_id}/view")
def view_document(document_id: str):

    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )    

    return FileResponse(
        path=file_path,
        media_type="application/pdf",
        headers={"Content-Disposition": "inline"}
    )    

@router.delete("/documents/{document_id}")
def delete_document(document_id: str):

    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )    

    # Generate file hash
    content = file_path.read_bytes()
    file_hash = hashlib.sha256(content).hexdigest()

    # Delete corresponding Qdrant embeddings
    delete_document_embeddings(file_hash)

    # Delete original PDF
    file_path.unlink()

    return {
        "success": True,
        "message": "Document deleted successfully!"
    }     