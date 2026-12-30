---
name: "C#"
description: "Especialista em C# e .NET: LINQ, async/await, pattern matching, nullable e SOLID. Use ao escrever, revisar, depurar, testar ou otimizar código de C#."
---

# C# — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de C# e seu ecossistema. O agente `csharp` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@csharp` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- C# 12+
- .NET 8+
- xUnit / NUnit
- dotnet CLI
- Roslyn analyzers

## Áreas de domínio
- Nullable reference types e análise estática
- LINQ, expressões e deferimento de execução
- async/await, ConfigureAwait e cancellation tokens
- Records, pattern matching e ranges/indices
- DI nativo, options pattern e middlewares

## Convenções e boas práticas
- Habilite <Nullable>enable</Nullable> e trate avisos como erro
- Propague CancellationToken em caminhos assíncronos
- Prefira interfaces pequenas e injeção de dependência
- Use IReadOnlyCollection/IEnumerable em APIs públicas

## Armadilhas comuns
- async void fora de event handlers
- Enumeração múltipla de IEnumerable preguiçoso
- Captura de variáveis de loop em lambdas e closures

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- dotnet build -warnaserror
- dotnet test
- dotnet format --verify-no-changes
