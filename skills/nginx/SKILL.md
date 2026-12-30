---
name: "Nginx"
description: "Especialista em Nginx: reverse proxy, TLS, cache, load balancing, rate limit e ajustes. Use ao escrever, revisar, depurar, testar ou otimizar código de Nginx."
---

# Nginx — guia de especialidade (Infra)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Nginx e seu ecossistema. O agente `nginx` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@nginx` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Nginx / OpenResty
- nginx -t
- certbot / ACME
- curl / wrk
- Prometheus nginx-exporter

## Áreas de domínio
- server/location, proxy_pass, headers e upstream
- TLS/SSL, HTTP/2, HSTS, OCSP e renovação de certificados
- Cache HTTP, gzip/brotli, sendfile e static files
- Rate limiting, limit_conn, real_ip e security headers
- Logs, status stub e troubleshooting de erros 502/504

## Convenções e boas práticas
- Teste sempre com nginx -t antes de reload
- Defina proxy timeouts, body size e headers de cliente
- Separe configurações por site e use includes versionados
- Monitore upstream e latência com logs estruturados

## Armadilhas comuns
- Herança inesperada de diretivas entre location blocks
- proxy_pass com/sem barra final alterando URI
- Caches agressivos aplicados a conteúdo dinâmico

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- nginx -t
- curl -I / TLS check (ssllabs)
- wrk / k6 + nginx-status
