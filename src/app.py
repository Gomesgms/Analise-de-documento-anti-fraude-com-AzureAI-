import streamlit as st
import certifi
import os
import logging

# Configura o Python para usar o arquivo de certificados confiáveis do certifi
os.environ['SSL_CERT_FILE'] = certifi.where()

from services.blob_service import upload_blob
from services.credit_card_service import detect_credit_card_info

# Configura logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def configure_interface():
    st.title("Upload de Arquivos DIO - Desafio 1 - Azure _ Fake docs")
    uploaded_file = st.file_uploader("Escolha um arquivo", type=["png", "jpg", "jpeg"])

    if uploaded_file is not None:  
        fileName = uploaded_file.name
        # ENVIAR PARA O BLOB
        blob_url = upload_blob(uploaded_file, fileName)
        if blob_url:
            st.write(f"Arquivo {fileName} enviado com sucesso para o Azure Blob Storage")
            credit_card_info = detect_credit_card_info(blob_url)
            show_image_validation(blob_url, credit_card_info)
        else:
            st.write(f"Erro ao enviar o arquivo {fileName} para o Azure Blob Storage")

def show_image_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem enviada", use_container_width=True)
    st.write("Resultado da validação")
    if credit_card_info and "card_name" in credit_card_info:
        st.markdown("<h1 style='color: green;'>Cartão Válido</h1>", unsafe_allow_html=True)
        st.write(f"Nome do Titular: {credit_card_info['card_name']}")
        st.write(f"Banco Emissor: {credit_card_info['bank_name']}")
        st.write(f"Data de validade: {credit_card_info['expiry_date']}")
    else:
        st.markdown("<h1 style='color: red;'>Cartão Inválido</h1>", unsafe_allow_html=True)
        st.write("Este não é um cartão de crédito válido")

if __name__ == "__main__":  
    configure_interface()
