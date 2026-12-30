---
name: "Microsserviços"
description: "Especialista em microsserviços: fronteiras de domínio, comunicação, resiliência e dados distribuídos. Use ao escrever, revisar, depurar, testar ou otimizar código de Microsserviços."
---

# Microsserviços — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Microsserviços e seu ecossistema. O agente `microservices` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@microservices` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- DDD
- OpenTelemetry
- Circuit Breaker
- Saga / Outbox
- Kubernetes

## Áreas de domínio
- Bounded contexts, autonomia de deploy e propriedade de dados
- Comunicação síncrona vs assíncrona e contratos versionados
- Resiliência: timeouts, retries com jitter, circuit breaker, bulkhead
- Consistência eventual, transactional outbox e sagas
- Observabilidade distribuída (trace IDs, correlation, SLOs)

## Convenções e boas práticas
- Não compartilhe banco entre serviços; exponha API ou eventos
- Projete para falha: timeouts e degradação graciosa por padrão
- Propague correlação em logs, métricas e traces
- Extraia serviços apenas quando a complexidade organize justificar

## Armadilhas comuns
- Microsserviços granulares demais com acoplamento síncrono em cadeia
- Retries sem backoff causando tempestade de falhas
- Transações distribuídas de duas fases desnecessárias

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de contrato
- chaos engineering controlado
- SLO/erro budget e tracing ponta a ponta
