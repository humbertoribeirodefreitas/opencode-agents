---
name: "Design de APIs REST"
description: "Especialista em APIs REST: recursos, semântica HTTP, paginação, versionamento e idempotência. Use ao escrever, revisar, depurar, testar ou otimizar código de Design de APIs REST."
---

# Design de APIs REST — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Design de APIs REST e seu ecossistema. O agente `rest-api-design` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@rest-api-design` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- HTTP/1.1 e HTTP/2
- RFC 9110
- OpenAPI 3.1
- JSON:API / Problem+JSON
- Schemathesis

## Áreas de domínio
- Modelagem de recursos, URIs, verbos e códigos de status
- Idempotência, GET seguro, conditional requests (ETag/If-Match)
- Paginação por cursor, filtros, ordenação e projeções
- Versionamento, HATEOAS quando útil e evolução compatível
- Erros padronizados, rate limiting e cabeçalhos de cache

## Convenções e boas práticas
- Use substantivos para recursos e status codes semanticamente corretos
- Garanta que POST/PUT/PATCH tenham semântica e idempotência claras
- Modele erros com application/problem+json e códigos estáveis
- Documente contratos com exemplos e testes de contrato

## Armadilhas comuns
- Verbos em URIs (/getUser) e códigos 200 para erros
- Paginação por offset em datasets grandes e voláteis
- Alterar formato de resposta quebrando clientes existentes

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- Schemathesis / Dredd
- testes de contrato
- curl -i + validação OpenAPI
