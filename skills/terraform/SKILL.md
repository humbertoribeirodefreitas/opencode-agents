---
name: "Terraform e IaC"
description: "Especialista em Terraform: módulos, state, plan, workspaces, drift e gestão de segredos. Use ao escrever, revisar, depurar, testar ou otimizar código de Terraform e IaC."
---

# Terraform e IaC — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Terraform e IaC e seu ecossistema. O agente `terraform` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@terraform` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Terraform 1.9+ / OpenTofu
- tflint
- tfsec / Checkov
- remote state
- Terragrunt

## Áreas de domínio
- Providers, resources, data sources, for_each e count
- Módulos reutilizáveis, outputs e composição de ambientes
- State remoto, locking, workspaces e drift detection
- Import de recursos existentes e mudanças destrutivas
- Segurança: variáveis sensíveis, backend e permissões de CI

## Convenções e boas práticas
- Sempre rode fmt, validate e plan e revise o diff antes de apply
- Use remote state com locking e CI com aprovação em plan
- Prefira for_each a count para recursos nomeados
- Separe ambientes e minimize resources de ciclo de vida longo

## Armadilhas comuns
- State local ou sem lock causando corrupção/concorrência
- Segredos em arquivos .tfvars ou no state sem proteção
- Mudanças que forçam recreate de recursos com estado

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- terraform fmt -check && terraform validate
- terraform plan -out=tfplan
- tflint + tfsec / checkov
