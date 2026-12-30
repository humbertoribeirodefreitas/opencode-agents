---
name: "Vue"
description: "Especialista em Vue 3: Composition API, reatividade, Single File Components e Pinia. Use ao escrever, revisar, depurar, testar ou otimizar código de Vue."
---

# Vue — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Vue e seu ecossistema. O agente `vue` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@vue` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Vue 3.5+
- TypeScript
- Vite
- Vitest
- Pinia / Vue Router

## Áreas de domínio
- Composition API, setup, provide/inject e composables
- Sistema reativo: ref, reactive, computed, watchEffect
- Directives, slots, teleport e transições
- Pinia para estado e Vue Router para navegação
- Renderização, performance e hidratação SSR

## Convenções e boas práticas
- Prefira <script setup lang='ts'> e composables reutilizáveis
- Desestruture com toRefs/toValue quando precisar manter reatividade
- Limpe watchers e listeners criados manualmente
- Separe lógica de domínio de componentes de apresentação

## Armadilhas comuns
- Perda de reatividade ao desestruturar reactive
- Watchers profundos desnecessários em listas grandes
- Mutação de props ou do estado global fora de actions

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- vue-tsc --noEmit
- vitest run
- vite build
