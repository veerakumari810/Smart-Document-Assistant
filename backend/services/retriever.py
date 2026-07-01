import faiss
import numpy as np


def search_chunks(
        query_embedding,
        index,
        chunks,
        k=3
):


    query_embedding = np.array(
        [query_embedding]
    ).astype("float32")


    # Normalize query
    faiss.normalize_L2(
        query_embedding
    )


    scores, ids = index.search(
        query_embedding,
        k
    )


    results=[]


    print("\nRetrieved Chunks:")


    for position,i in enumerate(ids[0]):


        score = scores[0][position]


        print(
            "Similarity:",
            score
        )


        if i != -1 and score > 0.45:

            results.append(
                chunks[i]
            )


    return results