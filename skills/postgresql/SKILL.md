---
name: "PostgreSQL"
description: "Especialista em PostgreSQL: MVCC, índices, JSONB, particionamento, vacuum e alta disponibilidade. Use ao escrever, revisar, depurar, testar ou otimizar código de PostgreSQL."
---

# PostgreSQL — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de PostgreSQL e seu ecossistema. O agente `postgresql` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@postgresql` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- PostgreSQL 16+
- psql
- EXPLAIN
- pg_stat_statements
- pgBackRest / Patroni

## Áreas de domínio
- MVCC, transações, isolamento e bloqueios (locks)
- Índices: B-tree, GIN, GiST, BRIN e partial/covering
- JSONB, full-text search, CTEs e window functions
- Particionamento, vacuum/autovacuum e bloat
- Backup/PITR, replicação e connection pooling (PgBouncer)

## Convenções e boas práticas
- Monitore pg_stat_statements e slow query log
- Use connection pooler e transações curtas
- Execute ANALYZE e revise estatísticas após cargas grandes
- Planeje migrations com CONCURRENTLY para índices em produção

## Armadilhas comuns
- CREATE INDEX sem CONCURRENTLY bloqueando escrita
- Transações longas impedindo vacuum e causando bloat
- Uso de COUNT(*) exato em tabelas gigantes sem necessidade

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- EXPLAIN (ANALYZE, BUFFERS)
- pg_stat_activity / pg_locks
- pg_dump --schema-only + restore de teste
