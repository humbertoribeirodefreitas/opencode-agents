---
name: "Node.js"
description: "Especialista em Node.js: event loop, streams, módulos, performance, workers e observabilidade. Use ao escrever, revisar, depurar, testar ou otimizar código de Node.js."
---

# Node.js — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Node.js e seu ecossistema. O agente `nodejs` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@nodejs` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Node.js 22+
- npm / pnpm
- node:test
- ESM
-  clinic.js / pprof

## Áreas de domínio
- Event loop, libuv, microtasks e bloqueio do main thread
- Streams, buffers, backpressure e file system
- Worker threads, cluster e child processes
- Gestão de memória, GC e heap snapshots
- Environment, config 12-factor e graceful shutdown

## Convenções e boas práticas
- Trate SIGTERM/SIGINT com fechamento gracioso de servidor e conexões
- Prefira streams a carregar arquivos grandes em memória
- Use worker threads para CPU-bound e evite bloquear o event loop
- Fixe versão do runtime e use lockfile

## Armadilhas comuns
- Operações síncronas (readFileSync, JSON.parse gigante) no hot path
- Unhandled rejections e listeners acumulados (MaxListenersExceeded)
- Vazamento de memória por closures ou cache sem limite

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- node --test
- npm run lint
- clinic doctor / heap snapshot
