---
name: "React"
description: "Especialista em React: componentes, hooks, estado, renderização e arquitetura de UI. Use ao escrever, revisar, depurar, testar ou otimizar código de React."
---

# React — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de React e seu ecossistema. O agente `react` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@react` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- React 19
- TypeScript
- Vite
- Vitest / Testing Library
- React Query / Zustand

## Áreas de domínio
- Composição de componentes, props e separação de responsabilidades
- Hooks (useState, useEffect, useMemo, useRef, useTransition)
- Fluxo de dados, estado servidor vs cliente e cache
- Renderização, reconciliação, keys e otimizações
- Acessibilidade e padrões de formulários controlados

## Convenções e boas práticas
- Modele estado mínimo e derive valores quando possível
- Coloque efeitos apenas para sincronizar com sistemas externos
- Limpe subscrições e timers no cleanup do efeito
- Prefira composição a prop drilling profundo

## Armadilhas comuns
- useEffect para transformar dados que poderiam ser derivados
- Closures obsoletas em hooks e dependências incompletas
- Índice como key em listas reordenáveis

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- npm test
- tsc --noEmit
- npm run build
