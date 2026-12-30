---
name: "Redis"
description: "Especialista em Redis: estruturas de dados, cache, TTL, locks, pub/sub e persistência. Use ao escrever, revisar, depurar, testar ou otimizar código de Redis."
---

# Redis — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Redis e seu ecossistema. O agente `redis` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@redis` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Redis 7+
- redis-cli
- Valkey
- ioredis / redis-py
- Redlock / Lua

## Áreas de domínio
- Tipos: strings, hashes, lists, sets, sorted sets, streams
- Estratégias de cache (cache-aside, write-through), TTL e invalidação
- Atomicidade com Lua scripts, WATCH/MULTI e distributed locks
- Evict policies, memory management e big keys
- Replicação, Sentinel/Cluster e persistência RDB/AOF

## Convenções e boas práticas
- Defina TTL para todas as chaves de cache e use namespacing
- Prefira operações atômicas a read-modify-write no cliente
- Trate cache como descartável: a aplicação deve funcionar sem ele
- Monitore memória, hit rate, evicted_keys e latência

## Armadilhas comuns
- Cache stampede e thundering herd sem jitter/locking
- Chaves sem expiração crescendo sem limite
- Bloquear o servidor com KEYS, SMEMBERS gigantes ou Lua longo

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- redis-cli --latency / --bigkeys
- INFO stats / memory
- testes de fallback sem cache
