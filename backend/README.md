# Backend

Backend da aplicação construído com [FastAPI](https://fastapi.tiangolo.com/) e gerenciado com [uv](https://docs.astral.sh/uv/).

## Estrutura

```
backend/
├── main.py                # entrypoint: cria a app e inclui os routers
├── app/
│   ├── state.py           # estado compartilhado (contadores, uptime)
│   ├── models/
│   │   └── users.py       # schemas Pydantic e dataclass de usuário
│   └── routers/
│       ├── indicators.py  # GET /api/indicators
│       ├── stream.py      # GET /api/stream
│       └── users.py       # POST /api/users, POST /api/login
├── tests/                 # testes unitários (pytest)
│   └── test_users.py      # cadastro e login de usuários
├── first_agent.py         # exemplo isolado de agente LangChain
├── pyproject.toml         # dependências do projeto
└── uv.lock                # lockfile de dependências
```

## Dependências principais

- `fastapi[standard]`
- `langchain`
- `langchain-openai`

## Como executar

```bash
uv run fastapi dev main.py
```

A aplicação será iniciada em `http://localhost:8000`.

## Testes

Os testes unitários usam pytest (instalado como dependência de desenvolvimento):

```bash
uv run pytest
```

Cobrem os endpoints de usuários: cadastro (sucesso, e-mail duplicado, validações) e login (sucesso, credenciais inválidas).

## Endpoints

### `GET /api/indicators`

Retorna indicadores agrupados em três categorias:

```json
{
  "usage": {
    "total_conversations": 128,
    "total_messages": 1543,
    "avg_response_time_ms": 850,
    "tokens_used": 98234
  },
  "realtime": {
    "stream_requests": 0,
    "lines_streamed": 0
  },
  "system": {
    "status": "online",
    "uptime_seconds": 0,
    "model": "gpt-4o-mini"
  }
}
```

- `usage`: métricas ilustrativas/mockadas.
- `realtime`: contadores reais em memória (zeram ao reiniciar o servidor).
- `system`: status, uptime e modelo do agente.

### `GET /api/stream`

Retorna a mensagem do agente como um stream de texto, enviando uma linha a cada segundo. Incrementa os contadores `stream_requests` e `lines_streamed` expostos em `/api/indicators`.

### `POST /api/users`

Cadastra um usuário em memória (os dados se perdem ao reiniciar o servidor). Sem autenticação neste momento — isso ficará para um PR futuro.

Mínimo aceito:

```json
{
  "name": "Fulano da Silva",
  "email": "fulano@example.com",
  "password": "senha123"
}
```

- `name` — mínimo de 2 caracteres.
- `email` — deve ser um e-mail válido (salvo em minúsculas).
- `password` — mínimo de 6 caracteres.

Retorna `201` com o usuário (`name` e `email`, nunca a senha). Se o e-mail já estiver cadastrado, retorna `409`.

### `POST /api/login`

Valida e-mail + senha contra os cadastros em memória. Retorna `200` com o usuário (`name` e `email`). Credenciais inválidas retornam `401`.

```json
{
  "email": "fulano@example.com",
  "password": "senha123"
}
```

## CORS

O middleware CORS está configurado para permitir requisições originadas de `http://localhost:4200` (frontend em desenvolvimento).

## Exemplo de agente

O arquivo `first_agent.py` contém um exemplo de agente LangChain que utiliza a ferramenta `get_weather`. Ele pode ser executado isoladamente:

```bash
uv run python first_agent.py
```
