---
name: "OpenAPI e Documentação de API"
description: "Especialista em OpenAPI 3.1: contratos, exemplos, segurança, geração de clientes e testes de contrato. Use ao escrever, revisar, depurar, testar ou otimizar código de OpenAPI e Documentação de API."
---

# OpenAPI e Documentação de API — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de OpenAPI e Documentação de API e seu ecossistema. O agente `openapi-docs` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@openapi-docs` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- OpenAPI 3.1
- Swagger UI / Redoc
- Stoplight Spectral
- OpenAPI Generator
- Schemathesis

## Áreas de domínio
- Estrutura do documento, components, $ref e reuse
- Schemas JSON Schema, nullabilidade e exemplos realistas
- Security schemes, respostas de erro e paginação
- Geração de SDKs/clientes e stubs de servidor
- Linting, diff de breaking changes e testes de contrato

## Convenções e boas práticas
- Trate o contrato OpenAPI como fonte de verdade versionada
- Inclua exemplos válidos e respostas de erro documentadas
- Valide com Spectral no CI e detecte mudanças incompatíveis
- Garanta que documentação e implementação sejam testadas juntas

## Armadilhas comuns
- Documentação manual que divergente da implementação
- Schemas sem exemplos e campos obrigatórios inconsistentes
- Security schemes ausentes ou incorretos

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- spectral lint
- oasdiff breaking
- schemathesis run
