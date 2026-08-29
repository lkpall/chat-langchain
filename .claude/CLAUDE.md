# CLAUDE.md

Este arquivo fornece orientações para o Claude Code (claude.ai/code) ao trabalhar com o código deste repositório.

## Visão geral do projeto

Aplicação full-stack de exemplo: um backend FastAPI + LangChain e um frontend Angular 21, com uma página de dashboard e uma página de chat com streaming. Escrito para fins didáticos (`exemplos_aulas`), então mantenha as mudanças simples e legíveis.

## Comandos

### Backend (`backend/`, Python 3.12, gerenciado com `uv`)

```bash
cd backend
uv run fastapi dev main.py     # servidor de dev em http://localhost:8000
uv run pytest                  # roda todos os testes
uv run pytest tests/test_users.py::test_name   # roda um teste específico
uv run python first_agent.py   # roda o exemplo standalone do agente LangChain
```

### Frontend (`frontend/`, Angular 21)

```bash
cd frontend
npm install
npm start                      # servidor de dev em http://localhost:4200
npm run build                  # build de produção -> dist/frontend
npm run watch                  # build em modo dev com watch
npm test                       # testes unitários (Karma/Vitest via Angular CLI)
```

O frontend espera que o backend esteja rodando em `http://localhost:8000`; suba o backend primeiro ao testar páginas que chamam a API. O CORS do backend está atualmente fixado para permitir apenas `http://localhost:4200`.

## Regras detalhadas

As orientações de arquitetura, banco de dados, testes e segurança estão
divididas em arquivos modulares em `.claude/rules/` — leia o arquivo
relevante antes de fazer mudanças relacionadas, não confie só neste resumo:

- [.claude/rules/architecture.md](rules/architecture.md) — estrutura do
  backend/frontend, onde colocar código novo, como adicionar uma feature de
  ponta a ponta.
- [.claude/rules/database.md](rules/database.md) — o `AppState` em memória e
  o armazenamento de usuários, e o que fazer se uma persistência real for
  adicionada.
- [.claude/rules/testing.md](rules/testing.md) — como rodar e escrever
  testes de backend/frontend, incluindo o reset do estado em memória entre
  testes.
- [.claude/rules/security.md](rules/security.md) — os atalhos intencionais
  de autenticação da demo, o que está dentro/fora de escopo "consertar", e
  regras gerais para código novo.

## Notas

- Não há linter configurado para o backend; `prettier` está presente para o frontend (`.prettierrc`).
- Login/cadastro são apenas para demonstração: senhas são armazenadas e comparadas em texto puro em memória, sem sessão/token de autenticação — não trate isso como uma implementação real de autenticação ao estendê-la. Veja [.claude/rules/security.md](rules/security.md).
