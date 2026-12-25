from fastembed import TextEmbedding

# Load the embedding model
embedding_model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)

def generate_embeddings(chunks):

    texts = [chunk["text"] for chunk in chunks]

    embeddings = list(embedding_model.embed(texts))

    return embeddings