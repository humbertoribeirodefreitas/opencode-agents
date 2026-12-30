---
name: "Kubernetes"
description: "Especialista em Kubernetes: workloads, networking, recursos, probes, Helm e segurança. Use ao escrever, revisar, depurar, testar ou otimizar código de Kubernetes."
---

# Kubernetes — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Kubernetes e seu ecossistema. O agente `kubernetes` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@kubernetes` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Kubernetes 1.31+
- kubectl
- Helm
- Kustomize
- kubeconform / kube-score

## Áreas de domínio
- Deployments, StatefulSets, DaemonSets, Jobs e CronJobs
- Services, Ingress/Gateway API, NetworkPolicies e DNS
- Requests/limits, QoS, HPA, PodDisruptionBudget e scheduling
- Liveness/readiness/startup probes e graceful termination
- RBAC, ServiceAccounts, Pod Security e segredos

## Convenções e boas práticas
- Defina requests e limits e configure probes em todo workload
- Use namespaces, RBAC least privilege e NetworkPolicies
- Versione manifests e valide no CI com kubeconform/kube-score
- Planeje PDB e rolling updates para disponibilidade

## Armadilhas comuns
- Liveness probe agressiva reiniciando serviço lento
- Ausência de requests causando overcommit e OOMKilled
- Segredos commitados ou expostos em manifests

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- kubectl apply --dry-run=client -f .
- kubeconform / kube-score
- kubectl describe + logs + events
