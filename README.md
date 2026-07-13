# Lead Intelligence API

API REST de Inteligência de Leads para instituições de ensino superior, desenvolvida como trabalho final da disciplina **Construção de APIs para Inteligência Artificial** (UFG).

A API disponibiliza dois serviços de IA que apoiam o time de marketing e comercial de uma instituição de pós-graduação:

1. **Classificação de leads** — analisa os dados de um potencial aluno e o classifica como SQL, MQL ou Frio
2. **Análise de campanhas** — calcula métricas de performance e gera insights estratégicos

O motor de IA utilizado é a **API da Anthropic (Claude)**.

---

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem base |
| FastAPI | Framework da API REST |
| Pydantic | Validação de dados |
| Anthropic (Claude) | Motor de Inteligência Artificial |
| python-dotenv | Gerenciamento de variáveis de ambiente |
| uv | Gerenciador de pacotes e ambiente virtual |

---

## Estrutura do projeto
lead-intelligence-api/
├── api/
│   ├── main.py                 # Instancia o FastAPI e registra os routers
│   ├── models.py               # Modelos Pydantic (validação de dados)
│   ├── utils.py                # Logger, autenticação e chamada à IA
│   └── routers/
│       ├── leads_router.py     # Endpoint de classificação de leads
│       └── campaigns_router.py # Endpoint de análise de campanhas
├── .env                        # Variáveis de ambiente (não versionado)
├── .env.sample                 # Modelo das variáveis necessárias
├── .gitignore
├── pyproject.toml              # Dependências do projeto
└── README.md

---

## Como executar

### 1. Pré-requisitos

- Python 3.12 ou superior
- Gerenciador de pacotes `uv`

Caso não tenha o `uv` instalado:
```bash
pip install uv
```

### 2. Clonar o repositório

```bash
git clone https://github.com/GTHubDigital/lead-intelligence-api.git
cd lead-intelligence-api
```

### 3. Instalar as dependências

```bash
uv sync
```

### 4. Configurar as variáveis de ambiente

Crie o arquivo `.env` a partir do modelo:

```bash
cp .env.sample .env
```

Edite o arquivo `.env` e preencha as variáveis:
ANTHROPIC_API_KEY=sua_chave_da_anthropic
API_TOKEN=seu_token_de_autenticacao

> A chave da Anthropic pode ser obtida em https://console.anthropic.com

### 5. Ativar o ambiente virtual

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
source .venv/bin/activate
```

### 6. Executar a aplicação

```bash
uvicorn api.main:app --reload
```

A API estará disponível em `http://localhost:8000`

### 7. Acessar a documentação

A documentação interativa (Swagger) é gerada automaticamente:
http://localhost:8000/docs

---

## Endpoints

### `GET /`

Health check — verifica se a API está no ar.

**Resposta:**
```json
{
  "status": "online",
  "api": "Lead Intelligence API",
  "versao": "1.0.0"
}
```

---

### `POST /v1/leads/classify`

Classifica um lead como **SQL**, **MQL** ou **Frio**, com justificativa e ação recomendada.

**Autenticação:** obrigatória via parâmetro `api_token`

**Requisição:**
```json
{
  "nome": "Carlos Mendes",
  "email": "carlos@email.com",
  "telefone": "62999990000",
  "curso_interesse": "Direito Tributário",
  "origem": "Google Ads",
  "mensagem": "Tenho interesse em começar o curso no próximo semestre, já trabalho na área fiscal e preciso me especializar."
}
```

**Resposta:**
```json
{
  "nome": "Carlos Mendes",
  "classificacao": "SQL",
  "justificativa": "Lead demonstra alto interesse com timeline definida, perfil profissional alinhado à especialização e necessidade clara de qualificação.",
  "proxima_acao": "Contato comercial direto via telefone ou e-mail para apresentar proposta e discutir cronograma de início."
}
```

---

### `POST /v1/campaigns/analyze`

Analisa as métricas de uma campanha de marketing, calculando CTR, CPL e taxa de conversão, e gerando insights via IA.

**Autenticação:** obrigatória via parâmetro `api_token`

**Requisição:**
```json
{
  "nome_campanha": "Pós Direito Tributário - Janeiro 2026",
  "canal": "Google Ads",
  "investimento": 15000.00,
  "impressoes": 250000,
  "cliques": 3750,
  "leads_gerados": 180,
  "matriculas": 12
}
```

**Resposta:**
```json
{
  "nome_campanha": "Pós Direito Tributário - Janeiro 2026",
  "ctr": "1.50%",
  "cpl": "R$ 83.33",
  "taxa_conversao": "6.67%",
  "avaliacao": "Regular",
  "insights": "A campanha apresenta CTR aceitável, porém com taxa de conversão final baixa, indicando possível problema no funil de vendas pós-clique. Recomenda-se revisar a qualidade dos leads e implementar nurturing automático."
}
```

---

## Requisitos técnicos implementados

| Requisito | Implementação |
|---|---|
| **Validação de dados** | Modelos Pydantic (`BaseModel`) em `models.py`, com `response_model` em cada endpoint. Dados inválidos retornam `422 Unprocessable Entity` |
| **Tratamento de erros** | `HTTPException` para erros de cliente (4xx). Token inválido retorna `401 Unauthorized` |
| **Logs** | Biblioteca padrão `logging`, com configuração centralizada na função `get_logger()` em `utils.py` |
| **Segurança** | Autenticação por token via `Depends(common_api_token)`. Chaves secretas em `.env`, protegido pelo `.gitignore` |
| **Versionamento** | Prefixo `/v1/` em todas as rotas de negócio |
| **Documentação** | Swagger/OpenAPI gerado automaticamente pelo FastAPI, com `summary`, `description` e `tags` em cada endpoint |

---

## Códigos de retorno

| Código | Significado |
|---|---|
| `200` | Requisição processada com sucesso |
| `401` | Token de autenticação inválido |
| `422` | Dados da requisição inválidos ou incompletos |
| `500` | Erro interno do servidor |

---

## Autor

Thiago Viana Pires