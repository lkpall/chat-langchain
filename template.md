# Objetivo
Implementar autenticação com sessão/token no backend.

# Contexto da tarefa
Hoje o POST /api/login só confere usuário/senha em texto puro salvo em um dict em memório e retorna a respotas. É preciso:
1. hash de senha
2. um mecanismo real de sessão/token para autenticar requisições subsequentes

# Fontes obrigatórias
- /home/pinheiro/warroom/gertec/exemplos_aulas/chat-langchain/backend/app/routers/users.py
- /home/pinheiro/warroom/gertec/exemplos_aulas/chat-langchain/backend/app/models/users.py
Arquivos de contexto de database, security, testing e architecture

# Restrições
Escopo: o fluxo atual (app/routers/users.py) é uma demo mínima — senhas em texto puro, sem hash, sem sessão/token. Isso é intencional e fora de escopo "consertar" a menos que solicitado explicitamente.
Se reforço de autenticação for pedido, a correção deve ser a menor possível, não um framework completo:
Hash de senha com biblioteca estabelecida (ex.: passlib/bcrypt) antes de armazenar — nunca criar um novo caminho que grave texto puro.
Se pedirem sessão/token, usar mecanismo simples e conhecido (cookie de sessão assinado ou JWT via lib pequena) — nunca esquema feito à mão.
Nunca logar/exibir senhas, tokens ou chaves de API, nem em erros ou saídas de teste.
Validação de entrada via modelos Pydantic (padrão já usado em UserCreate/LoginRequest), não lendo Request bruto.
CORS: se precisar de nova origem, estender a lista explícita em main.py — nunca wildcard.
Sem rate limiting, CSRF ou sanitização além do Pydantic — aceitável para a demo; sinalizar explicitamente se a mudança expuser essas lacunas de forma que pareça produção real.

# Critérios de aceite
Senhas podem ser armazenada com hash

# Validações
uv run pytest cobrindo cadastro de senha com hash e login válido

# Formato da entrega
Plano

# Dúvidas e conflitos
Antes de implementar, informe lacunas ou fontes conflitantes.
Deve existir logout