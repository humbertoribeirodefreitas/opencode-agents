---
name: "Kotlin"
description: "Especialista em Kotlin: null safety, coroutines, DSLs, functional e interoperabilidade com JVM. Use ao escrever, revisar, depurar, testar ou otimizar código de Kotlin."
---

# Kotlin — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Kotlin e seu ecossistema. O agente `kotlin` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@kotlin` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Kotlin 2.x
- kotlinx.coroutines
- Gradle Kotlin DSL
- Kotest / JUnit 5
- detekt

## Áreas de domínio
- Null safety, sealed classes, data classes e extension functions
- Coroutines, Flow, structured concurrency e Dispatchers
- Functional collections, sequences e lambdas
- Interop com Java, anotações e genéricos
- Ktor, Compose ou Android quando aplicável

## Convenções e boas práticas
- Evite !! e prefira tratamento explícito de nulidade
- Use escopos coroutine (coroutineScope) em vez de GlobalScope
- Prefira val e classes imutáveis para estado
- Aproveite sealed interfaces para estados de UI e domínio

## Armadilhas comuns
- Abuso de extensões e DSLs obscuras
- Bloqueio de thread com runBlocking em produção
- Nulabilidade de platform types vindos do Java sem validação

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- gradle test
- gradle detekt
- gradle build
