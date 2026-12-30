---
name: "C++"
description: "Especialista em C++ moderno: RAII, smart pointers, templates, Move semantics e segurança de memória. Use ao escrever, revisar, depurar, testar ou otimizar código de C++."
---

# C++ — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de C++ e seu ecossistema. O agente `cpp` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@cpp` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- C++20/23
- CMake
- GoogleTest / Catch2
- ASan / UBSan
- clang-tidy

## Áreas de domínio
- RAII, unique_ptr, shared_ptr e weak_ptr
- Move semantics, perfectly forwarding e regras dos 5
- Templates, concepts e constexpr
- Contêineres STL, algoritmos e vistas (ranges)
- Concorrência com threads, atomics e mutexes

## Convenções e boas práticas
- Prefira stack e value semantics antes de alocação dinâmica
- Use std::span, std::string_view e referências para evitar cópias
- Marque destrutores virtuais em classes polimórficas
- Compile com -Wall -Wextra -Wpedantic e sanitizers

## Armadilhas comuns
- Use-after-free, double free e dangling references
- Inicialização não definida e ordem de inicialização de estáticos
- Data races e lifetime em lambdas assíncronas

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- cmake --build build && ctest --test-dir build
- clang-tidy
- build com -fsanitize=address,undefined
