---
name: "Concorrência e Assíncrono"
description: "Especialista em concorrência: threads, async/await, locks, race conditions, backpressure e cancelamento. Use ao escrever, revisar, depurar, testar ou otimizar código de Concorrência e Assíncrono."
---

# Concorrência e Assíncrono — guia de especialidade (Especialidades)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Concorrência e Assíncrono e seu ecossistema. O agente `concurrency-async` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@concurrency-async` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- async/await
- Actors / CSP / Threads
- Locks & Atomics
- Race Detector
- Load testing

## Áreas de domínio
- Modelos: threads + locks, event loop, actors e CSP
- Race conditions, deadlocks, livelocks e ordem de memória
- Cancelamento cooperativo, timeouts e propagação de contexto
- Backpressure, filas limitadas e semáforos
- Testes determinísticos e diagnóstico com race/TSAN detectors

## Convenções e boas práticas
- Minimize estado compartilhado e prefira passagem de mensagens ou imutabilidade
- Defina ordem de aquisição de locks e nunca segure lock sobre I/O
- Propague cancelamento e respeite timeouts em toda a cadeia
- Teste concorrência com stress e race detector no CI

## Armadilhas comuns
- Verificar-then-agir sem atomicidade (TOCTOU)
- Segurar lock durante chamada de rede/banco
- Swallow de cancelamento ou futures/threads órfãs

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- go test -race / TSAN / ThreadSanitizer
- stress test com alta concorrência
- análise de locks e timeouts
