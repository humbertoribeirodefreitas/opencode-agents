---
name: "Elixir"
description: "Especialista em Elixir: BEAM, OTP, pattern matching, pipelines e sistemas tolerantes a falhas. Use ao escrever, revisar, depurar, testar ou otimizar código de Elixir."
---

# Elixir — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Elixir e seu ecossistema. O agente `elixir` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@elixir` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Elixir 1.17+
- OTP
- ExUnit
- mix
- Credo / Dialyzer

## Áreas de domínio
- Pattern matching, guardas e multi-clause functions
- Pipe operator, Enum/Stream e comprehensions
- GenServer, Supervisor, Task e árvores de supervisão
- Phoenix, LiveView e Ecto quando aplicável
- Tipagem com typespecs e Dialyzer

## Convenções e boas práticas
- Deixe falhas isoladas e recuperadas por supervisores ('let it crash')
- Prefira funções puras e imutabilidade
- Modele estados com structs e pattern matching explícito
- Escreva testes ExUnit com doctests e property tests

## Armadilhas comuns
- Processos sem supervisor ou estado não recuperável
- Enum sobre coleções infinitas ou muito grandes
- Uso de Agent/GenServer para dados que poderiam ser imutáveis

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- mix test
- mix credo --strict
- mix dialyzer
