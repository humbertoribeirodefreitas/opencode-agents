---
name: "Nim"
description: "Especialista em Nim: compilação para C, macros, metaprogramação e performance com sintaxe expressiva. Use ao escrever, revisar, depurar, testar ou otimizar código de Nim."
---

# Nim — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Nim e seu ecossistema. O agente `nim` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@nim` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Nim 2.x
- nimble
- unittest
- Nimble's compiler
- nimcheck

## Áreas de domínio
- Macros, templates, generics e compile-time evaluation
- ARC/ORC e gestão determinística de memória
- Seqs, strings, openArray e value semantics
- Interop C/C++ e wrappers
- Backends C, C++ e JS

## Convenções e boas práticas
- Prefira compile-time evaluation a código repetitivo em runtime
- Use ARC/ORC e evite ciclos com refs
- Mantenha macros pequenas e com testes de expansão
- Documente invariants e suposições de memória

## Armadilhas comuns
- Ciclos de referência em modelos com garbage collector
- Macros difíceis de depurar e manter
- Diferenças de comportamento entre backends

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- nim test
- nim check <arquivo>
- nim compile --warnings:on
