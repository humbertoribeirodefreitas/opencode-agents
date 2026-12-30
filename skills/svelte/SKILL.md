---
name: "Svelte"
description: "Especialista em Svelte 5: runes, reatividade compilada, stores e componentes leves. Use ao escrever, revisar, depurar, testar ou otimizar código de Svelte."
---

# Svelte — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Svelte e seu ecossistema. O agente `svelte` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@svelte` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Svelte 5
- SvelteKit
- TypeScript
- Vitest
- Vite

## Áreas de domínio
- Runes ($state, $derived, $effect, $props, $bindable)
- Reatividade granular e compilação sem Virtual DOM
- Snippets, slots, ações e transições
- Stores legadas vs runes e interoperabilidade
- SvelteKit: load functions, formulários e SSR

## Convenções e boas práticas
- Prefira $derived a $effect para valores computados
- Use $effect apenas para sincronização externa com cleanup
- Mantenha componentes pequenos e declarativos
- Verifique acessibilidade com avisos do compilador

## Armadilhas comuns
- Mutações reativas em $effect causando loops
- Uso de store legada e runes de forma inconsistente
- Efeitos que deveriam ser $derived ou handlers de evento

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- svelte-check
- vitest run
- vite build
