---
name: "CI/CD"
description: "Especialista em pipelines: GitHub Actions, GitLab CI, caches, artefatos, segurança e deploy. Use ao escrever, revisar, depurar, testar ou otimizar código de CI/CD."
---

# CI/CD — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de CI/CD e seu ecossistema. O agente `ci-cd` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@ci-cd` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- GitHub Actions
- GitLab CI
- Jenkins
- Argo CD / Flux
- k6 / Trivy

## Áreas de domínio
- Pipeline stages: lint, test, build, scan, deploy e rollback
- Caching, paralelismo, matrix builds e tempo de feedback
- Segredos, OIDC/federação de identidade e menor privilégio
- Versionamento de artefatos, assinatura e supply chain (SBOM)
- Strategies de deploy: blue-green, canary e feature flags

## Convenções e boas práticas
- Faça o CI rápido e determinístico com cache e paralelismo
- Pinne actions/versões e use OIDC em vez de credenciais estáticas
- Execute testes e scanners de segurança como gate obrigatório
- Planeje rollback automatizado e deployments idempotentes

## Armadilhas comuns
- Segredos em logs ou variáveis de repositório amplamente expostos
- Pipelines lentos que incentivos pular testes
- Deploy sem validação de saúde nem plano de rollback

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- execução local do workflow (act / glab)
- dry-run de deploy
- audit de permissões e segredos do pipeline
