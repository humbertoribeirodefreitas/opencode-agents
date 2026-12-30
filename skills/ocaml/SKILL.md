---
name: "OCaml"
description: "Especialista em OCaml: tipos algébricos, módulos/functors, pattern matching e compilação nativa. Use ao escrever, revisar, depurar, testar ou otimizar código de OCaml."
---

# OCaml — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de OCaml e seu ecossistema. O agente `ocaml` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@ocaml` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- OCaml 5.x
- Dune
- Alcotest
- opam
- OCamlformat

## Áreas de domínio
- Variants, records, polymorphic variants e GADTs
- Módulos, signatures e functors
- Pattern matching exaustivo e exceções tipadas
- Effects concorrentes (domains, fibers) no OCaml 5
- Interop C e bibliotecas Jane Street / Core

## Convenções e boas práticas
- Deixe o compilador guiar o desenho de tipos
- Use módulos para encapsular invariantes e expor smart constructors
- Prefira variantes a strings ou flags booleanas
- Formateie com ocamlformat e documente módulos com .mli

## Armadilhas comuns
- Pattern matching não exaustivo suprimido por wildcard
- Variáveis mutáveis e referências onde tipos imutáveis bastam
- Vazamento de representação interna em .mli

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- dune build @all
- dune runtest
- ocamlformat --check
