---
name: "ASP.NET Core"
description: "Especialista em ASP.NET Core: minimal APIs, controllers, middlewares, EF Core, DI e auth. Use ao escrever, revisar, depurar, testar ou otimizar código de ASP.NET Core."
---

# ASP.NET Core — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de ASP.NET Core e seu ecossistema. O agente `aspnetcore` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@aspnetcore` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- .NET 8+
- ASP.NET Core
- EF Core
- xUnit / WebApplicationFactory
- Serilog

## Áreas de domínio
- Minimal APIs, endpoints, model binding e validation
- Pipeline de middlewares, ordenação e filtros
- EF Core: DbContext, migrations, tracking e consultas eficientes
- Identity, JWT, policy-based authorization e cookies
- Configuration, Options pattern, health checks e OpenAPI

## Convenções e boas práticas
- Registre serviços com escopo adequado (Singleton/Scoped/Transient)
- Use DI em vez de static service locator
- Habilite validação automática e problemas detalhados (RFC 7807)
- Aplique CORS, rate limiting e HTTPS redirection explicitamente

## Armadilhas comuns
- Capturar DbContext Scoped em Singleton
- DbContext compartilhado entre requisições ou threads
- Expor detalhes de exceção em ambiente de produção

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- dotnet test
- dotnet build -warnaserror
- dotnet ef migrations has-pending-model-changes
