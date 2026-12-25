from app.services.hybrid_retrieval import hybrid_search
from app.services.qdrant_service import client

question = "What is my haemoglobin level?"

try:
    results = hybrid_search(question, limit=3)

    print("\nHYBRID SEARCH RESULTS")
    print("----------------------")

    for result in results:
        print("\nRRF Score:", result["score"])
        print("Document:", result["payload"]["document_name"])
        print("Page:", result["payload"]["page_number"])
        print("Text:", result["payload"]["text"])

    if not results:
        print("\nNo matching documents found.")

finally:
    client.close()