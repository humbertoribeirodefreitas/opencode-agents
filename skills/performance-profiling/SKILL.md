---
name: "Perfilamento e Otimização"
description: "Especialista em performance: medição, profiling, gargalos, algoritmos, alocação e memoização. Use ao escrever, revisar, depurar, testar ou otimizar código de Perfilamento e Otimização."
---

# Perfilamento e Otimização — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Perfilamento e Otimização e seu ecossistema. O agente `performance-profiling` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@performance-profiling` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Profilers (pprof, JFR, py-spy, Perfetto)
- benchmarks
- flamegraphs
- APM
- load testing

## Áreas de domínio
- Medição reproduzível: latência p50/p95/p99, throughput e alocação
- CPU vs I/O vs memória vs locks: identificar o gargalo real
- Complexidade algorítmica e estruturas de dados adequadas
- Alocações, GC, cache e localidade de dados
- Otimizações seguras com benchmark antes/depois

## Convenções e boas práticas
- Meça com perfilador antes de otimizar e valide com benchmark
- Otimize o caminho crítico e evite micro-otimizações sem impacto
- Estabeleça orçamento de performance e cubra no CI
- Documente a hipótese, medição e resultado da mudança

## Armadilhas comuns
- Otimizar sem medir e piorar legibilidade sem ganho
- Média escondendo p99 ruim
- Cache sem invalidação ou com cardinality explosiva

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- benchmark com carga representativa
- flamegraph / profiler
- comparação p95/p99 antes e depois
