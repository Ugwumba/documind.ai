
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_service import process_document

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Invalid file content type."
        )

    content = await file.read() # This reads the entire content of the uploaded file into memory as bytes. | We use await because reading files is an asynchronous operation in FastAPI.

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 10MB limit."
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    try:
        result = process_document(content)

        return {
            "message": "PDF processed successfully.",
            "filename": file.filename,
            **result
        }

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Unable to process this PDF."
        )

    finally:
        await file.close()
