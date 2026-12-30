---
name: "Docker"
description: "Especialista em Docker: imagens multilayer, Compose, segurança, cache de build e runtime. Use ao escrever, revisar, depurar, testar ou otimizar código de Docker."
---

# Docker — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Docker e seu ecossistema. O agente `docker` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@docker` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Docker Engine
- Docker Compose
- BuildKit
- Hadolint
- Trivy

## Áreas de domínio
- Dockerfile eficiente, multi-stage e cache de layers
- Compose: serviços, redes, volumes, healthcheck e profiles
- Segurança: usuário não-root, imagem distroless, segredos e scan
- Runtime: limites de CPU/memória, logs e graceful shutdown
- Buildx, multi-arch e práticas de reproduzibilidade

## Convenções e boas práticas
- Pinne versões de imagem/base e use multi-stage para reduzir superfície
- Execute processo principal como PID 1 recebendo SIGTERM (exec/ENTRYPOINT)
- Nunca embute credenciais em layers ou variáveis de build
- Defina HEALTHCHECK e limites de recursos

## Armadilhas comuns
- COPY . . antes de instalar dependências anulando cache
- Rodar como root ou instalar pacotes desnecessários na imagem final
- Montar socket do Docker em containers sem necessidade

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- docker build --pull
- hadolint Dockerfile
- trivy image <tag> && docker compose config
