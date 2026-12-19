
from io import BytesIO # When someone uploads a PDF, we receive its contents as bytes. BytesIO allows us to treat those bytes like a file without first saving the PDF to disk.
from pypdf import PdfReader


def extract_pdf_text(file_content: bytes) -> dict:
    """
    Extract text from every page of a PDF document.
    """

    pdf_stream = BytesIO(file_content)

    reader = PdfReader(pdf_stream) # This opens the PDF and gives us access to its pages.

    pages = []

    for page_number, page in enumerate(reader.pages, start=1): # This loops through every page while keeping track of its page number. | We use start=1 because humans generally count pages starting at one, not zero.
        text = page.extract_text() or "" # This extracts text from the current page. | if not extractable text exits, we use an empty string instead of None to avoid errors later on.

        pages.append({
            "page_number": page_number,
            "text": text,
            "character_count": len(text)
        })

    full_text = "\n\n".join(
        page["text"] for page in pages
    )

    return {
        "total_pages": len(pages),
        "total_characters": len(full_text),
        "pages": pages
    }
