
from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer( # this loads the pre-trained model from the sentence-transformers library. The model is used to generate embeddings for text data.
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def generate_embeddings(self, texts: list[str]) -> list[list[float]]:

        if not texts:
            return []

        embeddings = self.model.encode( # We pass a list of text chunks to the model, it converts each chunk into a 384-dimensional vector.
            texts,
            normalize_embeddings=True # This normalizes the embeddings to have a unit length, which can be useful for certain similarity calculations.
        )

        return embeddings.tolist()


embedding_service = EmbeddingService()
