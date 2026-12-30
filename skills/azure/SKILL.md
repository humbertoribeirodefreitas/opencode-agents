---
name: "Azure"
description: "Especialista em Azure: Entra ID, RBAC, VNet, AKS, App Service, storage e Azure DevOps. Use ao escrever, revisar, depurar, testar ou otimizar código de Azure."
---

# Azure — guia de especialidade (Cloud)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Azure e seu ecossistema. O agente `azure` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@azure` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Azure CLI / Bicep
- Microsoft Entra ID
- AKS
- App Service / Functions
- Key Vault / Monitor

## Áreas de domínio
- Entra ID, managed identities, RBAC e Conditional Access
- VNet, NSGs, Private Link, peering e DNS privado
- AKS, App Service, Container Apps e Functions
- Storage, Cosmos DB, Azure SQL e Key Vault
- Monitor/Log Analytics, Budget e governança (Policy, tags)

## Convenções e boas práticas
- Use managed identities e Key Vault em vez de connection strings
- Aplique RBAC no escopo mínimo (resource group)
- Proteja endpoints com Private Link e NSGs restritivos
- Versione infraestrutura com Bicep e valide o what-if

## Armadilhas comuns
- Service principals com segredos sem rotação
- Acesso público a Storage Accounts ou databases
- Falta de limites de custo e de retenção de logs

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- az deployment group what-if
- az policy state / Security Center
- revisão de logs e orçamento
