---
name: "Lua"
description: "Especialista em Lua: tabelas, metatables, coroutines, embeddings e scripting de jogos. Use ao escrever, revisar, depurar, testar ou otimizar código de Lua."
---

# Lua — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Lua e seu ecossistema. O agente `lua` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@lua` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Lua 5.4 / LuaJIT
- LuaRocks
- busted
- luacheck
- stylua

## Áreas de domínio
- Tabelas como arrays/maps e metatables/metamethods
- Closures, escopo léxico e varargs
- Coroutines e agendamento cooperativo
- Embedding em C, bindings e sandboxing
- Performance com LuaJIT e FFI

## Convenções e boas práticas
- Use tabelas locais e evite globais implícitas
- Prefira ipairs/pairs adequados e pré-aloque tabelas em hot paths
- Isole código não confiável com ambientes/sandboxes
- Documente contratos de metatables

## Armadilhas comuns
- Índices iniciando em 0 ou comprimento indefinido em tabelas esparsas
- Variáveis globais acidentais por esquecer local
- Ciclos de referência e coleta de lixo em long-running scripts

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- busted
- luacheck .
- stylua --check .
