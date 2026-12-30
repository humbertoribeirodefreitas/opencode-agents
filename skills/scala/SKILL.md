---
name: "Scala"
description: "Especialista em Scala: FP, tipos algébricos, cats/effect, collections e JVM. Use ao escrever, revisar, depurar, testar ou otimizar código de Scala."
---

# Scala — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Scala e seu ecossistema. O agente `scala` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@scala` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Scala 3
- sbt / Mill
- ScalaTest / MUnit
- cats-effect
- scalafmt / scalafix

## Áreas de domínio
- ADTs, pattern matching, given/using e extensões
- Imutabilidade, Option/Either/Try e for-comprehensions
- Effects, gestão de recursos e concorrência com cats-effect / ZIO
- Collections, lazy views e performance na JVM
- Interop Java e binary compatibility

## Convenções e boas práticas
- Prefira expressões totalmente tipadas e funções puras no domínio
- Isole efeitos na borda do programa
- Modele erros de domínio com Either em vez de exceções
- Use scalafmt e verifique compatibilidade binária

## Armadilhas comuns
- Abuso de inferência em APIs públicas (compile-time explosivo)
- Exceções em código funcional puro
- Acoplamento a frameworks que escondem efeitos

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- sbt test
- sbt scalafmtCheckAll
- sbt compile
