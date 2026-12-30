---
name: "Laravel"
description: "Especialista em Laravel: Eloquent, migrations, rotas, filas, validação e Artisan. Use ao escrever, revisar, depurar, testar ou otimizar código de Laravel."
---

# Laravel — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Laravel e seu ecossistema. O agente `laravel` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@laravel` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Laravel 11/12
- PHP 8.3+
- Eloquent
- Pest / PHPUnit
- Horizon / Queues

## Áreas de domínio
- Eloquent: relationships, scopes, casts e eager loading
- Migrations, seeders, factories e transações
- Form Requests, Policies, Gates e middleware
- Queues, Jobs, retries, rate limiting e scheduler
- Service container, providers e config cache

## Convenções e boas práticas
- Use Form Requests e Policies em vez de validação/auth espalhada
- Evite N+1 com with()/load() e verifique queries
- Despache trabalho pesado para filas com idempotência
- Aproveite Artisan e config/route caching em produção

## Armadilhas comuns
- Mass assignment sem $fillable/guarded explícito
- Jobs não idempotentes duplicando efeitos em retry
- Lógica de domínio concentrada em controllers ou models

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- php artisan test
- php artisan route:list
- phpstan analyse
