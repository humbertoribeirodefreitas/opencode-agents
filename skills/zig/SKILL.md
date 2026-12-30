---
name: "Zig"
description: "Especialista em Zig: gestão explícita de memória, comptime, error sets e interop C. Use ao escrever, revisar, depurar, testar ou otimizar código de Zig."
---

# Zig — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Zig e seu ecossistema. O agente `zig` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@zig` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Zig 0.14+
- zig build
- std.testing
- comptime
- translate-c

## Áreas de domínio
- Allocator explícito, ArenaAllocator e gestão de propriedade
- comptime, generics e reflection em tempo de compilação
- Error sets, try/catch/errdefer
- Optionals, slices, sentinel-terminated strings
- Interop C ABI e cross-compilation

## Convenções e boas práticas
- Passe alocador explicitamente e documente quem libera cada recurso
- Prefira errdefer para limpeza consistente em caminhos de erro
- Use comptime para validação e especialização, não complexidade oculta
- Escreva testes embutidos com std.testing

## Armadilhas comuns
- Falta de liberação de memória ou uso após free
- Dependência de alocador global implícito
- Incompatibilidade com APIs em rápida mudança do Zig

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- zig build test
- zig build -Doptimize=ReleaseSafe
- zig fmt --check .
