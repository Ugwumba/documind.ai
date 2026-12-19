
from app.services.embedding_service import embedding_service
from app.services.vector_store import vector_store


def index_document(
    filename: str,
    chunks: list[dict]
):

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = embedding_service.generate_embeddings(texts)

    ids = [
        f"{filename}_page{chunk['page_number']}_chunk{chunk['chunk_index']}"
        for chunk in chunks
    ]

    metadatas = [
        {
            "filename": filename,
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"]
        }
        for chunk in chunks
    ]

    vector_store.add_documents(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "filename": filename,
        "indexed_chunks": len(chunks)
    }
