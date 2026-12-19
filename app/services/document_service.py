
from app.services.pdf_service import extract_pdf_text
from app.services.chunking_service import chunk_text


def process_document(file_content: bytes) -> dict:

    extracted = extract_pdf_text(file_content)

    processed_pages = []

    for page in extracted["pages"]:

        chunks = chunk_text(
            page["text"],
            chunk_size=500,
            overlap=50
        )

        for index, chunk in enumerate(chunks):

            processed_pages.append({
                "page_number": page["page_number"],
                "chunk_index": index,
                "text": chunk
            })

    return {
        "total_pages": extracted["total_pages"],
        "total_chunks": len(processed_pages),
        "chunks": processed_pages
    }
