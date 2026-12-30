---
name: "PowerShell"
description: "Especialista em PowerShell: cmdlets, pipeline de objetos, módulos, erro e automação Windows. Use ao escrever, revisar, depurar, testar ou otimizar código de PowerShell."
---

# PowerShell — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de PowerShell e seu ecossistema. O agente `powershell` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@powershell` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- PowerShell 7+
- PSScriptAnalyzer
- Pester
- PSModules
- Windows Admin / WinRM

## Áreas de domínio
- Cmdlets, Verb-Noun, parâmetros e pipeline de objetos
- ErrorActionPreference, try/catch/finally e $Error
- Módulos, funções avançadas e shouldProcess
- Provedores, registry, serviços, Active Directory e WMI/CIM
- Remoting, ACLs, assinatura de scripts e ExecutionPolicy

## Convenções e boas práticas
- Prefira cmdlets nativos e objetos a parsing de texto
- Use -ErrorAction Stop e trate erros explicitamente
- Declare [CmdletBinding()] e SupportsShouldProcess em funções com impacto
- Formate com Invoke-Formatter e teste com Pester

## Armadilhas comuns
- Comparações case-insensitive e coerção de tipos implícita
- Alterar $ErrorActionPreference sem isolar escopo
- Confiar em ExecutionPolicy como controle de segurança

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- Pester
- PSScriptAnalyzer
- pwsh -NoProfile -File script.ps1
