from fastapi import APIRouter, UploadFile, File
import os

from backend.services.pdf_reader import extract_text_from_pdf
from backend.services.chunking import create_chunks
from backend.services.embeddings import create_embeddings
from backend.services.vector_store import create_faiss_index
from backend.database.store import store

router = APIRouter()

UPLOAD_DIR = "backend/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    text = extract_text_from_pdf(file_path)

    chunks = create_chunks(text)

    embeddings = create_embeddings(chunks)

    faiss_index = create_faiss_index(embeddings)

    store.save(
        faiss_index,
        chunks
    )

    return {
        "filename": file.filename,
        "total_chunks": len(chunks),
        "embedding_dimension": len(embeddings[0]),
        "vectors_stored": faiss_index.ntotal
    }
