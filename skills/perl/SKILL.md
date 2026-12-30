---
name: "Perl"
description: "Especialista em Perl: regex, texto, CPAN, scripts de sistema e legibilidade. Use ao escrever, revisar, depurar, testar ou otimizar código de Perl."
---

# Perl — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Perl e seu ecossistema. O agente `perl` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@perl` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Perl 5.38+
- cpanm / carton
- Test::More
- Perl::Critic
- Moose / Moo

## Áreas de domínio
- Expressões regulares, capturas e modifiers
- Escalares, arrays, hashes e referências
- Contexto de lista vs escalar e $_
- Módulos CPAN, metadados e empacotamento
- Automação de texto, log parsing e CLI

## Convenções e boas práticas
- Use use strict; use warnings; e declare my em todas as variáveis
- Prefira regex legíveis com /x e comentários
- Teste com Test::More e cione dependências em cpanfile
- Evite one-liners crípticos em código de manutenção

## Armadilhas comuns
- Contexto implícito de lista/escalar alterando resultados
- Modificação de $_ ou de argumentos via @_
- Dependências não pinadas e compatibilidade de versão

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- prove -lr t
- perl -c <arquivo>
- perlcritic .
