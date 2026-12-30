---
name: "SQLite"
description: "Especialista em SQLite: arquivo único, WAL, concorrência, PRAGMAs, FTS e embedded. Use ao escrever, revisar, depurar, testar ou otimizar código de SQLite."
---

# SQLite — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de SQLite e seu ecossistema. O agente `sqlite` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@sqlite` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- SQLite 3.45+
- sqlite3 CLI
- WAL mode
- FTS5
- better-sqlite3 / libsql

## Áreas de domínio
- WAL vs rollback journal, leitores/escritores e busy_timeout
- PRAGMAs: foreign_keys, synchronous, journal_mode, cache_size
- Índices, ANALYZE e planos com EXPLAIN QUERY PLAN
- FTS5, JSON functions e workflows offline-first
- Migrations, backups online (.backup) e limites práticos

## Convenções e boas práticas
- Ative PRAGMA foreign_keys=ON em toda conexão
- Use WAL e busy_timeout em aplicações com concorrência
- Habilite analyzers/timeouts em ferramentas de migração
- Faça backup com sqlite3 .backup em vez de copiar arquivo em uso

## Armadilhas comuns
- Espera de escrita (SQLITE_BUSY) por transações longas
- foreign_keys desativado por padrão por conexão
- Sincronização de arquivo entre dispositivos sem controle de conflito

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- EXPLAIN QUERY PLAN
- PRAGMA integrity_check
- sqlite3 .backup + restore
