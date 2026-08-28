# Frontend

Frontend da aplicação construído com [Angular](https://angular.dev/) 21.

## Estrutura

```
src/app/
├── app.ts                    # componente raiz com navegação
├── app.html
├── app.scss
├── app.routes.ts             # rotas: / e /chat
├── app.routes.server.ts      # renderização client-side
├── app.config.ts             # configuração da aplicação
├── indicators.service.ts     # serviço de consumo dos indicadores
├── home/                     # página inicial (dashboard)
│   ├── home.ts
│   ├── home.html
│   └── home.scss
└── chat/                     # página de chat
    ├── chat.ts
    ├── chat.html
    └── chat.scss
```

## Dependências principais

- `@angular/core` 21
- `@angular/common/http`
- `@angular/router`
- `@angular/forms`
- `@angular/ssr`

## Como executar

Instale as dependências (se ainda não estiverem instaladas):

```bash
npm install
```

Inicie o servidor de desenvolvimento:

```bash
npm start
```

Acesse `http://localhost:4200`.

## Rotas

| Rota   | Componente | Descrição                                  |
|--------|------------|--------------------------------------------|
| `/`    | `Home`     | Dashboard com indicadores consumidos da API |
| `/chat`| `Chat`     | Interface de chat com streaming de respostas |

## Build

```bash
npm run build
```

Os artefatos serão gerados em `dist/frontend`.

## Testes

```bash
npm test
```

## Integração com o backend

O frontend espera que o backend esteja rodando em `http://localhost:8000`. Certifique-se de iniciar o backend antes de acessar as páginas que consomem a API.

## Renderização

As rotas estão configuradas com `RenderMode.Client` para evitar problemas de SSR/prerender com requisições HTTP ao vivo e com streaming de mensagens.
