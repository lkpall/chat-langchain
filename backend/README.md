# Backend

Backend da aplicação construído com [FastAPI](https://fastapi.tiangolo.com/) e gerenciado com [uv](https://docs.astral.sh/uv/).

## Estrutura

- `main.py` — aplicação FastAPI com endpoints `/api/indicators` e `/api/stream`.
- `first_agent.py` — exemplo isolado de agente LangChain.
- `pyproject.toml` — dependências do projeto.
- `uv.lock` — lockfile de dependências.

## Dependências principais

- `fastapi[standard]`
- `langchain`
- `langchain-openai`

## Como executar

```bash
uv run fastapi dev main.py
```

A aplicação será iniciada em `http://localhost:8000`.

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

## CORS

O middleware CORS está configurado para permitir requisições originadas de `http://localhost:4200` (frontend em desenvolvimento).

## Exemplo de agente

O arquivo `first_agent.py` contém um exemplo de agente LangChain que utiliza a ferramenta `get_weather`. Ele pode ser executado isoladamente:

```bash
uv run python first_agent.py
```
