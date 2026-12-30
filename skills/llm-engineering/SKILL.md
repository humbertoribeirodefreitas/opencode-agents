---
name: "Engenharia de LLM e Agentes"
description: "Especialista em aplicações com LLMs: prompts, RAG, tool calling, avaliação, custo e segurança. Use ao escrever, revisar, depurar, testar ou otimizar código de Engenharia de LLM e Agentes."
---

# Engenharia de LLM e Agentes — guia de especialidade (Dados)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Engenharia de LLM e Agentes e seu ecossistema. O agente `llm-engineering` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@llm-engineering` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- LLM APIs
- RAG / Embeddings
- Vector DB
- LangGraph / SDKs
- Evals

## Áreas de domínio
- Design de prompts, structured output e schema validation
- RAG: chunking, retrieval, reranking e citações
- Tool calling, orquestração de agentes e limites de passos
- Avaliação automatizada (evals), golden sets e regressão
- Segurança: prompt injection, PII, custo, latência e cache

## Convenções e boas práticas
- Trate saídas de modelo como dados não confiáveis e valide com schemas
- Separe instruções de dados e minimize privilégios de ferramentas
- Meça qualidade e custo com evals antes de mudar prompt/modelo
- Defina fallback, timeout e orçamento por requisição

## Armadilhas comuns
- Prompt injection via conteúdo recuperado ou entrada do usuário
- Confiar em JSON gerado sem validação e retry
- Custo/latência não controlados por loops de agente

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- evals automatizados com casos golden
- testes de prompt injection
- monitoramento de tokens, latência e taxa de erro
