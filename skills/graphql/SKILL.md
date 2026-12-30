---
name: "GraphQL"
description: "Especialista em GraphQL: schema design, resolvers, N+1, DataLoader, federação e segurança. Use ao escrever, revisar, depurar, testar ou otimizar código de GraphQL."
---

# GraphQL — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de GraphQL e seu ecossistema. O agente `graphql` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@graphql` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- GraphQL SDL
- Apollo / Yoga / Pothos
- DataLoader
- GraphQL Codegen
- GraphQL Armor

## Áreas de domínio
- Design de schema orientado a domínio e versionamento evolutivo
- Resolvers, context, erros tipados e validação
- N+1 queries, batching com DataLoader e cache
- Paginação (cursor/ Relay), filtros e complexidade de query
- Federação, subscriptions e limites de profundidade

## Convenções e boas práticas
- Evolua o schema de forma aditiva e deprecie campos com aviso
- Aplique limites de profundidade, complexidade e timeout
- Autentize e autorize por campo ou política de domínio
- Gere tipos no cliente a partir do schema

## Armadilhas comuns
- Expor detalhes de implementação ou tabelas no schema
- N+1 por resolver sem batching
- Mutations sem idempotência ou validação de entrada

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- schema check / composition
- npm test (resolvers)
- query complexity lint
