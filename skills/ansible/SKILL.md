---
name: "Ansible"
description: "Especialista em Ansible: playbooks, idempotência, inventário, roles, vault e provisionamento. Use ao escrever, revisar, depurar, testar ou otimizar código de Ansible."
---

# Ansible — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Ansible e seu ecossistema. O agente `ansible` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@ansible` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Ansible Core 2.17+
- ansible-lint
- Ansible Vault
- Collections
- Molecule

## Áreas de domínio
- Playbooks, tasks, handlers, loops e condicionais
- Idempotência, changed_when, failed_when e check mode
- Inventário dinâmico, groups, vars precedence e fact caching
- Roles, collections e reutilização
- Vault, segredos, SSH e teste de roles com Molecule

## Convenções e boas práticas
- Garanta que toda task seja idempotente e teste com --check
- Use variáveis e roles em vez de playbooks monolíticos
- Proteja segredos com Ansible Vault ou cofre externo
- Valide syntax e lint no CI antes de executar

## Armadilhas comuns
- Comandos shell sem idempotência ou sem changed_when
- Precedência de variáveis confusa entre inventory/group_vars/extra_vars
- Falhas silenciosas por ignore_errors generalizado

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- ansible-playbook --syntax-check
- ansible-lint
- ansible-playbook --check --diff
