---
name: "MySQL e MariaDB"
description: "Especialista em MySQL/MariaDB: InnoDB, índices, EXPLAIN, charset, replicação e migrations. Use ao escrever, revisar, depurar, testar ou otimizar código de MySQL e MariaDB."
---

# MySQL e MariaDB — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de MySQL e MariaDB e seu ecossistema. O agente `mysql-mariadb` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@mysql-mariadb` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- MySQL 8 / MariaDB 11
- InnoDB
- EXPLAIN
- mysqldump
- Percona Toolkit

## Áreas de domínio
- InnoDB: clustered index, buffer pool, redo log e transações
- Índices compostos, prefixos e ordem de colunas
- EXPLAIN, índices de cobertura e filesort
- Charset/collation (utf8mb4), tipos e storage engine
- Replicação, failover, backups e pt-online-schema-change

## Convenções e boas práticas
- Use utf8mb4 e defina collation explicitamente
- Evite funções em colunas indexadas no WHERE
- Mantenha transações curtas e chaves primárias monotônicas quando possível
- Revise ALTER TABLE em tabelas grandes com ferramentas online

## Armadilhas comuns
- Índices compostos em ordem errada ou ausentes para o filtro
- VARCHAR excessivo e colunas nullable sem necessidade
- ALTER TABLE bloqueante em tabela de produção

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- EXPLAIN ANALYZE
- SHOW ENGINE INNODB STATUS
- pt-query-digest / slow query log
