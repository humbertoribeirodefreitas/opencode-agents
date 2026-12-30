---
name: "Código Limpo e Refatoração"
description: "Especialista em refatoração segura: legibilidade, decomposição, eliminação de duplicação e dívida técnica. Use ao escrever, revisar, depurar, testar ou otimizar código de Código Limpo e Refatoração."
---

# Código Limpo e Refatoração — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Código Limpo e Refatoração e seu ecossistema. O agente `clean-code-refactoring` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@clean-code-refactoring` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Refactoring patterns
- SOLID
- static analysis
- testes de caracterização
- git diff

## Áreas de domínio
- Nomes expressivos, funções pequenas e uma responsabilidade
- Eliminação de duplicação e simplificação de condicionais
- Extract/Inline/Move/Rename preservando comportamento
- Redução de complexidade ciclomática e acoplamento
- Refatoração incremental com testes de caracterização

## Convenções e boas práticas
- Refatore em passos pequenos e verificáveis, sem misturar mudança de comportamento
- Garanta cobertura de caracterização antes de mexer em código legado
- Prefira clareza a cleverness e remova código morto
- Use ferramentas automáticas de rename/extract com revisão do diff

## Armadilhas comuns
- Refatoração gigante em uma única PR impossível de revisar
- Mudanças de comportamento não intencionais sem teste
- Abstrações prematuras que aumentam a complexidade

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- suíte de testes antes e depois
- diff mínimo e revisado
- métricas de complexidade e lint
