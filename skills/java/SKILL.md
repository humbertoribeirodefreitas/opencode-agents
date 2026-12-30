---
name: "Java"
description: "Especialista em Java moderno: JVM, coleções, streams, generics, concorrência e Maven/Gradle. Use ao escrever, revisar, depurar, testar ou otimizar código de Java."
---

# Java — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Java e seu ecossistema. O agente `java` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@java` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Java 21+
- JUnit 5
- Maven / Gradle
- SLF4J
- SpotBugs

## Áreas de domínio
- Records, sealed classes, pattern matching e switch expressions
- Generics com wildcards e variance
- java.util.concurrent, CompletableFuture e virtual threads
- Streams, Optional e coleções imutáveis
- Gestão de memória, GC e diagnóstico da JVM

## Convenções e boas práticas
- Prefira imutabilidade e interfaces a classes concretas
- Feche recursos com try-with-resources
- Valide entradas em fronteiras públicas e lance exceções específicas
- Mantenha logs estruturados sem dados sensíveis

## Armadilhas comuns
- Uso de == para comparar Strings ouboxed Integers
- Optional como campo ou parâmetro de método
- Bloqueio de threads em virtual threads (pinning)

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- mvn test ou ./gradlew test
- ./gradlew check
- jcmd / jfr para diagnóstico
