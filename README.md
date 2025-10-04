# Upload de Arquivos DIO - Desafio 1 - Azure

Este projeto é uma aplicação Streamlit para upload de imagens de cartões de crédito, utilizando Azure Blob Storage para armazenamento e Azure Document Intelligence para extração de informações.

## Funcionalidades

- Upload de imagens (PNG, JPG, JPEG)
- Armazenamento seguro no Azure Blob Storage
- Detecção automática de informações do cartão de crédito
- Validação visual dos resultados

## Pré-requisitos

- Python 3.8+
- Conta Azure com:
  - Azure Storage Account
  - Azure Document Intelligence (Form Recognizer)

## Instalação

1. Clone o repositório
2. Crie um ambiente virtual: `python -m venv venv`
3. Ative o ambiente: `venv\Scripts\activate` (Windows)
4. Instale as dependências: `pip install -r requirements.txt`

## Configuração

1. Crie um arquivo `.env` na raiz do projeto
2. Adicione suas credenciais Azure:

```
AZURE_STORAGE_CONNECTION_STRING=your_connection_string
CONTAINER_NAME=your_container_name
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=your_endpoint
AZURE_DOCUMENT_INTELLIGENCE_KEY=your_key
```

## Execução

Execute o comando: `venv\Scripts\streamlit.exe run src/app.py`

Acesse http://localhost:8503 no navegador.

## Estrutura do Projeto

```
├── src/
│   ├── app.py                 # Aplicação principal Streamlit
│   └── services/
│       ├── blob_service.py    # Serviço de upload para Azure Blob
│       └── credit_card_service.py  # Serviço de detecção de cartão
├── utils/
│   └── config.py              # Configurações do projeto
├── requirements.txt           # Dependências
└── README.md                  # Documentação
```

## Logs

Os logs são gravados no console com nível INFO. Verifique o terminal para mensagens de erro ou sucesso.

## Segurança

- Credenciais armazenadas em variáveis de ambiente
- Não exponha o arquivo `.env` no controle de versão
- Use HTTPS em produção

## Contribuição

1. Faça fork do projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request
