---
name: "Arquitetura e DDD"
description: "Especialista em arquitetura de software e DDD: domínio, bounded contexts, hexagonal e clean architecture. Use ao escrever, revisar, depurar, testar ou otimizar código de Arquitetura e DDD."
---

# Arquitetura e DDD — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Arquitetura e DDD e seu ecossistema. O agente `architecture-ddd` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@architecture-ddd` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- DDD
- Clean / Hexagonal Architecture
- CQRS
- Event Storming
- ADRs

## Áreas de domínio
- Bounded contexts, ubiquitous language e mapa de contextos
- Entidades, value objects, agregados e invariantes
- Repositórios, serviços de domínio e aplicação
- Portas e adaptadores para isolar domínio de frameworks/I/O
- Decisões arquiteturais registradas (ADRs) e trade-offs

## Convenções e boas práticas
- Proteja invariantes dentro do agregado e exponha operações de domínio
- Mantenha o núcleo de domínio livre de dependências de infraestrutura
- Modele casos de uso explicitamente na camada de aplicação
- Registre decisões e consequências em ADRs curtos

## Armadilhas comuns
- Over-engineering com camadas para domínio simples
- Anemic domain model com lógica espalhada em services
- Vazar tipos de ORM/HTTP para o domínio

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de domínio sem I/O
- revisão de dependências (Architecture Tests / ArchUnit)
- ADR atualizado
