---
name: "F#"
description: "Especialista em F#: functional-first na .NET, discriminated unions, computation expressions e interop C#. Use ao escrever, revisar, depurar, testar ou otimizar código de F#."
---

# F# — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de F# e seu ecossistema. O agente `fsharp` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@fsharp` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- F# 8+
- .NET 8+
- dotnet CLI
- Expecto / xUnit
- FSharpLint

## Áreas de domínio
- Discriminated unions, records, option/result e pattern matching
- Computation expressions (async, seq, task, custom builders)
- Imutabilidade, pipelines e composition
- Interop com C#/.NET e tipos de referência vs valor
- Testes baseados em propriedades (FsCheck)

## Convenções e boas práticas
- Modele estados de domínio com DUs e torne transições explícitas
- Prefira funções puras e imutabilidade por padrão
- Use Result para erros esperados
- Exponha APIs C#-friendly quando em bibliotecas mistas

## Armadilhas comuns
- Nullabilidade em interop com C# sem verificação
- Abuso de mutable em módulos
- Perda de inferência em fronteiras públicas sem anotações

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- dotnet build
- dotnet test
- dotnet format
