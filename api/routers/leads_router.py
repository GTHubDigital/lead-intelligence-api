"""
Router responsável pelo endpoint de classificação de leads.
Endpoint: POST /v1/leads/classify
"""

from fastapi import APIRouter, Depends, status

from api.models import LeadRequest, LeadResponse
from api.utils import common_api_token, executar_prompt, get_logger

# Instancia o router e o logger
router = APIRouter()
logger = get_logger()


@router.post(
    path="/v1/leads/classify",
    response_model=LeadResponse,
    status_code=status.HTTP_200_OK,
    summary="Classificar lead",
    description="Recebe dados de um lead e usa IA para classificá-lo como SQL, MQL ou Frio.",
    tags=["Leads"],
    dependencies=[Depends(common_api_token)]
)
def classificar_lead(lead: LeadRequest) -> LeadResponse:
    """
    Classifica um lead de instituição de ensino superior usando o Claude.
    Retorna a classificação, justificativa e próxima ação recomendada.
    """
    logger.info(f"Requisição recebida | lead: {lead.nome} | curso: {lead.curso_interesse}")

    # Monta o prompt enviado para a IA
    prompt = f"""
    Você é um especialista em marketing educacional para cursos de pós-graduação.
    Analise os dados do lead abaixo e classifique-o em uma das categorias:

    - SQL (Sales Qualified Lead): lead com alto interesse e pronto para abordagem comercial
    - MQL (Marketing Qualified Lead): lead com interesse moderado, precisa de nutrição
    - Frio: lead com baixo interesse ou sem perfil para o curso

    Dados do lead:
    - Nome: {lead.nome}
    - Curso de interesse: {lead.curso_interesse}
    - Origem: {lead.origem}
    - Mensagem: {lead.mensagem}

    Responda EXATAMENTE neste formato:
    CLASSIFICACAO: [SQL, MQL ou Frio]
    JUSTIFICATIVA: [explique em 2 linhas o motivo da classificação]
    PROXIMA_ACAO: [descreva a ação recomendada para o time comercial]
    """

    logger.info("Enviando lead para classificação pelo Claude")
    resposta_ia = executar_prompt(prompt)

    # Extrai as partes da resposta
    linhas = resposta_ia.strip().split("\n")
    classificacao = ""
    justificativa = ""
    proxima_acao = ""

    for linha in linhas:
        if linha.startswith("CLASSIFICACAO:"):
            classificacao = linha.replace("CLASSIFICACAO:", "").strip()
        elif linha.startswith("JUSTIFICATIVA:"):
            justificativa = linha.replace("JUSTIFICATIVA:", "").strip()
        elif linha.startswith("PROXIMA_ACAO:"):
            proxima_acao = linha.replace("PROXIMA_ACAO:", "").strip()

    logger.info(f"Lead classificado como: {classificacao}")

    return LeadResponse(
        nome=lead.nome,
        classificacao=classificacao,
        justificativa=justificativa,
        proxima_acao=proxima_acao
    )