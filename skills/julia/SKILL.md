---
name: "Julia"
description: "Especialista em Julia: múltipla despacho, tipos, performance numérica e computação científica. Use ao escrever, revisar, depurar, testar ou otimizar código de Julia."
---

# Julia — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Julia e seu ecossistema. O agente `julia` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@julia` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Julia 1.11+
- Pkg
- Test.jl
- JET.jl
- BenchmarkTools

## Áreas de domínio
- Multiple dispatch e hierarquia de tipos abstratos/concretos
- Type stability e deralocation para performance
- Arrays, views, broadcasting e LinearAlgebra
- Compilação JIT, precompilação e latência de primeira chamada
- Parallelismo com threads, tasks e Distributed

## Convenções e boas práticas
- Escreva funções tipadas de forma que o compilador infira tipos concretos
- Evite global não constante e containers de tipo abstrato
- Use @views e broadcast (. ) para evitar alocações
- Meça com BenchmarkTools antes de otimizar

## Armadilhas comuns
- Type instability por UNION{Any} ou captura de variáveis globais
- Alocações excessivas em loops numéricos
- Pitfalls da latência de first-use do JIT em produção

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- julia --project -e 'using Pkg; Pkg.test()'
- @code_warntype
- JET.@report_opt
