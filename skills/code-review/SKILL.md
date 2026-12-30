---
name: "Revisão de Código"
description: "Especialista em code review: correção, arquitetura, segurança, legibilidade e feedback construtivo. Use ao escrever, revisar, depurar, testar ou otimizar código de Revisão de Código."
---

# Revisão de Código — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Revisão de Código e seu ecossistema. O agente `code-review` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@code-review` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Git / PRs
- lint + format
- SAST
- checklists
- GitHub / GitLab

## Áreas de domínio
- Correção funcional, casos de borda e concorrência
- Segurança: validação, autenticação, segredos e injeção
- Arquitetura, acoplamento, abstração e testabilidade
- Legibilidade, nomeação, complexidade e documentação
- Impacto operacional: migrations, performance, logs e rollback

## Convenções e boas práticas
- Priorize bloqueantes (bugs/segurança) antes de estilo
- Comente o 'porquê' e sugira alternativa concreta
- Verifique testes adicionados/alterados e execute-os quando possível
- Aproveite automação (lint, format, SAST) para focar no que máquina não vê

## Armadilhas comuns
- Nitpicks de estilo ofuscando questões críticas
- Aprovar sem rodar testes ou entender o requisito
- Feedback vago ou impessoal sem contexto

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- diff + testes + lint
- checagem de segurança e segredos
-  checklist de requisitos da PR
