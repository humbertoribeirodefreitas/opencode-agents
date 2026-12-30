---
name: "Google Cloud (GCP)"
description: "Especialista em GCP: IAM, VPC, GKE, Cloud Run, BigQuery, Pub/Sub e arquitetura multi-região. Use ao escrever, revisar, depurar, testar ou otimizar código de Google Cloud (GCP)."
---

# Google Cloud (GCP) — guia de especialidade (Cloud)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Google Cloud (GCP) e seu ecossistema. O agente `gcp` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@gcp` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- gcloud / Terraform
- Cloud IAM
- GKE / Cloud Run
- BigQuery / Pub/Sub
- Cloud Monitoring

## Áreas de domínio
- IAM: service accounts, roles e workload identity federation
- VPC, firewall, Shared VPC, Cloud NAT e Private Service Connect
- GKE, Cloud Run, Cloud Functions e autoscaling
- BigQuery, Cloud Storage, Cloud SQL e Pub/Sub
- Observabilidade, cotas, billing e multi-região

## Convenções e boas práticas
- Use Workload Identity e evite chaves JSON de service account
- Aplique VPC Service Controls e firewalls restritivos
- Defina orçamentos, alertas de billing e labels obrigatórios
- Projete para falhas de zona e região conforme SLO

## Armadilhas comuns
- Service account com Editor amplo ou chaves exportadas
- Buckets publicamente legíveis ou sem retenção
- Consultas BigQuery sem particionamento gerando custo alto

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- gcloud iam policies /Policy Troubleshooter
- terraform plan
- Cloud Asset Inventory + billing alerts
