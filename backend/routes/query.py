from fastapi import APIRouter
from pydantic import BaseModel

from backend.database.store import store
from backend.services.embeddings import model
from backend.services.retriever import search_chunks
from backend.services.llm_service import generate_answer


router = APIRouter()


class QueryRequest(BaseModel):

    question: str



@router.post("/query")
def query_document(request: QueryRequest):


    # Check document uploaded

    if store.faiss_index is None:

        return {
            "error": "Upload document first"
        }



    # Convert question into embedding

    query_embedding = model.encode(
        request.question
    )



    # Retrieve relevant chunks

    results = search_chunks(

        query_embedding=query_embedding,

        index=store.faiss_index,

        chunks=store.chunks,

        k=3

    )



    print("\n========== Retrieved Chunks ==========")


    for i,chunk in enumerate(results,1):

        print(f"\nChunk {i}")

        print("-------------------")

        print(chunk)



    # Create context

    context = "\n\n".join(results)



    # Limit context for LLM

    context = context[:4000]



    # Generate answer

    answer = generate_answer(

        request.question,

        context

    )



    return {


        "question": request.question,


        "answer": answer,


        "sources": results


    }