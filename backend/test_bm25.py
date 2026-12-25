from app.services.qdrant_service import search_bm25, client

question = "What is my haemoglobin level?"

try:
    results = search_bm25(question, limit=3)

    print("\nBM25 SEARCH RESULTS")
    print("----------------------")

    for result in results:
        print("\nScore:", result["score"])
        print("Document:", result["payload"]["document_name"])
        print("Page:", result["payload"]["page_number"])
        print("Text:", result["payload"]["text"])

    if not results:
        print("No matching documents found.")

finally:
    client.close()