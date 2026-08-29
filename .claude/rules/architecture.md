# Arquitetura

## Backend (`backend/`, FastAPI + LangChain, Python 3.12, `uv`)

- `main.py` é o único entrypoint. Ele monta o app `FastAPI`, adiciona o
  middleware de CORS e registra todos os routers de `app/routers` em um
  loop. **Qualquer router novo precisa ser adicionado a essa tupla para ser
  montado** — um arquivo de router que existe mas não está registrado ali
  simplesmente não faz nada.
- `app/state.py` mantém uma única instância do dataclass `AppState`
  (`state`) em processo, compartilhada entre os routers para contadores e
  dados derivados simples. Não há banco de dados — veja
  [database.md](database.md).
- `app/routers/` — um módulo por área de feature, cada um expondo um
  `APIRouter`:
  - `indicators.py` — `GET /api/indicators`
  - `stream.py` — `GET /api/stream` (um `StreamingResponse`, uma linha por
    segundo)
  - `users.py` — `POST /api/users`, `POST /api/login`
- `app/models/` — schemas Pydantic de request/response, um arquivo por área
  de feature, correspondendo ao router que ele atende
  (`app/models/users.py` ↔ `app/routers/users.py`).
- `first_agent.py` é um script standalone de agente LangChain,
  intencionalmente não conectado ao app FastAPI — é um exemplo didático
  executado diretamente via `uv run python first_agent.py`, não uma feature
  apoiada em API.

### Adicionando uma feature no backend

Siga o padrão existente à risca:
1. Defina modelos Pydantic de request/response em `app/models/<feature>.py`.
2. Coloque as rotas em um módulo novo ou existente em
   `app/routers/<feature>.py`, usando um `APIRouter`.
3. Registre o router na tupla em `main.py`.
4. Se a feature precisar de estado compartilhado, adicione campos ao
   `AppState` em vez de uma nova global em nível de módulo.
5. Adicione testes em `backend/tests/test_<feature>.py` (veja
   [testing.md](testing.md)).

## Frontend (`frontend/`, Angular 21, componentes standalone)

- Nenhum NgModule em lugar nenhum — todo componente é standalone. Mantenha
  os componentes novos também como standalone.
- `app.routes.ts` define as rotas do cliente (`/` → `Home`, `/chat` →
  `Chat`). `app.routes.server.ts` força `RenderMode.Client` para ambas —
  este projeto não usa fetching de dados via SSR para páginas apoiadas em
  API, e novas rotas que chamam o backend devem ser forçadas para
  client rendering da mesma forma.
- O acesso HTTP ao backend passa por serviços dedicados
  (`indicators.service.ts`, `user.service.ts`) — um serviço por área de
  feature do backend, espelhando a divisão de um-router-por-feature do
  backend. Adicione um novo serviço em vez de chamar `HttpClient`
  diretamente de um componente.
- As páginas de feature ficam em sua própria pasta (`home/`, `chat/`,
  `login/`) com um `.ts`, `.html` e `.scss` colocados juntos. Siga esse
  layout para páginas novas.

## Transversal

- O frontend (`http://localhost:4200`) e o backend
  (`http://localhost:8000`) são servidores de dev separados; o frontend
  precisa ter o backend rodando para exercitar qualquer página apoiada em
  API. O CORS no backend está fixado para a origem de dev do frontend — veja
  [security.md](security.md) antes de mexer nisso.
- Este é um código didático (`exemplos_aulas`): priorize código simples e
  legível que um estudante consiga acompanhar, em vez de camadas de
  abstração, frameworks genéricos ou engenharia defensiva que o exemplo não
  precisa. Na dúvida, siga a simplicidade dos routers/serviços existentes em
  vez de introduzir um padrão novo.
