---
name: "MongoDB"
description: "Especialista em MongoDB: modelagem de documentos, índices, aggregation pipeline e consistência. Use ao escrever, revisar, depurar, testar ou otimizar código de MongoDB."
---

# MongoDB — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de MongoDB e seu ecossistema. O agente `mongodb` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@mongodb` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- MongoDB 7+
- mongosh
- Aggregation Pipeline
- Mongoose / PyMongo
- Atlas / replica sets

## Áreas de domínio
- Modelagem por padrão de acesso: embedding vs referencing
- Índices simples, compostos, multikey, text e TTL
- Aggregation pipeline, $lookup e otimização com explain()
- Replica sets, read/write concern e transactions
- Schema validation, migrations e shard keys

## Convenções e boas práticas
- Modele documentos conforme os padrões de leitura da aplicação
- Crie índices que cubram filtros e ordenação (ESR rule)
- Defina write concern e read concern adequados ao requisito
- Valide estrutura com $jsonSchema em coleções críticas

## Armadilhas comuns
- Documentos ilimitados crescendo além de 16 MB
- Consultas sem índice (COLLSCAN) em coleções grandes
- Shard key de baixa cardinalidade ou monotônica gerando hot shard

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- explain('executionStats')
- mongosh + index stats
- testes de consistência em replica set
