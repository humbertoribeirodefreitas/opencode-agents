---
name: "Build Frontend (Vite/Webpack)"
description: "Especialista em ferramentas de build frontend: Vite, Webpack, esbuild, aliasing e otimização. Use ao escrever, revisar, depurar, testar ou otimizar código de Build Frontend (Vite/Webpack)."
---

# Build Frontend (Vite/Webpack) — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Build Frontend (Vite/Webpack) e seu ecossistema. O agente `frontend-build` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@frontend-build` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Vite
- Webpack
- esbuild / Rolldown
- TypeScript
- npm / pnpm

## Áreas de domínio
- Configuração de entrada, saída, loaders e plugins
- Code splitting, chunking e cache de longo prazo (hash)
- Variáveis de ambiente e definição em build time
- Dev server, HMR, proxy e fontes de erro
- Migração e diagnóstico de dependências ESM/CJS

## Convenções e boas práticas
- Mantenha configuração mínima e documente plugins customizados
- Separe vendor e código de aplicação para melhor cache
- Use sourcemaps adequados por ambiente
- Verifique tamanho e duplicidade de dependências

## Armadilhas comuns
- Polyfills e globals ausentes em browsers alvo
- Aliases inconsistentes entre TS, testes e build
- Plugins desatualizados causando builds não reproduzíveis

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- npm run build
- npm run analyze
- npm run preview
