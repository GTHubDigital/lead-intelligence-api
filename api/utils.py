"""
Funções utilitárias compartilhadas por toda a aplicação.
Inclui: logger, autenticação e chamada à IA (Anthropic).
"""

import logging
import os

from anthropic import Anthropic
from dotenv import find_dotenv, load_dotenv
from fastapi import HTTPException, status

# Carrega as variáveis do arquivo .env
load_dotenv(find_dotenv(), override=True)

# Lê as variáveis de ambiente
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
API_TOKEN = os.getenv("API_TOKEN")

# Instancia o cliente da Anthropic
cliente_anthropic = Anthropic(api_key=ANTHROPIC_API_KEY)


def get_logger() -> logging.Logger:
    """
    Retorna um logger configurado e padronizado para toda a aplicação.
    Centralizado aqui para garantir o mesmo formato em todos os arquivos.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger("lead-intelligence-api")


def common_api_token(api_token: str) -> dict:
    """
    Valida o token de autenticação recebido na requisição.
    Usado como dependência (Depends) nos endpoints protegidos.
    """
    logger = get_logger()
    logger.info(f"Token recebido: {api_token[:8]}...")

    if api_token != API_TOKEN:
        logger.warning("Token de autenticação inválido")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autenticação inválido"
        )

    return {"api_token": api_token}


def executar_prompt(prompt: str, modelo: str = "claude-haiku-4-5-20251001") -> str:
    """
    Envia um prompt para o Claude e retorna a resposta em texto.
    Modelo padrão: claude-haiku (rápido e econômico para classificações).
    """
    logger = get_logger()
    logger.info(f"Enviando prompt para o Claude | modelo: {modelo}")

    resposta = cliente_anthropic.messages.create(
        model=modelo,
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    resultado = resposta.content[0].text
    logger.info("Resposta recebida do Claude com sucesso")
    return resultado