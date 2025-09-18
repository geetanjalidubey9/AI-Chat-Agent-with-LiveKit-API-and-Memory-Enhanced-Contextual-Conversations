import chromadb
import os
from dotenv import load_dotenv
import logging

load_dotenv()
logging.basicConfig(level=logging.INFO)

class ChromaDB:
    def __init__(self):
        try:
            self.client = chromadb.CloudClient(
                api_key=os.getenv('CHROMA_API_KEY'),
                tenant=os.getenv('CHROMA_TENANT'),
                database=os.getenv('CHROMA_DATABASE')
            )
            self.collection = self._get_or_create_collection("chat_memory")
        except Exception as e:
            logging.error(f"Failed to connect to ChromaDB: {e}")
            raise

    def _get_or_create_collection(self, name: str):
        collections = [c.name for c in self.client.list_collections()]
        if name not in collections:
            logging.info(f"Collection '{name}' not found. Creating it.")
            return self.client.create_collection(name=name)
        logging.info(f"Collection '{name}' exists.")
        return self.client.get_collection(name)

db_instance = ChromaDB()
collection = db_instance.collection
