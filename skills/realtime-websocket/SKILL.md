---
name: "Tempo Real e WebSockets"
description: "Especialista em comunicação em tempo real: WebSockets, SSE, reconexão, escalabilidade e ordenação. Use ao escrever, revisar, depurar, testar ou otimizar código de Tempo Real e WebSockets."
---

# Tempo Real e WebSockets — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Tempo Real e WebSockets e seu ecossistema. O agente `realtime-websocket` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@realtime-websocket` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- WebSocket
- Server-Sent Events
- Socket.IO
- Redis Pub/Sub
- k6 / Artillery

## Áreas de domínio
- Handshake, heartbeat, ping/pong e detecção de conexões mortas
- Reconexão exponencial com backoff e idempotência de eventos
- Fan-out entre instâncias com broker (Redis/Kafka)
- Ordenação, entrega pelo menos uma vez e deduplicação
- Autenticação de conexão, rate limiting e backpressure

## Convenções e boas práticas
- Defina protocolo de mensagens versionado com schemas
- Trate reconexão e re-sincronização de estado no cliente
- Limite tamanho de mensagem e número de conexões por usuário
- Use SSE quando a comunicação for majoritariamente servidor→cliente

## Armadilhas comuns
- Estado de sessão preso em uma única instância
- Conexões órfãs por falta de heartbeat/timeout
- Enviar payloads completos quando deltas bastam

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- teste de carga com k6/Artillery
- teste de reconexão e failover
- monitoramento de conexões ativas
