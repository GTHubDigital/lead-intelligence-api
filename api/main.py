"""
Ponto de entrada da aplicação Lead Intelligence API.
Responsável por instanciar o FastAPI e registrar os routers.
"""

from fastapi import FastAPI

from api.routers import campaigns_router, leads_router

# Instancia o FastAPI com informações da documentação
app = FastAPI(
    title="Lead Intelligence API",
    description="API de Inteligência de Leads para instituições de ensino superior. "
                "Classifica leads e analisa campanhas de marketing usando IA (Claude).",
    version="1.0.0",
)

# Registra os routers (endpoints)
app.include_router(leads_router.router)
app.include_router(campaigns_router.router)


@app.get("/", tags=["Status"])
def health_check():
    """Verifica se a API está no ar."""
    return {"status": "online", "api": "Lead Intelligence API", "versao": "1.0.0"}