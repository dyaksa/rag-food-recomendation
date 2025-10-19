import chromadb
from chromadb.utils import embedding_functions


def create_collection(collection_name: str, collection_metadata: dict = {}):
    client = chromadb.Client()
    try:
        client.delete_collection(name=collection_name)
    except Exception as e:
        pass

    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    collection = client.create_collection(
        name=collection_name,
        metadata=collection_metadata,
        configuration={
            "hnsw": {"space": "cosine"},
            "embedding_function": ef,
        },
    )

    return collection
