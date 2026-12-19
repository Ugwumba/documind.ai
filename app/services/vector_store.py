
import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./data/chroma"
        )

        self.collection = self.client.get_or_create_collection(
            name="documents",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        ids: list[str],
        documents: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict]
    ):

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 3 # This parameter specifies the number of top results to return from the search. By default, it is set to 3, meaning that the search will return the three most similar documents based on the provided query embedding.
    ):

        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )


vector_store = VectorStore()
