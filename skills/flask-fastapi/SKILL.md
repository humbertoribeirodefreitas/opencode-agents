---
name: "Flask e FastAPI"
description: "Especialista em Flask/FastAPI: Pydantic, DI, async, OpenAPI e estrutura de microsserviços Python. Use ao escrever, revisar, depurar, testar ou otimizar código de Flask e FastAPI."
---

# Flask e FastAPI — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Flask e FastAPI e seu ecossistema. O agente `flask-fastapi` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@flask-fastapi` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- FastAPI 0.115+ / Flask 3
- Pydantic v2
- SQLAlchemy 2
- pytest / httpx
- uvicorn / gunicorn

## Áreas de domínio
- Dependency injection, lifespan e gestão de sessão/transação
- Pydantic v2: validação, coercion, schemas e serialization
- Async endpoints vs sync e bloqueio de I/O
- Geração de OpenAPI, versionamento e documentação
- Tratamento de exceções, middleware e CORS

## Convenções e boas práticas
- Separe routers, services e repositórios para testabilidade
- Valide entradas e saídas com modelos Pydantic explícitos
- Use lifespan para inicializar/fechar recursos
- Defina respostas de erro padronizadas

## Armadilhas comuns
- Chamar I/O bloqueante em endpoints async sem threadpool
- Sessão de banco compartilhada entre requisições
- Expor detalhes internos em mensagens de validação

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- pytest -q
- ruff check .
- uvicorn app.main:app --reload (smoke)
