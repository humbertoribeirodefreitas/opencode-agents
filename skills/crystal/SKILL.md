---
name: "Crystal"
description: "Especialista em Crystal: tipagem estática com sintaxe Ruby, fibers, HTTP e performance nativa. Use ao escrever, revisar, depurar, testar ou otimizar código de Crystal."
---

# Crystal — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Crystal e seu ecossistema. O agente `crystal` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@crystal` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Crystal 1.14+
- shards
- Spec
- ameba
- LLVM

## Áreas de domínio
- Type inference, union types e nil safety
- Fibers, channels e concorrência cooperativa
- Macros e compile-time code generation
- HTTP::Server, DB e shards
- Interop C e compilação release

## Convenções e boas práticas
- Declare tipos em assinaturas públicas e deixe inferência no corpo
- Use nil? / try e evite .not_nil! em produção
- Feche recursos como conexões e arquivos com block ensure
- Escreva specs com describe/it e testes de tipo

## Armadilhas comuns
- Union de tipos crescendo em branches condicionais
- Exceções em fibers sem tratamento
- Macros que geram código difícil de depurar

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- crystal spec
- crystal build --release src/app.cr
- ameba
