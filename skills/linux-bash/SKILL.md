---
name: "Linux e Bash"
description: "Especialista em Linux e shell scripting: processos, permissões, systemd, automação e robustez. Use ao escrever, revisar, depurar, testar ou otimizar código de Linux e Bash."
---

# Linux e Bash — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Linux e Bash e seu ecossistema. O agente `linux-bash` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@linux-bash` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Bash 5+
- POSIX utilities
- systemd
- shellcheck
- grep / awk / sed / jq

## Áreas de domínio
- Processos, sinais, exit codes, pipes e redirecionamentos
- Quoting, expansão, globbing e arranjos/loops
- Permissões, usuários, arquivos especiais e montagens
- systemd units, journald, cron e timers
- Diagnóstico: strace, lsof, ss, top, df, journalctl

## Convenções e boas práticas
- Use set -euo pipefail, declare variáveis e quote sempre expansões
- Prefira ferramentas POSIX/simples e processe dados com jq/awk
- Trate limpeza com trap e valide pré-requisitos no início
- Teste scripts com shellcheck e em ambiente isolado

## Armadilhas comuns
- Palavras não citadas quebrando espaços ou globbing
- Parsing de ls/saída humana em vez de dados estruturados
- Usar rm -rf com variável vazia ou caminho não validado

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- shellcheck script.sh
- bash -n script.sh
- teste em container / sandbox
