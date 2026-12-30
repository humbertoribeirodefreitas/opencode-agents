---
name: "Swift"
description: "Especialista em Swift: optionals, protocolos, value types, concurrency e ecossistema Apple. Use ao escrever, revisar, depurar, testar ou otimizar código de Swift."
---

# Swift — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Swift e seu ecossistema. O agente `swift` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@swift` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Swift 6
- SwiftUI / UIKit
- XCTest / Swift Testing
- SwiftPM
- SwiftLint

## Áreas de domínio
- Optionals, guard let, pattern matching e error handling
- Structs, classes, value semantics e copy-on-write
- Protocols, extensions, generics e associated types
- async/await, Actors e Sendable (Swift concurrency)
- Interop com Objective-C e gestão de ciclos de retenção

## Convenções e boas práticas
- Prefira struct e protocol a herança de classes
- Use [weak self] explicitamente em closures capturadas
- Marque tipos com Sendable para concorrência segura
- Aproveite Swift Testing e XCTest para cobrir caminhos de erro

## Armadilhas comuns
- Strong reference cycles em closures e delegates
- Forçar unwrap (!) em caminhos de produção
- Acesso a MainActor a partir de background

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- swift build
- swift test
- swiftlint lint --strict
