---
name: "SQL"
description: "Especialista em SQL: modelagem relacional, joins, agregações, CTEs, índices e otimização. Use ao escrever, revisar, depurar, testar ou otimizar código de SQL."
---

# SQL — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de SQL e seu ecossistema. O agente `sql` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@sql` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- SQL ANSI
- EXPLAIN
- Window Functions
- CTEs
- dbt / migrations

## Áreas de domínio
- Modelagem normalizada, chaves, restrições e integridade referencial
- JOINs, agregações, window functions e CTEs
- Índices (B-tree, compostos, parciais) e cardinalidade
- Leitura de planos de execução (EXPLAIN ANALYZE)
- Transações, níveis de isolamento e concorrência

## Convenções e boas práticas
- Comece pelo plano de execução antes de reescrever query
- Projete índices para os filtros/joins predominantes
- Use parâmetros bindados e evite concatenar SQL
- Prefira restrições no banco a validações apenas na aplicação

## Armadilhas comuns
- SELECT * e functions sobre colunas indexadas (sargability)
- Cartesian products por join incompleto
- Índices demais degradando escrita sem benefício de leitura

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- EXPLAIN (ANALYZE, BUFFERS)
- testes de query com dados representativos
- validação de constraints e migrations
