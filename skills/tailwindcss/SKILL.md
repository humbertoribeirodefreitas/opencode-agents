---
name: "Tailwind CSS"
description: "Especialista em Tailwind CSS: design tokens, utilitários, responsividade e organização de classes. Use ao escrever, revisar, depurar, testar ou otimizar código de Tailwind CSS."
---

# Tailwind CSS — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Tailwind CSS e seu ecossistema. O agente `tailwindcss` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@tailwindcss` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Tailwind CSS 4
- CSS variables
- Prettier / Biome
- Vite / PostCSS

## Áreas de domínio
- Configuração via @theme e tokens de design
- Variantes responsivas, de estado e arbitrárias
- Composição com @apply e componentes extraídos
- Purge/scan de conteúdo e tamanho de CSS
- Dark mode e temas dinâmicos com CSS variables

## Convenções e boas práticas
- Defina tokens semânticos em vez de valores arbitrários repetidos
- Extraia componentes quando as classes virarem padrão repetido
- Ordene classes de forma consistente com ferramenta automática
- Evite encadear dezenas de variantes condicionais inline

## Armadilhas comuns
- Classes dinâmicas montadas por concatenação que não são detectadas
- Abuso de @apply criando CSS duplicado e rígido
- Perda de legibilidade em listas longas de utilitários

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- npm run build (CSS gerado)
- prettier --check
- inspeção de bundle CSS
