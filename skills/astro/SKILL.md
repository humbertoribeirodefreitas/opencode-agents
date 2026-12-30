---
name: "Astro"
description: "Especialista em Astro: ilhas de interatividade, content collections, SSG/SSR e performance. Use ao escrever, revisar, depurar, testar ou otimizar código de Astro."
---

# Astro — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Astro e seu ecossistema. O agente `astro` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@astro` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Astro 5
- TypeScript
- Content Collections
- Playwright
- Vite

## Áreas de domínio
- Zero-JS por padrão e diretivas client:load/idle/visible
- Content Collections, Markdown/MDX e schemas Zod
- Páginas estáticas, SSR e hybrid output
- Integrações React/Vue/Svelte e hidratação parcial
- Performance, Core Web Vitals e image optimization

## Convenções e boas práticas
- Hidrate apenas ilhas que realmente precisam de JavaScript
- Valide frontmatter com schemas de Content Collections
- Prefira CSS e HTML semântico antes de bibliotecas de UI
- Meça bundle e LCP antes de adicionar integrações

## Armadilhas comuns
- Hidratar a página inteira com client:load
- Duplicar estado entre ilhas isoladas
- Dados estáticos buscados em runtime desnecessariamente

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- astro check
- astro build
- playwright test
