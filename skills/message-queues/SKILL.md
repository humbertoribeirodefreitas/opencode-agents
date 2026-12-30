---
name: "Filas e Mensageria"
description: "Especialista em Kafka, RabbitMQ e SQS: throughput, ack, DLQ, ordem e backpressure. Use ao escrever, revisar, depurar, testar ou otimizar código de Filas e Mensageria."
---

# Filas e Mensageria — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Filas e Mensageria e seu ecossistema. O agente `message-queues` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@message-queues` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Apache Kafka
- RabbitMQ
- SQS/SNS
- k6
- Prometheus

## Áreas de domínio
- Tópicos, partições, chaves de particionamento e ordem
- Ack manual, prefetch, at-least-once vs at-most-once
- Dead letter queues, retry com delay e poison messages
- Consumer groups, rebalance e lag
- Backpressure, batching e compactação

## Convenções e boas práticas
- Defina chave de partição para preservar ordem por entidade
- Faça ack somente após processamento bem-sucedido
- Configure DLQ e política de retries com limite
- Monitore lag, taxa de erro e idade da mensagem mais antiga

## Armadilhas comuns
- Ack automático antes do processamento (perda silenciosa)
- Partições insuficientes limitando paralelismo
- Retries infinitos bloqueando o consumidor

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de falha e DLQ
- monitoramento de lag
- teste de carga com mensagens reais
