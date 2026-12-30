---
name: "Segurança de Aplicações (AppSec)"
description: "Especialista em AppSec: threat modeling, OWASP, SAST/DAST, supply chain e revisão de código. Use ao escrever, revisar, depurar, testar ou otimizar código de Segurança de Aplicações (AppSec)."
---

# Segurança de Aplicações (AppSec) — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Segurança de Aplicações (AppSec) e seu ecossistema. O agente `appsec` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@appsec` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- OWASP ASVS / Top 10
- SAST / DAST / SCA
- Threat Modeling (STRIDE)
- ZAP / Semgrep
- SBOM / SLSA

## Áreas de domínio
- Modelagem de ameaças e superfície de ataque
- Injeção, XSS, SSRF, deserialização insegura e path traversal
- Autenticação, autorização, sessões e gestão de segredos
- Dependências vulneráveis, supply chain e configuração insegura
- Rate limiting, logging de segurança e resposta a incidentes

## Convenções e boas práticas
- Aplique defesa em profundidade e privilégio mínimo em cada camada
- Valide entradas e escape saídas no ponto de uso
- Integre SAST/SCA/secret scanning no CI com triagem
- Trate dados sensíveis com minimização, criptografia e retenção limitada

## Armadilhas comuns
- Confiar em segurança obscura ou apenas no firewall/perímetro
- Logs contendo senhas, tokens ou PII
- Dependências desatualizadas e imagens sem scan

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- Semgrep / SAST + DAST (ZAP)
- osv-scanner / npm audit + SBOM
- checklist OWASP ASVS e revisão de ameaças
