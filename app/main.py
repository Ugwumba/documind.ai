
from fastapi import FastAPI

from app.api.documents import router as documents_router # This imports the router we defined in app/api/documents.py. The router contains the endpoint for uploading PDF documents.

app = FastAPI(
    title="DocuMind AI",
    description="An AI-powered document assistant using RAG.",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to DocuMind AI",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }


app.include_router(documents_router)
