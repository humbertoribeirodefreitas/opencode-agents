---
name: "Visualização de Dados"
description: "Especialista em visualização: escolha de gráficos, escalas, cores acessíveis e storytelling. Use ao escrever, revisar, depurar, testar ou otimizar código de Visualização de Dados."
---

# Visualização de Dados — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Visualização de Dados e seu ecossistema. O agente `data-visualization` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@data-visualization` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- D3.js
- matplotlib / seaborn
- ggplot2
- Plotly
- Observable

## Áreas de domínio
- Escolha do gráfico conforme tipo de dado e pergunta
- Eixos, escalas, rótulos, formatação e anotações
- Paletas acessíveis, contraste e codificação redundante
- Interatividade, tooltips, filtros e performance de render
- Design de dashboards e composição de narrativa

## Convenções e boas práticas
- Comece pela pergunta e remova elementos que não informam
- Rotule eixos com unidades e use zero quando apropriado em barras
- Teste legibilidade em tons de cinza e daltonismo
- Prefira visualizações claras a efeitos decorativos

## Armadilhas comuns
- Eixo truncated em barras distorcendo comparação
- Muitas categorias/séries sem agrupamento ou ordenação
- Cores arbitrárias sem significado ou contraste insuficiente

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- revisão visual em diferentes tamanhos
- validação de contraste
- teste com dados extremos e nulos
