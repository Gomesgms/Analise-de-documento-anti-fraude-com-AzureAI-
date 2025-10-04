import os
import logging
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest

# Configura logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Importa a configuração do Azure
try:
    from utils.config import Config
except ModuleNotFoundError:
    logger.error("Não foi possível importar Config. Verifique utils/config.py")
    Config = None

def detect_credit_card_info(blob_url):
    """
    Função para detectar informações de cartão de crédito a partir de uma URL de imagem no Azure Blob Storage.
    Retorna um dicionário com 'card_name', 'bank_name', 'expiry_date' se detectado, ou None se não.
    """
    if Config is None or not Config.ENDPOINT or not Config.KEY:
        return None

    try:
        # Cria o cliente do Document Intelligence
        client = DocumentIntelligenceClient(
            endpoint=Config.ENDPOINT,
            credential=AzureKeyCredential(Config.KEY)
        )

        # Faz a análise do documento usando o modelo prebuilt-creditCard
        poller = client.begin_analyze_document(
            "prebuilt-creditCard",
            AnalyzeDocumentRequest(url_source=blob_url)
        )
        result = poller.result()

        # Verifica se há documentos detectados
        if result.documents:
            fields = result.documents[0].fields

            # Extrai os campos relevantes
            card_name = fields.get("CardHolderName", {}).get("valueString", "")
            bank_name = fields.get("IssuingBank", {}).get("valueString", "")
            expiry_date = fields.get("ExpirationDate", {}).get("valueString", "")

            # Retorna o dicionário se pelo menos um campo foi detectado
            if card_name or bank_name or expiry_date:
                return {
                    "card_name": card_name,
                    "bank_name": bank_name,
                    "expiry_date": expiry_date
                }

    except Exception as ex:
        logger.error(f"Erro ao detectar informações do cartão: {ex}")

    return None
