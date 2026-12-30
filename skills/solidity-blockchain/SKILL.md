---
name: "Solidity e Contratos Inteligentes"
description: "Especialista em Solidity e Web3: EVM, segurança de contratos, gas, testes e auditoria. Use ao escrever, revisar, depurar, testar ou otimizar código de Solidity e Contratos Inteligentes."
---

# Solidity e Contratos Inteligentes — guia de especialidade (Especialidades)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Solidity e Contratos Inteligentes e seu ecossistema. O agente `solidity-blockchain` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@solidity-blockchain` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Solidity 0.8+
- Foundry / Hardhat
- OpenZeppelin
- Slither / Echidna
- EVM

## Áreas de domínio
- Storage vs memory vs calldata, gas e otimizações
- Reentrancy, Checks-Effects-Interactions e guardas
- Acesso, upgradeability (proxies), oráculos e assinaturas
- Padrões ERC-20/721/1155 e interoperabilidade
- Testes com fuzzing/invariants e verificação formal

## Convenções e boas práticas
- Use OpenZeppelin auditado e minimalize superfície de ataque
- Aplique Checks-Effects-Interactions e nonReentrant em chamadas externas
- Valide entradas, eventos e permissões com testes de invariant
- Fixe versão do compilador e revise bytecode/gas no CI

## Armadilhas comuns
- Reentrancy e chamadas externas antes de atualizar estado
- Aprovações e assinaturas sem replay protection ou domínio
- Delegado em proxy sem proteção de inicialização

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- forge test + forge fuzz
- slither . / echidna
- verificação de cobertura e diff de gas
