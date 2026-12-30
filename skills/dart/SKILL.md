---
name: "Dart"
description: "Especialista em Dart: null safety, async, isolates, OOP e base do Flutter. Use ao escrever, revisar, depurar, testar ou otimizar código de Dart."
---

# Dart — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Dart e seu ecossistema. O agente `dart` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@dart` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Dart 3.x
- dart analyze
- dart test
- pub
- very_good_analysis

## Áreas de domínio
- Null safety, sound types e flow analysis
- Future, Stream, async/await e isolates
- Classes, mixins, extensions, sealed classes e patterns
- Generics, collections e records
- FFI, package structure e pubspec

## Convenções e boas práticas
- Evite ! e use promoção de tipo ou ?. / ??
- Feche StreamSubscriptions e timers no dispose
- Prefira imutabilidade e const constructors
- Analise com dart analyze e formate com dart format

## Armadilhas comuns
- Memory leaks por listeners/controllers não descartados
- Isolates trocando objetos não enviáveis
- Uso de dynamic eliminando benefícios de null safety

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- dart analyze
- dart test
- dart format --output=none --set-exit-if-changed .
