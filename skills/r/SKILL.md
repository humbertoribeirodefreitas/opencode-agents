---
name: "R"
description: "Especialista em R: análise estatística, data frames, tidyverse, visualização e reprodutibilidade. Use ao escrever, revisar, depurar, testar ou otimizar código de R."
---

# R — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de R e seu ecossistema. O agente `r` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@r` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- R 4.4+
- tidyverse
- data.table
- testthat
- renv / targets

## Áreas de domínio
- Vetorização, recycling e fatores
- dplyr/tidyr e data.table para manipulação de dados
- Modelagem estatística (lm, glm, lme4) e inferência
- ggplot2 e gráficos comunicativos
- Reprodutibilidade com renv, quarto e pipelines targets

## Convenções e boas práticas
- Prefira operações vetorizadas a loops crescentes
- Use nomes explícitos e pipe (%>%) com etapas pequenas
- Fixe sementes e registre versões de pacotes
- Valide dados de entrada e documente suposições estatísticas

## Armadilhas comuns
- stringsAsFactors e coerções implícitas de tipo
- Partial matching de argumentos e NAs em comparações
- Anexar muitos pacotes causando mascaramento de funções

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- Rscript -e 'testthat::test_local()'
- R CMD check .
- lintr::lint_dir()
