"""
Modelos Pydantic para validação de dados da API.
Define o formato esperado nas requisições e respostas de cada endpoint.
"""

from pydantic import BaseModel, Field


# ─── ENDPOINT: /v1/leads/classify ────────────────────────────────────────────

class LeadRequest(BaseModel):
    """Dados de entrada para classificação de um lead."""

    nome: str = Field(description="Nome completo do lead")
    email: str = Field(description="E-mail do lead")
    telefone: str = Field(description="Telefone de contato")
    curso_interesse: str = Field(description="Curso de interesse (ex: Direito Tributário)")
    origem: str = Field(description="Origem do lead (ex: Google Ads, Instagram, Indicação)")
    mensagem: str = Field(description="Mensagem ou comentário deixado pelo lead")


class LeadResponse(BaseModel):
    """Dados de saída após classificação do lead."""

    nome: str = Field(description="Nome do lead")
    classificacao: str = Field(description="Classificação: MQL, SQL ou Frio")
    justificativa: str = Field(description="Explicação da classificação")
    proxima_acao: str = Field(description="Ação recomendada para o time comercial")


# ─── ENDPOINT: /v1/campaigns/analyze ─────────────────────────────────────────

class CampaignRequest(BaseModel):
    """Dados de entrada para análise de uma campanha de marketing."""

    nome_campanha: str = Field(description="Nome da campanha")
    canal: str = Field(description="Canal utilizado (ex: Google Ads, Meta Ads, E-mail)")
    investimento: float = Field(description="Valor investido em reais")
    impressoes: int = Field(description="Número de impressões")
    cliques: int = Field(description="Número de cliques")
    leads_gerados: int = Field(description="Quantidade de leads gerados")
    matriculas: int = Field(description="Quantidade de matrículas realizadas")


class CampaignResponse(BaseModel):
    """Dados de saída após análise da campanha."""

    nome_campanha: str = Field(description="Nome da campanha analisada")
    ctr: str = Field(description="Taxa de cliques (CTR)")
    cpl: str = Field(description="Custo por lead (CPL)")
    taxa_conversao: str = Field(description="Taxa de conversão de leads em matrículas")
    avaliacao: str = Field(description="Avaliação geral: Ótima, Boa, Regular ou Ruim")
    insights: str = Field(description="Análise detalhada e recomendações da IA")