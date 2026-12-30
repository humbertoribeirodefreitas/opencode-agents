# Pack de 100 Agentes + Skills para OpenCode

Pacote com **100 especialidades de código**, cada uma entregue como:

- `agents/<id>.md` — agente configurado com `mode: all` (pode ser usado como agente principal ou subagente), `description`, `color` e prompt completo da especialidade.
- `skills/<id>/SKILL.md` — skill com `name`, `description` e guia detalhado (ecossistema, práticas, armadilhas, checklist e comandos de verificação).

## Onde está instalado

| Destino | Caminho | Escopo |
| --- | --- | --- |
| Global | `~/.config/opencode` | Todos os projetos |
| Projeto | `~/.opencode` | Diretório home como projeto |
| Pack portátil | `~/dev/opencode-agents` | Distribuição / cópia para outros projetos |

## Como usar

- Como subagente: `Use o agente <id> para ...` (ex.: `Use o agente rust para revisar este módulo`).
- Como agente principal: selecione `<id>` no seletor de agentes (`mode: all`).
- Como skill direta: mencione `@<id>` ou chame a ferramenta `skill` com o ID.

## Instalar o pack em outro projeto

Copie `agents/` e `skills/` para `.opencode/` do projeto, ou aponte o `skills` para o pack em `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/dev/opencode-agents/skills"]
}
```

Para usar os agentes de uma pasta externa sem copiar, defina-os em `agents` do `opencode.jsonc` ou copie `agents/*.md` para `.opencode/agents/`.

## Ajuste de ruído no catálogo

As 100 skills são anunciadas automaticamente pelo `description`. Se preferir carregá-las apenas sob demanda pelos agentes, adicione `metadata.opencode/autoinvoke: false` ao frontmatter das skills (o agente continua carregando a sua por ID).

## Regenerar

```sh
python scripts/generate.py
```

Os arquivos são gerados a partir de `data/specialties-*.json`.

## Catálogo completo

| # | Agente / Skill | Especialidade | Categoria |
| --- | --- | --- | --- |
| 1 | `python` | Python | Linguagens |
| 2 | `typescript` | TypeScript | Linguagens |
| 3 | `javascript` | JavaScript | Linguagens |
| 4 | `java` | Java | Linguagens |
| 5 | `csharp` | C# | Linguagens |
| 6 | `cpp` | C++ | Linguagens |
| 7 | `c` | C | Linguagens |
| 8 | `rust` | Rust | Linguagens |
| 9 | `go` | Go | Linguagens |
| 10 | `kotlin` | Kotlin | Linguagens |
| 11 | `swift` | Swift | Linguagens |
| 12 | `ruby` | Ruby | Linguagens |
| 13 | `php` | PHP | Linguagens |
| 14 | `scala` | Scala | Linguagens |
| 15 | `elixir` | Elixir | Linguagens |
| 16 | `erlang` | Erlang | Linguagens |
| 17 | `haskell` | Haskell | Linguagens |
| 18 | `clojure` | Clojure | Linguagens |
| 19 | `fsharp` | F# | Linguagens |
| 20 | `zig` | Zig | Linguagens |
| 21 | `nim` | Nim | Linguagens |
| 22 | `dart` | Dart | Linguagens |
| 23 | `julia` | Julia | Linguagens |
| 24 | `r` | R | Linguagens |
| 25 | `lua` | Lua | Linguagens |
| 26 | `perl` | Perl | Linguagens |
| 27 | `ocaml` | OCaml | Linguagens |
| 28 | `groovy` | Groovy | Linguagens |
| 29 | `crystal` | Crystal | Linguagens |
| 30 | `vlang` | V | Linguagens |
| 31 | `react` | React | Frontend |
| 32 | `nextjs` | Next.js | Frontend |
| 33 | `vue` | Vue | Frontend |
| 34 | `nuxt` | Nuxt | Frontend |
| 35 | `svelte` | Svelte | Frontend |
| 36 | `angular` | Angular | Frontend |
| 37 | `astro` | Astro | Frontend |
| 38 | `html-css` | HTML e CSS | Frontend |
| 39 | `tailwindcss` | Tailwind CSS | Frontend |
| 40 | `web-accessibility` | Acessibilidade Web | Frontend |
| 41 | `web-performance` | Performance Web | Frontend |
| 42 | `frontend-build` | Build Frontend (Vite/Webpack) | Frontend |
| 43 | `graphql` | GraphQL | Backend |
| 44 | `realtime-websocket` | Tempo Real e WebSockets | Backend |
| 45 | `web-security` | Segurança Web | Backend |
| 46 | `nodejs` | Node.js | Backend |
| 47 | `express-fastify` | Express e Fastify | Backend |
| 48 | `django` | Django | Backend |
| 49 | `flask-fastapi` | Flask e FastAPI | Backend |
| 50 | `spring-boot` | Spring Boot | Backend |
| 51 | `aspnetcore` | ASP.NET Core | Backend |
| 52 | `rails` | Ruby on Rails | Backend |
| 53 | `laravel` | Laravel | Backend |
| 54 | `grpc` | gRPC e Protobuf | Backend |
| 55 | `rest-api-design` | Design de APIs REST | Backend |
| 56 | `microservices` | Microsserviços | Backend |
| 57 | `event-driven` | Arquitetura Orientada a Eventos | Backend |
| 58 | `message-queues` | Filas e Mensageria | Backend |
| 59 | `auth-oauth2` | Autenticação e OAuth2 | Backend |
| 60 | `openapi-docs` | OpenAPI e Documentação de API | Backend |
| 61 | `sql` | SQL | Dados |
| 62 | `postgresql` | PostgreSQL | Dados |
| 63 | `mysql-mariadb` | MySQL e MariaDB | Dados |
| 64 | `sqlite` | SQLite | Dados |
| 65 | `mongodb` | MongoDB | Dados |
| 66 | `redis` | Redis | Dados |
| 67 | `elasticsearch` | Elasticsearch e Busca | Dados |
| 68 | `data-engineering` | Engenharia de Dados | Dados |
| 69 | `apache-spark` | Apache Spark | Dados |
| 70 | `machine-learning` | Machine Learning | Dados |
| 71 | `llm-engineering` | Engenharia de LLM e Agentes | Dados |
| 72 | `data-visualization` | Visualização de Dados | Dados |
| 73 | `docker` | Docker | Infra |
| 74 | `kubernetes` | Kubernetes | Infra |
| 75 | `terraform` | Terraform e IaC | Infra |
| 76 | `ansible` | Ansible | Infra |
| 77 | `ci-cd` | CI/CD | Infra |
| 78 | `linux-bash` | Linux e Bash | Infra |
| 79 | `powershell` | PowerShell | Infra |
| 80 | `nginx` | Nginx | Infra |
| 81 | `observability` | Observabilidade | Infra |
| 82 | `aws` | AWS | Cloud |
| 83 | `azure` | Azure | Cloud |
| 84 | `gcp` | Google Cloud (GCP) | Cloud |
| 85 | `unit-testing` | Testes Unitários | Qualidade |
| 86 | `e2e-testing` | Testes End-to-End | Qualidade |
| 87 | `code-review` | Revisão de Código | Qualidade |
| 88 | `architecture-ddd` | Arquitetura e DDD | Qualidade |
| 89 | `clean-code-refactoring` | Código Limpo e Refatoração | Qualidade |
| 90 | `performance-profiling` | Perfilamento e Otimização | Qualidade |
| 91 | `appsec` | Segurança de Aplicações (AppSec) | Qualidade |
| 92 | `cryptography` | Criptografia Aplicada | Qualidade |
| 93 | `git-workflow` | Git e Fluxo de Trabalho | Qualidade |
| 94 | `technical-writing` | Documentação Técnica | Qualidade |
| 95 | `embedded-systems` | Sistemas Embarcados | Especialidades |
| 96 | `react-native` | React Native | Especialidades |
| 97 | `flutter` | Flutter | Especialidades |
| 98 | `game-development` | Desenvolvimento de Jogos | Especialidades |
| 99 | `solidity-blockchain` | Solidity e Contratos Inteligentes | Especialidades |
| 100 | `concurrency-async` | Concorrência e Assíncrono | Especialidades |
