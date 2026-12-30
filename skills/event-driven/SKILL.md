---
name: "Arquitetura Orientada a Eventos"
description: "Especialista em event-driven: domain events, entrega garantida, outbox, idempotência e schema evolution. Use ao escrever, revisar, depurar, testar ou otimizar código de Arquitetura Orientada a Eventos."
---

# Arquitetura Orientada a Eventos — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Arquitetura Orientada a Eventos e seu ecossistema. O agente `event-driven` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@event-driven` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Domain Events
- Transactional Outbox
- CloudEvents
- Schema Registry
- Kafka / NATS

## Áreas de domínio
- Eventos de domínio vs comandos e contratos de payload
- Transactional outbox e CDC para entrega confiável
- Consumo idempotente, deduplicação e ordered partitions
- Versionamento de eventos e compatibilidade para frente e para trás
- Tracing assíncrono, DLQ e replay seguro

## Convenções e boas práticas
- Publique eventos após commit via outbox, nunca em transação solta
- Projete consumidores para receber o mesmo evento mais de uma vez
- Inclua event_id, occurred_at, type e version no envelope
- Planeje reprocessamento e dead letter queues desde o início

## Armadilhas comuns
- Publicar antes do commit e perder evento em rollback
- Consumidores com efeitos colaterais não idempotentes
- Acoplar consumidores ao schema interno do produtor

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de idempotência
- teste de outbox e replay
- monitoramento de lag e DLQ
