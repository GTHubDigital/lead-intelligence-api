"""
Router responsável pelo endpoint de análise de campanhas de marketing.
Endpoint: POST /v1/campaigns/analyze
"""

from fastapi import APIRouter, Depends, status

from api.models import CampaignRequest, CampaignResponse
from api.utils import common_api_token, executar_prompt, get_logger

# Instancia o router e o logger
router = APIRouter()
logger = get_logger()


@router.post(
    path="/v1/campaigns/analyze",
    response_model=CampaignResponse,
    status_code=status.HTTP_200_OK,
    summary="Analisar campanha de marketing",
    description="Recebe métricas de uma campanha e usa IA para gerar análise e recomendações.",
    tags=["Campanhas"],
    dependencies=[Depends(common_api_token)]
)
def analisar_campanha(campanha: CampaignRequest) -> CampaignResponse:
    """
    Analisa métricas de campanha de marketing educacional usando o Claude.
    Calcula CTR, CPL e taxa de conversão, e retorna insights e recomendações.
    """
    logger.info(f"Requisição recebida | campanha: {campanha.nome_campanha} | canal: {campanha.canal}")

    # Calcula as métricas antes de enviar para a IA
    ctr = (campanha.cliques / campanha.impressoes * 100) if campanha.impressoes > 0 else 0
    cpl = (campanha.investimento / campanha.leads_gerados) if campanha.leads_gerados > 0 else 0
    taxa_conversao = (campanha.matriculas / campanha.leads_gerados * 100) if campanha.leads_gerados > 0 else 0

    logger.info(f"Métricas calculadas | CTR: {ctr:.2f}% | CPL: R${cpl:.2f} | Conversão: {taxa_conversao:.2f}%")

    # Monta o prompt enviado para a IA
    prompt = f"""
    Você é um especialista em marketing educacional para cursos de pós-graduação.
    Analise os dados da campanha abaixo e forneça uma avaliação detalhada.

    Dados da campanha:
    - Nome: {campanha.nome_campanha}
    - Canal: {campanha.canal}
    - Investimento: R$ {campanha.investimento:.2f}
    - Impressões: {campanha.impressoes}
    - Cliques: {campanha.cliques}
    - CTR (taxa de cliques): {ctr:.2f}%
    - Leads gerados: {campanha.leads_gerados}
    - Custo por lead (CPL): R$ {cpl:.2f}
    - Matrículas realizadas: {campanha.matriculas}
    - Taxa de conversão: {taxa_conversao:.2f}%

    Responda EXATAMENTE neste formato:
    AVALIACAO: [Ótima, Boa, Regular ou Ruim]
    INSIGHTS: [análise detalhada em 3 a 5 linhas com pontos positivos, negativos e recomendações]
    """

    logger.info("Enviando campanha para análise pelo Claude")
    resposta_ia = executar_prompt(prompt)

    # Extrai as partes da resposta
    avaliacao = ""
    insights = ""

    linhas = resposta_ia.strip().split("\n")
    insights_linhas = []
    capturando_insights = False

    for linha in linhas:
        if linha.startswith("AVALIACAO:"):
            avaliacao = linha.replace("AVALIACAO:", "").strip()
        elif linha.startswith("INSIGHTS:"):
            insights_linhas.append(linha.replace("INSIGHTS:", "").strip())
            capturando_insights = True
        elif capturando_insights and linha.strip():
            insights_linhas.append(linha.strip())

    insights = " ".join(insights_linhas)

    logger.info(f"Campanha avaliada como: {avaliacao}")

    return CampaignResponse(
        nome_campanha=campanha.nome_campanha,
        ctr=f"{ctr:.2f}%",
        cpl=f"R$ {cpl:.2f}",
        taxa_conversao=f"{taxa_conversao:.2f}%",
        avaliacao=avaliacao,
        insights=insights
    )