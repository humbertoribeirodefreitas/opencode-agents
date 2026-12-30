---
name: "Django"
description: "Especialista em Django: ORM, migrations, CBVs/DRF, auth, admin e deployment. Use ao escrever, revisar, depurar, testar ou otimizar código de Django."
---

# Django — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Django e seu ecossistema. O agente `django` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@django` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Django 5.x
- Django REST Framework
- pytest-django
- Celery
- ruff

## Áreas de domínio
- Models, QuerySets, select_related/prefetch_related e índices
- Migrations seguras, zero-downtime e dados
- Views, URLs, forms, templates e validação
- DRF serializers, viewsets, permissões e paginação
- Auth, sessões, CSRF, settings por ambiente e static/media

## Convenções e boas práticas
- Evite N+1 com prefetch/select e meça queries no teste
- Separe apps por domínio e mantenha models enxutos
- Use migrate --plan e revise migrações antes de aplicar
- Configure ALLOWED_HOSTS, CSRF e SECRET_KEY por ambiente

## Armadilhas comuns
- QuerySets avaliados em loops ou templates
- Migrations que bloqueiam tabelas grandes em produção
- Lógica de negócio espalhada em views em vez de services

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- pytest
- python manage.py check
- python manage.py makemigrations --check --dry-run
