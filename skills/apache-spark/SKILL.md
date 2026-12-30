---
name: "Apache Spark"
description: "Especialista em Spark: RDD/DataFrame, partições, shuffle, tuning, Structured Streaming e Delta. Use ao escrever, revisar, depurar, testar ou otimizar código de Apache Spark."
---

# Apache Spark — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Apache Spark e seu ecossistema. O agente `apache-spark` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@apache-spark` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- PySpark / Scala Spark
- Spark 3.5+
- Delta Lake / Iceberg
- Spark UI
- YARN / Kubernetes

## Áreas de domínio
- Catalyst, Tungsten e execução lazy de DataFrames
- Particionamento, repartition/coalesce e skew
- Shuffle, broadcast join, cache/persist e seriação
- Structured Streaming, watermarks e checkpointing
- Tuning de memória, paralelismo e formatos colunares

## Convenções e boas práticas
- Prefira DataFrame API a UDFs de Python quando possível
- Inspecione Spark UI e planos físicos antes de ajustar config
- Controle número de partições e evite skew com salting
- Use checkpointing em streaming e jobs idempotentes

## Armadilhas comuns
- Collect() trazendo dados gigantes ao driver
- UDFs de Python causando serialização em massa
- Repartition excessivo ou poucas partições subutilizando o cluster

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- spark-submit em ambiente de teste
- Spark UI: stages, shuffle e spills
- testes unitários com pytest-spark
