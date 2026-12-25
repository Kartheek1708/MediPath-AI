from app.services.hybrid_retrieval import hybrid_search
from app.services.llm_service import generate_answer

def get_rag_response(question):

    results = hybrid_search(question, limit=10)
    if not results:
        return {
            "success": True,
            "answer": "I couldn't find relevant information in your uploaded medical documents.",
            "sources": []
        }

    # Step 2: Prepare context from retrieved chunks
    context = ""
    sources = []

    for result in results:
        payload = result["payload"]

        print("\n--- RETRIEVED CHUNK ---")
        print(payload["text"])
        print("---------------\n")

        
        if not payload or not payload.get("document_name"):
            continue    
        

        context += payload["text"] + "\n"

        sources.append({
            "chunk_id": payload["chunk_id"],
            "document_name": payload["document_name"],
            "page_number": payload["page_number"],
            "score": result["score"]
        })

    if not sources:
        return {
            "success": True,
            "answer": "I couldn't find relevant information in your uploaded medical documents.",
            "sources": []
        }
        
    # Step 3: Generate answer using Groq LLM
    answer = generate_answer(question, context)

    return {
        "success": True,
        "answer": answer,
        "sources": sources
    }