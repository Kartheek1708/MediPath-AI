from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(extracted_pages):
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ",""]
    )

    chunks = []

    for page in extracted_pages:

        text = page["text"]

        page_chunks = splitter.split_text(text)

        for index, chunk in enumerate(page_chunks):

            chunks.append({
                "chunk_id": len(chunks) + 1,
                "page_number": page["page_number"],
                "text": chunk
            })
    return chunks        