import os

import chromadb
from chromadb.utils import embedding_functions


def init_persistent_chroma(
    storage_directory: str = "./data/chroma_data",
    collection_name: str = "helpdesk_knowledge_base"
) -> tuple[chromadb.ClientAPI, chromadb.Collection]:
    """
    Initializes a persistent ChromaDB client and collection.

    Args:
        storage_directory (str): The directory where the ChromaDB data will be stored.
        collection_name (str): The name of the collection to create or access.

    Returns:
        tuple[chromadb.ClientAPI, chromadb.Collection]: A tuple containing the ChromaDB client and the collection.
    """
    # 1. Ensure the persistent storage directory exists
    os.makedirs(storage_directory, exist_ok=True)

    # 2. Configure and initialize the Persistent Client
    client = chromadb.PersistentClient(
        path=storage_directory,
        settings=chromadb.Settings(
            anonymized_telemetry=False,
            allow_reset=True
        )
    )

    # 3. Configure the Ollama Embedding Function (Local via Apple Silicon)
    # Note: Llama 3 is primarily a generative model. You may want to use a dedicated 
    # embedding model like 'nomic-embed-text' via Ollama for better vector search quality.
    ollama_ef = embedding_functions.OllamaEmbeddingFunction(
        url="http://localhost:11434/api/embeddings",
        model_name="nomic-embed-text" 
    )

    # 4. Initialize the Collection with the correct distance metric
    # Cosine distance is generally recommended for semantic textual embeddings
    collection = client.get_or_create_collection(
        name=collection_name,
        embedding_function=ollama_ef,
        metadata={
            "hnsw:space": "cosine"
        }
    )

    return client, collection