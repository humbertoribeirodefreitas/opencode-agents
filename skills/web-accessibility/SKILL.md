---
name: "Acessibilidade Web"
description: "Especialista em acessibilidade web: WCAG 2.2, ARIA, teclado, leitores de tela e testes. Use ao escrever, revisar, depurar, testar ou otimizar código de Acessibilidade Web."
---

# Acessibilidade Web — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Acessibilidade Web e seu ecossistema. O agente `web-accessibility` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@web-accessibility` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- WCAG 2.2 AA
- axe-core
- Playwright
- NVDA / VoiceOver
- Lighthouse

## Áreas de domínio
- Estrutura semântica, landmarks e hierarquia de headings
- Navegação por teclado, ordem de foco e focus trap
- ARIA: roles, states, live regions e nome acessível
- Contraste, texto alternativo, formulários e mensagens de erro
- Testes automatizados e revisão manual com leitor de tela

## Convenções e boas práticas
- Prefira HTML nativo a ARIA ('no ARIA is better than bad ARIA')
- Garanta que todo controle seja operável por teclado
- Rotule campos e associe descrições de erro com aria-describedby
- Respeite prefers-reduced-motion e zoom de 200%

## Armadilhas comuns
- Divs clicáveis sem role, tabIndex e teclado
- Foco perdido após navegação ou fechamento de modal
- Conteúdo dinâmico sem anúncio para leitores de tela

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- axe-core / @axe-core/playwright
- Lighthouse Accessibility
- teste manual por teclado e leitor de tela
