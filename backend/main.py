from fastapi import FastAPI

from backend.routes.upload import router as upload_router
from backend.routes.query import router as query_router
from backend.database.store import store

app = FastAPI(title="Smart Document Assistant API")


@app.on_event("startup")
def startup_event():
    store.load()
    print("FAISS Database Loaded Successfully")


app.include_router(upload_router)
app.include_router(query_router)


@app.get("/")
def home():
    return {
        "message": "Smart Document Assistant API Running"
    }