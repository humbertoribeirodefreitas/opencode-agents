---
name: "Performance Web"
description: "Especialista em performance web: Core Web Vitals, bundle, renderização, cache e medição. Use ao escrever, revisar, depurar, testar ou otimizar código de Performance Web."
---

# Performance Web — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Performance Web e seu ecossistema. O agente `web-performance` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@web-performance` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Lighthouse
- WebPageTest
- Chrome DevTools
- Web Vitals
- bundle analyzer

## Áreas de domínio
- LCP, INP, CLS, TTFB e orçamento de performance
- Divisão de bundle, code splitting e tree-shaking
- Carregamento de imagens/fontes e critical CSS
- Caching HTTP, compressão e CDN
- Perfil de JavaScript, main thread e long tasks

## Convenções e boas práticas
- Meça antes e depois com dados de campo (RUM) e laboratório
- Defina orçamentos de tamanho e cubra no CI
- Evite layout shift reservando dimensões de mídia
- Adie trabalho não crítico com requestIdleCallback ou lazy loading

## Armadilhas comuns
- Otimizar sem medir e introduzir complexidade sem ganho
- Bibliotecas grandes importadas para uma única função
- Fontes e imagens sem dimensionamento ou formato moderno

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- lighthouse <url>
- bundle analyzer
- Chrome Performance panel / WebPageTest
