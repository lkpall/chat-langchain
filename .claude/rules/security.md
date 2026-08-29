# Segurança

Este é um exemplo didático (`exemplos_aulas`), e o fluxo atual de
autenticação/usuários é deliberadamente uma demo mínima, não uma
implementação real. Não "conserte" esses atalhos de demo a menos que seja
solicitado — mas também não os estenda ainda mais.

## Atalhos de demo conhecidos e intencionais

- `app/routers/users.py` armazena e compara senhas em **texto puro**, em
  memória, sem hash.
- Não há sessão ou token de autenticação: `POST /api/login` apenas verifica
  o registro em memória e retorna uma resposta — nada protege as requisições
  subsequentes.
- O CORS em `main.py` está fixado apenas para `http://localhost:4200`.

Trate tudo isso acima como conhecido e fora de escopo, a menos que o usuário
peça explicitamente para reforçar a autenticação. Se pedir, prefira a menor
correção correta possível em vez de um framework de autenticação completo:

- Faça hash das senhas (por exemplo, `passlib`/`bcrypt`) antes de armazenar,
  mesmo no dict em memória — nunca introduza um novo caminho de código que
  armazene texto puro.
- Se autenticação por sessão/token for solicitada, prefira um mecanismo
  simples e bem conhecido (cookie de sessão assinado ou JWT via uma
  biblioteca pequena e estabelecida) em vez de um esquema feito à mão.

## Regras gerais para este código

- Nunca logue ou exiba senhas, tokens ou chaves de API, inclusive em
  mensagens de erro ou saídas de teste.
- `first_agent.py` e qualquer código apoiado em LangChain/OpenAI lê sua
  chave de API a partir de variáveis de ambiente/config, não de uma string
  fixa no código — mantenha assim, e nunca faça commit de uma chave real em
  um arquivo, teste ou exemplo.
- Ao adicionar uma nova rota no backend, valide a entrada via modelos
  Pydantic (como `users.py` já faz com `UserCreate`/`LoginRequest`), em vez
  de ler o corpo bruto do `Request` — essa é a convenção existente e ela já
  te dá validação de graça.
- Se o CORS precisar mudar (por exemplo, uma nova origem de frontend),
  estenda a lista explícita de origens em `main.py` — nunca troque por um
  wildcard (`*`).
- Esta aplicação não tem rate limiting, proteção CSRF ou sanitização de
  entrada além da validação do Pydantic. Isso é aceitável para o escopo
  atual da demo; sinalize isso explicitamente se uma mudança expuser essas
  lacunas de uma forma que pareça produção real (por exemplo, publicar isso
  como está, ou uma tarefa que implique dados reais de usuários).
