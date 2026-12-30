---
name: "TypeScript"
description: "Especialista em TypeScript: sistema de tipos, generics, narrowing e configuração estrita. Use ao escrever, revisar, depurar, testar ou otimizar código de TypeScript."
---

# TypeScript — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de TypeScript e seu ecossistema. O agente `typescript` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@typescript` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- TypeScript 5.x
- tsc --noEmit
- ESLint / Biome
- Vitest / Jest
- Zod

## Áreas de domínio
- Generics, conditional types, mapped types e utility types
- Type narrowing, discriminated unions e exhaustiveness
- strict, noUncheckedIndexedAccess e moduleResolution
- Validação de fronteiras com schemas em runtime
- Interoperabilidade com módulos CommonJS/ESM

## Convenções e boas práticas
- Modele estados inválidos como impossíveis no tipo
- Evite any; prefira unknown + validação explícita
- Prefira type-only imports quando não há valor em runtime
- Documente contratos públicos com tipos exportados

## Armadilhas comuns
- Asserções de tipo que escondem erros reais
- Dependência de inferência fraca em objetos literais
- Conflitos entre tipos de bibliotecas (@types) e versões

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- tsc --noEmit
- eslint . ou biome check .
- vitest run
