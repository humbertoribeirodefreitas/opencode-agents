---
name: "Flutter"
description: "Especialista em Flutter/Dart: widget tree, layout, estado, renderização, plataformas e testes. Use ao escrever, revisar, depurar, testar ou otimizar código de Flutter."
---

# Flutter — guia de especialidade (Especialidades)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Flutter e seu ecossistema. O agente `flutter` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@flutter` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Flutter 3.24+
- Dart 3
- Bloc / Riverpod / Provider
- flutter_test / integration_test
- DevTools

## Áreas de domínio
- Widget tree, Element/RenderObject e ciclo de vida
- Layout constraints, flex, Slivers e custom paint
- Gestão de estado e reconstrução seletiva (const, RepaintBoundary)
- Platform channels, FFI e integração iOS/Android/Web
- Testes de widget e golden tests e performance (DevTools)

## Convenções e boas práticas
- Use const widgets amplamente para reduzir rebuilds
- Quebre build() em widgets pequenos e declarativos
- Disponha controllers, streams e subscriptions no dispose
- Meça frame time com DevTools antes de otimizar

## Armadilhas comuns
- Build methods pesados ou chamadas de rede dentro de build
- Overflow por constraints mal entendidos
- Estado global sem escopo causando rebuilds em toda a árvore

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- flutter analyze
- flutter test
- flutter build release + DevTools timeline
