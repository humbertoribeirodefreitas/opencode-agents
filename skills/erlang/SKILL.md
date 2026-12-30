---
name: "Erlang"
description: "Especialista em Erlang/OTP: concorrência de processos, supervisão, hot code loading e distribuição. Use ao escrever, revisar, depurar, testar ou otimizar código de Erlang."
---

# Erlang — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Erlang e seu ecossistema. O agente `erlang` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@erlang` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Erlang/OTP 27
- rebar3
- EUnit / Common Test
- Dialyzer
- observer

## Áreas de domínio
- Processos leves, message passing e mailbox
- gen_server, gen_statem, sup e aplicações OTP
- Hot code loading e release upgrades
- Distribuição, net_kernel e tolerância a.partições
- Binaries, bit syntax e protocolos de rede

## Convenções e boas práticas
- Projete árvores de supervisão com estratégias de restart adequadas
- Mantenha processos pequenos e com responsabilidade única
- Trate timeouts e mensagens inesperadas explicitamente
- Use -spec/-type e valide com Dialyzer

## Armadilhas comuns
- Mailbox crescente por mensagens não tratadas
- Processos linkeados sem estratégia de contenção
- Bloqueio longo dentro de gen_server (reduz throughput)

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- rebar3 eunit && rebar3 ct
- rebar3 dialyzer
- rebar3 xref
