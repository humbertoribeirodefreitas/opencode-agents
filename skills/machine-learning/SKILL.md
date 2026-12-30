---
name: "Machine Learning"
description: "Especialista em ML: features, validação, treino, avaliação, sobreajuste e deploy de modelos. Use ao escrever, revisar, depurar, testar ou otimizar código de Machine Learning."
---

# Machine Learning — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Machine Learning e seu ecossistema. O agente `machine-learning` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@machine-learning` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Python
- scikit-learn
- pandas / Polars
- PyTorch / XGBoost
- MLflow

## Áreas de domínio
- Split temporal/estratificado e prevenção de data leakage
- Engenharia de features, encoding, escalonamento e pipelines
- Seleção de modelos, métricas (AUC, F1, RMSE) e calibragem
- Validação cruzada, hiperparâmetros e interpretabilidade (SHAP)
- Serving, monitoramento de drift e reprodutibilidade

## Convenções e boas práticas
- Encapsule pré-processamento e modelo em um único Pipeline
- Fixe sementes, registre versões de dados/parâmetros e métricas
- Compare sempre contra baseline simples antes de complexificar
- Avalie com split que reflita o uso real em produção

## Armadilhas comuns
- Data leakage: fit de scaler/encoder antes do split
- Otimizar métrica desalinhada ao objetivo de negócio
- Treinar sem estratificação em classes desbalanceadas

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de pipeline e contrato de features
- metricas em conjunto de validação separado
- MLflow / DVC para rastreabilidade
