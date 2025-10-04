import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

class Config:
    # Configurações do Azure Blob Storage
    AZURE_STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING", "")
    CONTAINER_NAME = os.getenv("CONTAINER_NAME", "")

    # Configurações do Azure Document Intelligence
    ENDPOINT = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT", "")
    KEY = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY", "")
