---
name: "Engenharia de Dados"
description: "Especialista em pipelines de dados: ETL/ELT, modelagem dimensional, orquestração e qualidade. Use ao escrever, revisar, depurar, testar ou otimizar código de Engenharia de Dados."
---

# Engenharia de Dados — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Engenharia de Dados e seu ecossistema. O agente `data-engineering` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@data-engineering` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- dbt
- Airflow / Dagster
- Python / SQL
- Parquet / Arrow
- Great Expectations

## Áreas de domínio
- Ingestão batch vs streaming, CDC e idempotência
- Modelagem dimensional (star schema), camadas bronze/prata/ouro
- Orquestração com DAGs, backfill e dependências
- Qualidade de dados: testes, contratos de schema e observabilidade
- Particionamento, formato colunar e custo de armazenamento

## Convenções e boas práticas
- Projete pipelines idempotentes e reexecutáveis por partição
- Documente linhagem e contratos de dados entre produtor/consumidor
- Valide volumes, nulos e unicidade antes de publicar
- Prefira processamento incremental a full refresh quando viável

## Armadilhas comuns
- Jobs não idempotentes duplicando linhas em retry
- Backfill sem controle de custo ou ordem de dependências
- Schema evolution quebrando consumidores downstream

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- dbt test / great_expectations validate
- teste de backfill em ambiente isolado
- monitoramento de freshness e volume
