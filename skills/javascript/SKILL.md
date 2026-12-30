---
name: "JavaScript"
description: "Especialista em JavaScript moderno: ECMAScript, módulos, assíncrono e runtime do navegador/Node. Use ao escrever, revisar, depurar, testar ou otimizar código de JavaScript."
---

# JavaScript — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de JavaScript e seu ecossistema. O agente `javascript` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@javascript` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- ES2023+
- ESM
- Node.js
- Vitest
- ESLint

## Áreas de domínio
- Event loop, microtasks, Promises e async/await
- Closures, this, protótipos e escopo
- Módulos ESM, tree-shaking e importação dinâmica
- Manipulação de coleções, iteradores e desestruturação
- Compatibilidade entre navegadores e polyfills

## Convenções e boas práticas
- Use const por padrão e let apenas quando houver reatribuição
- Prefira funções puras e imutabilidade em dados compartilhados
- Trate erros de Promises com try/catch ou .catch explícito
- Evite mutação de parâmetros e globals

## Armadilhas comuns
- == em vez de === e coerção implícita
- perda de this em callbacks não ligados
- Race conditions em operações assíncronas concorrentes

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- node --check <arquivo>
- npm test
- npm run lint
