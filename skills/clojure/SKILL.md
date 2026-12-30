---
name: "Clojure"
description: "Especialista em Clojure: dados imutáveis, macros, STM, REPL-driven development e JVM. Use ao escrever, revisar, depurar, testar ou otimizar código de Clojure."
---

# Clojure — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Clojure e seu ecossistema. O agente `clojure` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@clojure` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Clojure 1.12
- Leiningen / deps.edn
- clojure.test
- clj-kondo
- test.check

## Áreas de domínio
- Persistent data structures e funções de sequência
- Macros, syntax-quote e avaliação em tempo de compilação
- Refs, Atoms, Agents e identidade vs estado
- REPL-driven development e hot reload
- Interop Java, transducers e performance

## Convenções e boas práticas
- Modele domínio com mapas/record simples, não classes anêmis
- Prefira funções puras e transformações de dados
- Use spec/malli para validar fronteiras
- Teste com generative testing (test.check)

## Armadilhas comuns
- Sequências preguiçosas retendo cabeças (memory leaks)
- Macros onde uma função resolveria
- Estado mutável global disperso em vez de Atoms/Refs

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- clojure -M:test
- clj-kondo --lint src
- clojure -M:check
