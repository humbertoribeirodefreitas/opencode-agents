---
name: "V"
description: "Especialista em V: simplicidade, segurança de memória sem GC, compilação rápida e cross-build. Use ao escrever, revisar, depurar, testar ou otimizar código de V."
---

# V — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de V e seu ecossistema. O agente `vlang` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@vlang` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- V 0.4+
- v test
- vfmt
- vpm
- C interop

## Áreas de domínio
- Ownership, referências e ausência de GC
- Structs, enums, interfaces e sum types (option/result)
- Error handling com ? e ! e or blocks
- Concorrência com goroutines e channels
- Cross-compilation e bindings C

## Convenções e boas práticas
- Propague erros explicitamente em vez de panic
- Mantenha funções curtas e evite metaprogramação desnecessária
- Prefira imutabilidade (const) e valores por cópia quando pequenos
- Valide com v test e vfmt -check

## Armadilhas comuns
- Falta de liberação de memória em ponteiros ou alocação manual
- Dependência de bibliotecas ainda instáveis do ecossistema
- Ignorar erros com or { return } sem contexto

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- v test .
- vfmt -check .
- v build -prod
