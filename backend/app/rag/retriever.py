from app.rag.vectorstore import collection
from app.rag.embeddings import get_embedding


def retrieve(query, top_k=5):

    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results