---
name: "Documentação Técnica"
description: "Especialista em documentação técnica: README, ADR, API docs, guias, Diataxis e clareza. Use ao escrever, revisar, depurar, testar ou otimizar código de Documentação Técnica."
---

# Documentação Técnica — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Documentação Técnica e seu ecossistema. O agente `technical-writing` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@technical-writing` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Markdown / MDX
- MkDocs / Docusaurus
- OpenAPI
- ADRs
- Diátaxis

## Áreas de domínio
- Estrutura Diátaxis: tutoriais, how-to, referência e explicação
- READMEs acionáveis com pré-requisitos, comandos e exemplos
- ADRs: contexto, decisão, alternativas e consequências
- Documentação de API com contratos, erros e exemplos reais
- Manutenção: versionação, links, snippet tests e tradução

## Convenções e boas práticas
- Escreva para o leitor resolver uma tarefa específica
- Prefira exemplos executáveis e verificáveis a descrições vagas
- Mantenha documentação junto ao código e atualize na mesma PR
- Use linguagem clara, direta e consistente em terminologia

## Armadilhas comuns
- Documentação desatualizada que contradiz o código
- Tutorial misturado com referência e explicação teórica
- Jargão sem definição ou exemplos fictícios que não compilam

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de snippets / links
- revisão por novo usuário (follow-along)
- lint Markdown e build do site de docs
