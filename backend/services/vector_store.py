import faiss
import numpy as np


def create_faiss_index(embeddings):

    embeddings = np.array(
        embeddings
    ).astype("float32")


    # Normalize embeddings for cosine similarity
    faiss.normalize_L2(
        embeddings
    )


    dimension = embeddings.shape[1]


    index = faiss.IndexFlatIP(
        dimension
    )


    index.add(
        embeddings
    )


    return index