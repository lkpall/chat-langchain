---
paths:
  - "backend/app/state.py"
  - "backend/app/models/**/*.py"
  - "backend/app/routers/**/*.py"
---

# Banco de dados

## Estado atual

Não há um banco de dados real neste projeto. `app/state.py` define uma única
instância do dataclass `AppState` em processo (`state`), compartilhada entre
os routers, e `users.py` armazena usuários num simples `dict[str, UserRecord]`
em nível de módulo. Ambos são resetados a cada restart. Trate isso como
intencional para um exemplo didático, não como uma lacuna a ser silenciosamente
"corrigida" com persistência.

## Trabalhando com o estado em memória

- Nunca introduza uma segunda fonte de verdade concorrente (por exemplo, um
  novo dict em nível de módulo dentro de um router) para dados que
  conceitualmente pertencem ao `AppState`. Em vez disso, adicione um campo ao
  `AppState` e leia/escreva a partir dos routers.
- Mantenha o `AppState` como um dataclass simples, com campos simples
  (contadores, timestamps, dicts/listas pequenos). Ele não é uma camada de
  cache — não adicione TTLs, eviction ou mecanismos de lock a ele; a
  aplicação é single-process e síncrona o suficiente para que isso não seja
  necessário para fins didáticos.
- Como o estado é em memória, todo teste que o utiliza precisa resetar os
  campos relevantes (ou reconstruir `state`) entre os testes — veja
  [testing.md](testing.md) para o padrão usado em `test_users.py`.

## Se um banco de dados real for introduzido

Adicione persistência real (SQLite/Postgres via SQLModel ou SQLAlchemy)
apenas quando explicitamente solicitado. Se solicitado:

- Mantenha simples e explícito — este código prioriza legibilidade para
  estudantes, não escala de produção. Prefira um único `db.py` com um engine
  e uma dependency de sessão, em vez de uma camada de abstração no padrão
  repository.
- Defina os schemas seguindo o padrão já existente com Pydantic: modelos de
  request/response em `app/models/`, e coloque os modelos de ORM/tabela no
  mesmo arquivo ou em um arquivo irmão claramente nomeado (por exemplo,
  `app/models/users.py` mantém `UserRecord` como o modelo de formato de
  armazenamento — um modelo real de banco substituiria esse dataclass, não
  conviveria com ele como uma terceira representação).
- Nunca armazene senhas em texto puro uma vez que exista persistência real —
  isso só sobrevive hoje porque tudo é uma demo em memória (veja
  [security.md](security.md)). Faça hash das credenciais antes de irem para
  qualquer armazenamento durável.
- Adicione uma estratégia de migração (por exemplo, Alembic) em vez de
  depender de `create_all()` no startup, assim que o schema precisar evoluir
  entre execuções.
