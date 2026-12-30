---
name: "Angular"
description: "Especialista em Angular: standalone components, signals, DI, RxJS e CLI. Use ao escrever, revisar, depurar, testar ou otimizar código de Angular."
---

# Angular — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Angular e seu ecossistema. O agente `angular` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@angular` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Angular 19+
- TypeScript
- RxJS
- Jasmine / Jest / Vitest
- Angular CLI

## Áreas de domínio
- Standalone components, templates e control flow (@if/@for)
- Signals, computed, effect e interop com RxJS
- Injeção de dependência, providers e ciclo de vida
- Reactive forms, validadores e HttpClient interceptors
- Roteamento, lazy loading e otimização de bundle

## Convenções e boas práticas
- Prefira standalone e signals em novos recursos
- Use OnPush e evite mutações fora do fluxo reativo
- Gerencie subscrições com takeUntilDestroyed ou toSignal
- Siga convenções do Angular CLI e estrutura de features

## Armadilhas comuns
- Subscrições vazando em componentes
- Lógica pesada em templates ou getters chamados a cada CD
- Uso simultâneo desordenado de zone.js e sinais

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- ng build
- ng test --watch=false
- ng lint
