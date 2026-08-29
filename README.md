# Chat LangChain

Projeto full-stack de exemplo com um backend Python (FastAPI + LangChain) e um frontend Angular 21, contendo uma página de indicadores e uma página de chat com streaming.

## Estrutura

```
chat-langchain/
├── backend/     # FastAPI + LangChain
└── frontend/    # Angular 21
```

## Funcionalidades

- **Página inicial** (`/`): dashboard com indicadores consumidos do backend via `GET /api/indicators`.
- **Página de chat** (`/chat`): interface de mensagens que consome o endpoint de streaming `GET /api/stream`, exibindo as respostas do agente progressivamente.
- **Backend**: expõe os endpoints da API, rastreia métricas em tempo real e servirá como ponto de integração para o agente LangChain.

## Pré-requisitos

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (para gerenciar o backend)
- Node.js 20+ com npm 11+

## Como executar

### 1. Backend

```bash
cd backend
uv run fastapi dev main.py
```

O backend ficará disponível em `http://localhost:8000`.

Endpoints principais:

- `GET /api/indicators` — métricas de uso, tempo real e status do sistema.
- `GET /api/stream` — stream de mensagens do agente.
- `POST /api/users` — cadastro de usuário em memória.
- `POST /api/login` — valida credenciais contra os cadastros em memória (sem autenticação neste PR).

### 2. Frontend

```bash
cd frontend
npm install
npm start
```

Acesse `http://localhost:4200`.

## Tecnologias

- **Backend**: FastAPI, LangChain, Python 3.12
- **Frontend**: Angular 21, TypeScript, SCSS, SSR

## Licença

MIT
