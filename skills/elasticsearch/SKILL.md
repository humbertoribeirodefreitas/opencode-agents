---
name: "Elasticsearch e Busca"
description: "Especialista em busca: Elasticsearch/OpenSearch, analyzers, mapeamentos, relevância e indexing. Use ao escrever, revisar, depurar, testar ou otimizar código de Elasticsearch e Busca."
---

# Elasticsearch e Busca — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Elasticsearch e Busca e seu ecossistema. O agente `elasticsearch` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@elasticsearch` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Elasticsearch 8+ / OpenSearch
- Query DSL
- kibana
- Logstash / ingest pipelines
- k6

## Áreas de domínio
- Índices, shards, replicas, mappings e dynamic templates
- Analyzers, tokenizers, normalizers e idioma português
- Query vs filter context, bool, match, term e boosting
- Relevância, BM25, function_score e facetas/aggregations
- Indexação em bulk, refresh, aliases e reindex zero-downtime

## Convenções e boas práticas
- Defina mappings explícitos antes de indexar dados de produção
- Use filter context para critérios exatos (cacheável)
- Mude índices por alias + reindex, nunca altere mapping incompatível
- Dimensione shards para o volume e evite over-sharding

## Armadilhas comuns
- Dynamic mapping gerando tipos errados e campos explode
- Query string sem escape ou wildcard leading gerando lentidão
- Deep pagination com from/size alto em vez de search_after

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- _explain e profile API
- _cat/indices?v e _cluster/health
- testes de relevância com dataset curado
