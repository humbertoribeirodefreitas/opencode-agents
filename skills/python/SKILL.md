---
name: "Python"
description: "Especialista em Python: tipagem, idiomas, async, packaging, testes e performance. Use ao escrever, revisar, depurar, testar ou otimizar código de Python."
---

# Python — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Python e seu ecossistema. O agente `python` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@python` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Python 3.12+
- pytest
- ruff
- mypy / pyright
- uv
- asyncio

## Áreas de domínio
- Tipagem estática com type hints e Protocol/ABC
- Compreensões, geradores, context managers e dataclasses
- asyncio, concorrência e GIL
- Packaging PEP 621 e ambientes reprodutíveis
- Perfis de performance (cProfile, tracemalloc)

## Convenções e boas práticas
- Prefira código idiomático e legível a traduções de outras linguagens
- Use pathlib, typing e enum em vez de strings mágicas
- Isole efeitos colaterais para facilitar testes unitários
- Declare dependências com versões mínimas e lockfile

## Armadilhas comuns
- Argumentos mutáveis como valor padrão de funções
- Importações circulares e execução de código no import
- Ignorar exceções amplas ou bloquear o event loop com I/O síncrono

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- pytest -q
- ruff check . && ruff format --check .
- mypy . ou pyright
