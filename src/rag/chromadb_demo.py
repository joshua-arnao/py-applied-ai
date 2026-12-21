import os
import chromadb

from dotenv import load_dotenv
from chromadb.utils import embedding_functions
from PIL.ImageShow import im

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def create_chroma_client(persist: bool = True):
    if persist:
        return chromadb.PersistentClient(path="./data/chromadb")
    else:
        return chromadb.EphemeralClient


def create_collection(client, name: str):
    """Crear una colección"""
    openai_em = embedding_functions.OpenAIEmbeddingFunction(
        api_key=OPENAI_API_KEY,
        model_name="text-embedding-3-small"
    )

    collecton = client.get_or_create_collection(
        name=name,
        embedding_functions=openai_em,
        metadata={
            "description": "Base de concomiento del curso"
        }
    )

    return collecton


def add_document(collection, documents: list[dict]) -> None:
    """Agrega docuemtos a ChromaDB"""
    collection.add(
        ids=[doc["ids"] for doc in documents],
        documents=[doc["texto"] for doc in documents],
        metadatas=[doc["metadata"] for doc in documents]
    )

    print(f"OK {len(documents)} documentos agregados a ChromaDB")
