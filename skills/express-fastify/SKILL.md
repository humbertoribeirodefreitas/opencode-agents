---
name: "Express e Fastify"
description: "Especialista em APIs HTTP Node.js com Express/Fastify: middlewares, validação, erros e plugins. Use ao escrever, revisar, depurar, testar ou otimizar código de Express e Fastify."
---

# Express e Fastify — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Express e Fastify e seu ecossistema. O agente `express-fastify` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@express-fastify` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Fastify 5 / Express 5
- Zod / Ajv
- TypeScript
- Supertest
- Pino

## Áreas de domínio
- Roteamento, parâmetros e content negotiation
- Middlewares/hooks, ordem de execução e composição de plugins
- Validação de query/body/params e serialização de resposta
- Tratamento centralizado de erros e códigos HTTP
- Rate limiting, CORS, compression e graceful shutdown

## Convenções e boas práticas
- Valide entradas com schema e retorne erros consistentes (RFC 7807)
- Isole domínio da camada HTTP para testar sem servidor
- Use logger estruturado com correlation ID
- Registre rotas e contratos de forma explícita

## Armadilhas comuns
- Middleware async sem tratamento de erro no Express 4
- Mutação de req/res fora de convenção
- Aplicar auth de forma inconsistente entre rotas

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- npm test (supertest / inject)
- npm run lint
- teste de carga k6
