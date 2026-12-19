
from app.services.embedding_service import embedding_service


sentences = [
    "I am a software engineer.",
    "I build software applications.",
    "I enjoy playing football."
]

embeddings = embedding_service.generate_embeddings(sentences)

for index, embedding in enumerate(embeddings):

    print(f"\nSentence {index + 1}: {sentences[index]}")

    print(f"Vector dimensions: {len(embedding)}")

    print(f"First 5 values: {embedding[:5]}")
