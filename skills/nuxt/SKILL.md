---
name: "Nuxt"
description: "Especialista em Nuxt 3/4: SSR/SSG, auto-imports, composables, Nitro e deploy. Use ao escrever, revisar, depurar, testar ou otimizar código de Nuxt."
---

# Nuxt — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Nuxt e seu ecossistema. O agente `nuxt` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@nuxt` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Nuxt 3/4
- Vue 3
- TypeScript
- Nitro
- Vitest / Playwright

## Áreas de domínio
- pages, layouts, middleware e route rules
- useFetch/useAsyncData, hydration e serialização
- Server routes e Nitro (API, storage, caching)
- Módulos, runtimeConfig e variáveis de ambiente
- Renderização híbrida, ISR e SEO

## Convenções e boas práticas
- Use composables de dados do Nuxt para evitar duplicidade de fetch
- Configure cache por rota com routeRules
- Separe runtimeConfig público e privado
- Valide tipos com nuxt typecheck

## Armadilhas comuns
- Misturar estado de servidor e cliente causando mismatches de hidratação
- Auto-imports que escondem origem de dependências
- Usar window/document em código executado no servidor

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- nuxt typecheck
- nuxt build
- nuxt test
