---
name: "Ruby on Rails"
description: "Especialista em Rails: MVC, Active Record, migrations, jobs, Hotwire e convenções. Use ao escrever, revisar, depurar, testar ou otimizar código de Ruby on Rails."
---

# Ruby on Rails — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Ruby on Rails e seu ecossistema. O agente `rails` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@rails` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Rails 7/8
- Active Record
- Sidekiq / Active Job
- RSpec / Minitest
- Turbo / Stimulus

## Áreas de domínio
- Active Record: associations, scopes, validations e callbacks
- Migrations seguras e índices para consultas reais
- Controllers, strong parameters, rotas e autenticação
- Active Job, Sidekiq, idempotência e retries
- Hotwire (Turbo/Stimulus), cache fragmentado e performance

## Convenções e boas práticas
- Siga convenções 'convention over configuration' e mantenha controllers finos
- Isole lógica de negócio em services/form objects
- Use strong parameters e authorize cada ação
- Meça N+1 com bullet e índices com EXPLAIN

## Armadilhas comuns
- Callbacks encadeados com efeitos colaterais difíceis de rastrear
- Migrations destrutivas sem Strategy: :deletion ou batching
- Consultas N+1 em views/serializers

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- bundle exec rspec ou bin/rails test
- bin/rails db:migrate:status
- bundle exec rubocop
