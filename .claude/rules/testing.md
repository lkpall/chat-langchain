---
paths:
  - "backend/tests/**/*.py"
  - "frontend/**/*.spec.ts"
---

# Testes

## Backend (`backend/`, pytest)

Comandos para rodar os testes: veja a seção "Comandos" no
[CLAUDE.md](../CLAUDE.md) raiz.

- Os testes ficam em `backend/tests/`, um arquivo por router/módulo (por
  exemplo, `tests/test_users.py` para `app/routers/users.py`). Siga esse
  mapeamento para novos routers.
- Use o `TestClient` do FastAPI contra o `app` real de `main.py`, em vez de
  chamar as funções do router diretamente — isso exercita o roteamento, a
  injeção de dependências e os response models da mesma forma que um cliente
  real faria.
- O estado é em memória e em nível de módulo (veja [database.md](database.md)),
  então ele vaza entre os testes a menos que seja resetado. Resete o
  armazenamento em memória relevante (o dict `users`, ou campos de
  `app.state.state`) numa fixture ou no início de cada teste que dependa de
  um estado limpo — não assuma a ordem dos testes nem dependa dos efeitos
  colaterais de um teste para outro.
- Prefira `assert` simples com `pytest`, sem helpers de assertion
  customizados — mantenha os testes legíveis para estudantes, de acordo com
  o espírito de "manter as mudanças simples e legíveis" do projeto.
- Ao adicionar um novo router, adicione pelo menos um teste de caminho feliz
  e um teste de caminho de erro/validação (por exemplo, usuário duplicado,
  login inválido) — espelhe a cobertura já existente em `test_users.py`.

## Frontend (`frontend/`, Angular 21)

Comando: `npm test` (veja a seção "Comandos" no [CLAUDE.md](../CLAUDE.md) raiz).

- Ainda não existe uma suíte de testes de frontend além dos padrões do
  scaffold do Angular CLI. Ao adicionar testes para um componente, coloque-os
  como `*.spec.ts` ao lado do componente, seguindo a convenção do Angular.
- Como as páginas chamam serviços HTTP reais (`indicators.service.ts`,
  `user.service.ts`) contra `http://localhost:8000`, os testes unitários
  devem mockar o `HttpClient` (por exemplo, via `HttpTestingController`) em
  vez de chamar o backend real — não exija que o servidor de dev do backend
  esteja rodando para que `npm test` passe.

## Geral

- Não há configuração de CI neste repositório atualmente. Rodar os comandos
  acima localmente antes de entregar uma mudança é o único loop de
  verificação — realmente rode-os; não apenas descreva o que você esperaria
  que acontecesse.
- Não há linter configurado para o backend (veja o CLAUDE.md raiz); não
  invente comandos de lint que não existem. `prettier` está configurado
  apenas para o frontend.
