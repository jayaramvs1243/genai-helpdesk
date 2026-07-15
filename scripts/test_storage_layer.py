from src.storage.schemas import SourceType, DocumentMetadata
import src.storage.client as storage_client

client, collection =storage_client.init_persistent_chroma()