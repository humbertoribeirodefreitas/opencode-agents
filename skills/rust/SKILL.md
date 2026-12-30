---
name: "Rust"
description: "Especialista em Rust: ownership, borrowing, lifetimes, traits, async e segurança sem GC. Use ao escrever, revisar, depurar, testar ou otimizar código de Rust."
---

# Rust — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Rust e seu ecossistema. O agente `rust` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@rust` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Rust 1.80+
- Cargo
- clippy
- rustfmt
- tokio
- Miri

## Áreas de domínio
- Ownership, borrowing, lifetimes e slices
- Traits, generics, enums e pattern matching
- Result/Option e propagação de erros (thiserror, anyhow)
- Async/await, Future, Send/Sync e Tokio
- FFI, unsafe circunscrito e abstrações de custo zero

## Convenções e boas práticas
- Modele estados com enums e torne estados inválidos não representáveis
- Prefira &str e &[T] a alocações desnecessárias
- Minimize blocos unsafe e documente invariantes
- Escreva testes unitários e doc-tests junto ao código

## Armadilhas comuns
- Borrow checker combatido com clones desnecessários
- Deadlocks com Mutex/RwLock em código async
- Panics em caminhos recuperáveis em vez de Result

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- cargo test
- cargo clippy -- -D warnings
- cargo fmt --check
