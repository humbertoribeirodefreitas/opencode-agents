---
name: "Observabilidade"
description: "Especialista em observabilidade: logs, métricas, traces, SLOs, alertas e diagnóstico. Use ao escrever, revisar, depurar, testar ou otimizar código de Observabilidade."
---

# Observabilidade — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Observabilidade e seu ecossistema. O agente `observability` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@observability` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- OpenTelemetry
- Prometheus / Grafana
- Loki / ELK
- Jaeger / Tempo
- SLO / Error Budget

## Áreas de domínio
- Três sinais: structured logs, métricas (RED/USE) e distributed tracing
- Correlation IDs, contexto propagado e cardinalidade de labels
- SLOs, SLIs, error budgets e alertas acionáveis
- Dashboards, runbooks e investigação de incidentes
- Sampling, retenção, custo e instrumentação automática

## Convenções e boas práticas
- Logs estruturados com nível, contexto e sem PII/segredos
- Alertar sobre sintomas visíveis ao usuário (SLO burn rate), não ruído
- Propague trace/span IDs entre serviços e filas
- Documente runbooks para cada alerta de página

## Armadilhas comuns
- Labels de alta cardinalidade saturando o Prometheus
- Métricas sem unidade/nome claro ou logs sem correlação
- Alertas sem owner nem ação definida

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- consulta PromQL / trace ponta a ponta
- teste de alerta e runbook
- auditoria de cardinalidade e retenção
