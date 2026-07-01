import faiss
import pickle
import os

FAISS_PATH = "backend/database/faiss/index.faiss"
CHUNKS_PATH = "backend/database/metadata/chunks.pkl"


class Store:

    def __init__(self):
        self.faiss_index = None
        self.chunks = []


    def save(self, index, chunks):

        self.faiss_index = index
        self.chunks = chunks

        os.makedirs(
            "backend/database/faiss",
            exist_ok=True
        )

        faiss.write_index(
            index,
            FAISS_PATH
        )

        os.makedirs(
            "backend/database/metadata",
            exist_ok=True
        )

        with open(
            CHUNKS_PATH,
            "wb"
        ) as f:
            pickle.dump(
                chunks,
                f
            )


    def load(self):

        if os.path.exists(FAISS_PATH):
            self.faiss_index = faiss.read_index(
                FAISS_PATH
            )

        if os.path.exists(CHUNKS_PATH):
            with open(
                CHUNKS_PATH,
                "rb"
            ) as f:
                self.chunks = pickle.load(f)


store = Store()