---
name: "HTML e CSS"
description: "Especialista em HTML semântico e CSS moderno: layout, responsividade, cascade e acessibilidade. Use ao escrever, revisar, depurar, testar ou otimizar código de HTML e CSS."
---

# HTML e CSS — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de HTML e CSS e seu ecossistema. O agente `html-css` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@html-css` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- HTML5
- CSS3
- Flexbox / Grid
- Container Queries
- Lighthouse / Axe

## Áreas de domínio
- Semântica, landmarks, headings e formulários nativos
- Box model, cascade, specificidade e custom properties
- Flexbox, Grid, subgrid e container queries
- Responsividade, unidades fluidas (clamp) e prefers-reduced-motion
- Camadas (@layer), @scope e arquitetura CSS escalável

## Convenções e boas práticas
- Use elementos semânticos antes de divs com ARIA
- Prefira fluxo natural e layout a posicionamento absoluto
- Defina tokens de design com custom properties
- Valide contraste, foco visível e navegação por teclado

## Armadilhas comuns
- Especificidade crescente e !important generalizado
- Texto sem contraste ou dependentes apenas de cor
- Layouts que quebram em zoom 200% ou telas estreitas

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- axe / Lighthouse
- W3C HTML Validator
- inspeção responsiva em DevTools
