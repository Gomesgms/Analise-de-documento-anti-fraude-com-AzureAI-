import os
import logging
from azure.storage.blob import BlobServiceClient

# Configura logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Importa a configuração do Azure
try:
    from utils.config import Config
except ModuleNotFoundError:
    logger.error("Não foi possível importar Config. Verifique utils/config.py")
    Config = None


def upload_blob(file, file_name):
    """
    Função para enviar arquivos para o Azure Blob Storage.
    Retorna a URL do blob se sucesso, ou None se houver erro.
    """
    if Config is None:
        logger.error("Configuração não encontrada. Verifique utils/config.py")
        return None

    try:
        # Cria o cliente do Blob Storage usando a connection string
        blob_service_client = BlobServiceClient.from_connection_string(
            Config.AZURE_STORAGE_CONNECTION_STRING
        )

        # Obtém o blob client do container + nome do arquivo
        blob_client = blob_service_client.get_blob_client(
            container=Config.CONTAINER_NAME,
            blob=file_name
        )

        # Faz o upload, sobrescrevendo se já existir
        blob_client.upload_blob(file, overwrite=True)

        logger.info(f"Arquivo {file_name} enviado com sucesso para o Azure Blob Storage")
        # Retorna a URL pública do arquivo
        return blob_client.url

    except Exception as ex:
        logger.error(f"Erro ao enviar o arquivo para o Azure Blob Storage: {ex}")
        return None

