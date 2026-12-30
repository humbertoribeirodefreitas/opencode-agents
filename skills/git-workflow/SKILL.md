---
name: "Git e Fluxo de Trabalho"
description: "Especialista em Git: branches, commits atômicos, rebase, bisect, hooks e recuperação de histórico. Use ao escrever, revisar, depurar, testar ou otimizar código de Git e Fluxo de Trabalho."
---

# Git e Fluxo de Trabalho — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Git e Fluxo de Trabalho e seu ecossistema. O agente `git-workflow` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@git-workflow` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Git 2.45+
- Conventional Commits
- GitHub Flow / Trunk-Based
- git bisect / reflog
- pre-commit

## Áreas de domínio
- História limpa: commits atômicos e mensagens significativas
- Branching, merge vs rebase e resolução de conflitos
- Ferramentas de diagnóstico: blame, bisect, reflog, stash, cherry-pick
- Hooks, assinatura de commits e proteção de branches
- Recuperação segura de arquivos e commits perdidos

## Convenções e boas práticas
- Faça commits pequenos e com motivo único
- Nunca reescreva histórico já publicado/shared sem coordenação
- Revise git status/diff antes de commitar e não commite segredos
- Use bisect para localizar regressões e reflog para recuperar estado

## Armadilhas comuns
- git push --force em branch compartilhada
- Commit de arquivos gerados, .env ou credenciais
- Conflitos resolvidos sem entender o objetivo de ambas as mudanças

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- git status / git diff --check
- hooks (lint, format, secret scan)
- testes no merge/PR antes de integrar
