---
name: "Haskell"
description: "Especialista em Haskell: pureza, typeclasses, monads, lazy evaluation e GHC. Use ao escrever, revisar, depurar, testar ou otimizar código de Haskell."
---

# Haskell — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Haskell e seu ecossistema. O agente `haskell` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@haskell` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- GHC 9.10+
- Cabal / Stack
- Hspec / Tasty
- HLint
- QuickCheck

## Áreas de domínio
- Typeclasses (Functor, Applicative, Monad, Foldable, Traversable)
- Data types algébricos, newtypes e deriving via
- Lazy vs strict evaluation, space leaks e strictness
- Transformed monads, Reader/State/Except e streaming
- FFI, GHC extensions e bibliotecas bases

## Convenções e boas práticas
- Torne tipos inválidos impossíveis com ADTs e smart constructors
- Use newtypes para distinguir domínios e evitar orphans
- Prefira Foldable/Traversable e combinadores existentes
- Escreva propriedades com QuickCheck para leis e invariantes

## Armadilhas comuns
- Space leaks por thunks acumulados
- Abuso de unsafePerformIO ouIORef sem necessidade
- Orphan instances e sobreposição de instâncias

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- cabal test ou stack test
- hlint .
- ghc -Wall -Werror
