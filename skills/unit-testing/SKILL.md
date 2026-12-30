---
name: "Testes Unitários"
description: "Especialista em testes unitários: isolamento, mocks, AAA, propriedades e cobertura útil. Use ao escrever, revisar, depurar, testar ou otimizar código de Testes Unitários."
---

# Testes Unitários — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Testes Unitários e seu ecossistema. O agente `unit-testing` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@unit-testing` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- pytest / Jest / JUnit / xUnit
- Test Doubles
- Fakes
- Property-based testing
- Coverage

## Áreas de domínio
- Estrutura Arrange-Act-Assert e nomes descritivos
- O que mockar (fronteiras) vs usar fakes/objetos reais
- Testes determinísticos, rápidos e independentes de ordem
- Casos de borda, erros e invariantes (property-based)
- Cobertura como diagnóstico, não meta cega

## Convenções e boas práticas
- Teste comportamento observável, não detalhes privados
- Prefira fakes leves a mocks frágeis acoplados à implementação
- Um motivo de falha claro por teste e mensagens de assertion úteis
- Corrija regressões com um teste que falha antes do fix

## Armadilhas comuns
- Testes que espelham a implementação e quebram em refatorações
- Mocks excessivos que não validam nada de real
- Dependência de relógio, rede ou ordem de execução

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- suíte unitária em CI
- mutation testing quando crítico
- cobertura de linhas e branches analisada criticamente
