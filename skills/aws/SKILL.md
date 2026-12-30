---
name: "AWS"
description: "Especialista em AWS: arquitetura, IAM, VPC, EC2/ECS/EKS, serverless, persistência e custo. Use ao escrever, revisar, depurar, testar ou otimizar código de AWS."
---

# AWS — guia de especialidade (Cloud)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de AWS e seu ecossistema. O agente `aws` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@aws` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- AWS CLI / CDK
- IAM / STS
- VPC
- Lambda / ECS / EKS
- S3 / RDS / DynamoDB

## Áreas de domínio
- IAM least privilege, roles, policies e acesso entre contas
- VPC: subnets, NAT, security groups, endpoints e conectividade
- Compute: EC2, ECS/EKS, Lambda, autoscaling e Availability Zones
- Dados: S3, RDS/Aurora, DynamoDB e backup
- Observabilidade, custo (Cost Explorer), tagging e resiliência

## Convenções e boas práticas
- Use roles temporárias e OIDC em pipelines, nunca chaves longas
- Projete para multi-AZ e defina RTO/RPO explícitos
- Aplique tags de custo/owner e monitore gastos por serviço
- Prefira serviços gerenciados quando reduzem operação sem perder controle

## Armadilhas comuns
- Políticas IAM com * ou credenciais estáticas em código
- Security group 0.0.0.0/0 em serviços sensíveis
- Recursos sem backup, lifecycle ou limite de custo

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- IAM Access Analyzer / Policy Validator
- aws configure + dry-run de CLI
- revisão de custo e(tag) compliance
