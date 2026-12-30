---
name: "Groovy"
description: "Especialista em Groovy: dinamismo na JVM, DSLs, Gradle, Spock e interop Java. Use ao escrever, revisar, depurar, testar ou otimizar código de Groovy."
---

# Groovy — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Groovy e seu ecossistema. O agente `groovy` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@groovy` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Groovy 4
- Gradle
- Spock
- CodeNarc
- Java 21+

## Áreas de domínio
- Groovy dynamic, @CompileStatic e tipos
- Closures, GDK e coleções
- DSLs internalizadas e scripts de build (Gradle)
- Spock specifications e data-driven tests
- Interop com Java e performance de compilation

## Convenções e boas práticas
- Use @CompileStatic em código de produção crítico
- Prefira tipagem explícita em APIs e scripts compartilhados
- Aproveite Spock given/when/then para testes legíveis
- Mantenha build scripts declarativos e versionados

## Armadilhas comuns
- Resolução dinâmica de métodos custosa em loops
- Metaprogramação global que afeta outras bibliotecas
- Diferenças sutis entre ==, equals e compareTo

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- ./gradlew test
- ./gradlew check
- codenarcMain
