from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from qdrant_client.models import PointStruct
from uuid import uuid4
from app.services.embedding_service import embedding_model
from qdrant_client.models import Filter, FieldCondition, MatchValue
import re
from rank_bm25 import BM25Plus

# Initialize local Qdrant database
from pathlib import Path

QDRANT_PATH = Path(__file__).resolve().parents[2] / "qdrant_data"

client = QdrantClient(path=str(QDRANT_PATH))

print("ACTIVE QDRANT DATABASE:", QDRANT_PATH)
COLLECTION_NAME = "medipath_documents"

# Create collection if it doesn't exist
if not client.collection_exists(COLLECTION_NAME):
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

def store_embeddings(chunks, embeddings, document_name, file_hash, category, document_type):
    print("DOCUMENT NAME RECEIVED:", document_name)

    points = []

    for chunk, embedding in zip(chunks, embeddings):

        point = PointStruct(
            id=str(uuid4()),
            vector=embedding.tolist(),
            payload={
                "chunk_id": chunk["chunk_id"],
                "page_number": chunk["page_number"],
                "document_name": document_name,
                "file_hash": file_hash,
                "category": category,
                "document_type": document_type,
                "text": chunk["text"]
            }
        )    

        points.append(point)
    print("PAYLOAD BEFORE STORAGE:", points[0].payload)
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )  

    return len(points) 

def is_duplicate_file(file_hash):

    result, _ = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=Filter(
            must=[
                FieldCondition(
                    key="file_hash",
                    match=MatchValue(value=file_hash)
                )
            ]
        ),
        limit=1
    )    

    return len(result) > 0

def get_all_document_metadata():

    documents = {}

    results, _ = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=1000,
        with_payload=True
    )

    for point in results:

        payload = point.payload

        file_hash = payload.get("file_hash")

        if file_hash and file_hash not in documents:

            documents[file_hash] = {
                "category": payload.get("category", "Unknown"),
                "document_type": payload.get("document_type", "Unknown")
            }

    return documents        

def search_embeddings(question, limit=3):

    question_embedding = list(
        embedding_model.embed([question])
    )[0]

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=question_embedding.tolist(),
        limit=limit,
        with_payload=True
    ).points    

    return results

# Hybrid retrivel

def search_bm25(question, limit=3):

    # Retrieve all document chunks from Qdrant
    all_points = []
    next_offset = None 

    while True:
        points, next_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=1000,
            offset=next_offset,
            with_payload=True,
            with_vectors=False
        )

        all_points.extend(points)

        if next_offset is None:
            break 

    if not all_points:
        return []

    # Extract text from document chunks
    documents = [
        point.payload["text"]
        for point in all_points
        if point.payload and point.payload.get("text")
    ]        

    if not documents:
        return []

    # Tokenization
    tokenized_documents = [
        re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())
        for text in documents
    ]    

    tokenized_question = re.findall(
        r"\b[a-zA-Z0-9]+\b",
        question.lower()
    )

    # BM25 scoring
    bm25 = BM25Plus(tokenized_documents)

    scores = bm25.get_scores(tokenized_question)

    # Rank documents based on BM25 score
    ranked_results = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True
    )

    results = []

    stopwords = {
    "what", "is", "my", "the", "a", "an",
    "of", "in", "for", "and", "to"
    }

    question_terms = set(tokenized_question) - stopwords

    for index, score in ranked_results:
        document_terms = set(tokenized_documents[index])

    # Check whether meaningful keywords match
        if not question_terms.intersection(document_terms):
            continue

        results.append({
            "id": all_points[index].id,
            "payload": all_points[index].payload,
            "score": float(score)
        })

        if len(results) >= limit:
            break

    return results    
# Delete Seleted embeddings 
def delete_document_embeddings(file_hash):

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=Filter(
            must=[
                FieldCondition(
                    key="file_hash",
                    match=MatchValue(value=file_hash)
                )
            ]
        ),
        wait=True
    )

    remaining = client.count(
        collection_name=COLLECTION_NAME,
        count_filter=Filter(
            must=[
                FieldCondition(
                    key="file_hash",
                    match=MatchValue(value=file_hash)
                )
            ]
        ),
        exact=True
    )

    print("REMAINING VECTORS:", remaining.count) 

def reset_collection():

    # Delete existing collection
    client.delete_collection(
        collection_name=COLLECTION_NAME
    )

    # Verify collection deletion
    if client.collection_exists(COLLECTION_NAME):
        return "Collection deletion failed!"

    # Create a fresh collection
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

    # Verify fresh collection
    info = client.get_collection(COLLECTION_NAME)

    return {
        "message": "Collection reset successful!",
        "points_count": info.points_count
    }