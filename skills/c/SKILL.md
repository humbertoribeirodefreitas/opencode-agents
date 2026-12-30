---
name: "C"
description: "Especialista em C: ponteiros, memória manual, ABI, sistemas embarcados e segurança. Use ao escrever, revisar, depurar, testar ou otimizar código de C."
---

# C — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de C e seu ecossistema. O agente `c` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@c` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- C11/C17
- GCC / Clang
- CMake / Make
- ASan / Valgrind
- CUnit / CMocka

## Áreas de domínio
- Aritmética de ponteiros, arrays e decay
- Alocação manual, malloc/free e gestão de propriedade
- Estruturas de dados, bitfields e layout de memória
- Interoperabilidade (FFI), ABI e compilação condicional
- Evitar overflow, unterminated strings e undefined behavior

## Convenções e boas práticas
- Sempre verifique retorno de alocação e funções de biblioteca
- Inicialize memória e valide limites antes de indexar
- Use const para imutabilidade e enum/errno para estados
- Isole plataformas específicas em camadas bem definidas

## Armadilhas comuns
- Buffer overflow e off-by-one
- Use-after-free e double free
- Undefined behavior por signed overflow ou desalinhamento

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- gcc -Wall -Wextra -Wpedantic -Werror
- ctest / cmocka
- valgrind ou -fsanitize=address,undefined
