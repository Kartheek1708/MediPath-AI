from app.services.qdrant_service import (
    search_embeddings,search_bm25
)

def reciprocal_rank_fusion(semantic_results, bm25_results, limit=3, k=60):

    fused_scores = {}

    # Process Semantic Search results
    for rank, result in enumerate(semantic_results, start=1):

        doc_id = result.id    

        if doc_id not in fused_scores:
            fused_scores[doc_id] = {
                "id": doc_id,
                "payload": result.payload,
                "score": 0
            }

        fused_scores[doc_id]["score"] += 1 / (k + rank)

    # Process BM25 Search results
    for rank, result in enumerate(bm25_results, start=1):

        doc_id = result["id"]

        if doc_id not in fused_scores:
            fused_scores[doc_id] = {
                "id": doc_id,
                "payload": result["payload"],
                "score": 0
            }        

        fused_scores[doc_id]["score"] += 1 / (k + rank)

    # Sort based on combined RRF scores
    ranked_results = sorted(
        fused_scores.values(),
        key=lambda item: item["score"],
        reverse=True
    )   

    return ranked_results[:limit] 

def filter_relevant_results(semantic_results,bm25_results,semantic_threshold=0.50):
    # Get IDs of chunks matching BM25 keywords
    bm25_ids = {
        result["id"]
        for result in bm25_results
    }

    relevant_results = []

    for result in semantic_results:

        # Check semantic similarity
        semantic_match = result.score >= semantic_threshold

        # Check BM25 keyword match
        keyword_match = result.id in bm25_ids  

        if semantic_match or keyword_match:
            relevant_results.append(result)
    return relevant_results, bm25_results    



def hybrid_search(question, limit=3):

    # Step 1: Semantic Search
    semantic_results = search_embeddings(
        question,
        limit=10
    ) or []
     # Step 2: BM25 Keyword Search
    bm25_results = search_bm25(
        question, 
        limit=10
    ) or []
    

    # Step 3: Relevance Filtering
    semantic_results, bm25_results = filter_relevant_results(
        semantic_results,
        bm25_results
    )

    # Step 4: Reciprocal Rank Fusion
    final_results = reciprocal_rank_fusion(
        semantic_results,
        bm25_results,
        limit=limit
    )

    return final_results