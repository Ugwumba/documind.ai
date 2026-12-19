
def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    words = text.split() # This splits the text into a list of words based on whitespace. | We use split() without arguments to handle multiple spaces and newlines correctly.

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size # we determine where the current chunk should end based on the chunk size.

        chunk_words = words[start:end] # we extract the words for the current chunk from the list of words.

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
