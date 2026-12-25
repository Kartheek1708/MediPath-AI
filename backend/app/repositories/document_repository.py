from pathlib import Path
import hashlib
from app.services.qdrant_service import get_all_document_metadata

UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"

def get_all_documents():

    documents = []
    metadata = get_all_document_metadata()

    for file_path in UPLOAD_DIR.glob("*.pdf"):
        
        file_hash = hashlib.sha256(file_path.read_bytes()).hexdigest()

        doc_metadata = metadata.get(file_hash, {})

        documents.append({
            "id": file_path.stem,
            "filename": file_path.stem.split("_", 1)[1] + ".pdf"
            if "_" in file_path.stem
            else file_path.name,
            "size": file_path.stat().st_size,
            "upload_date": file_path.stat().st_mtime,
            "category": doc_metadata.get("category", "Unknown"),
            "document_type": doc_metadata.get("document_type", "Unknown")

        })

    return documents    