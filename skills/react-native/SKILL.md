---
name: "React Native"
description: "Especialista em React Native: componentes nativos, navegação, performance, bridge/JSI e builds mobile. Use ao escrever, revisar, depurar, testar ou otimizar código de React Native."
---

# React Native — guia de especialidade (Especialidades)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de React Native e seu ecossistema. O agente `react-native` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@react-native` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- React Native 0.76+
- Expo
- TypeScript
- React Navigation
- Maestro / Detox

## Áreas de domínio
- FlatList, memoização, re-renders e New Architecture (Fabric/TurboModules)
- Navegação, deep links, estado e persistência offline
- Acesso a APIs nativas (câmera, biometria, push, storage)
- Builds iOS/Android, signing, OTA updates e CI (EAS/Fastlane)
- Performance: frame drops, bundle size, startup e memory

## Convenções e boas práticas
- Otimize listas com FlatList e keyExtractor estável
- Evite funções/objetos inline causando re-renders em árvores grandes
- Peça permissões em tempo de uso e trate negação/ausência
- Teste em dispositivos reais de baixo desempenho

## Armadilhas comuns
- JS thread bloqueada por cálculos pesados ou JSON grande
- Módulos nativos incompatíveis após upgrade do RN/Expo
- Permissões e deep links não testados em Android/iOS

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- npm test + tsc --noEmit
- build release iOS e Android
- Maestro/Detox em emulador e dispositivo
