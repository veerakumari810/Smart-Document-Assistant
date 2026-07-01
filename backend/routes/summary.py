from fastapi import APIRouter

from backend.database.store import store
from backend.services.llm_service import generate_summary

router = APIRouter()


@router.post("/summary")
def summary():

    if store.chunks is None or len(store.chunks) == 0:
        return {
            "error": "Upload document first"
        }

    context = "\n\n".join(store.chunks[:10])

    summary = generate_summary(context)

    return {
        "summary": summary
    }