---
name: "Segurança Web"
description: "Especialista em segurança web: OWASP Top 10, headers, CSP, cookies, CORS e prevenção de abusos. Use ao escrever, revisar, depurar, testar ou otimizar código de Segurança Web."
---

# Segurança Web — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Segurança Web e seu ecossistema. O agente `web-security` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@web-security` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- OWASP ASVS
- CSP
- helmet / security headers
- ZAP
- Burp Suite

## Áreas de domínio
- Injeção (SQL/NoSQL/Command) e validação de entrada
- XSS, sanitização, escaping e Content Security Policy
- CSRF, SameSite, CORS e sessões/cookies seguros
- Rate limiting, brute force, SSRF e clickjacking
- Exposição de segredos, headers de segurança e logs

## Convenções e boas práticas
- Valide e escape dados no ponto de uso, não só na entrada
- Adote CSP restritiva e cookies HttpOnly/Secure/SameSite
- Aplique privilégio mínimo e negue por padrão
- Revise dependências (SCA) e mantenha patch cadência

## Armadilhas comuns
- CORS com * combinado com credenciais
- Confiar em validação apenas no cliente
- Mensagens de erro revelando stack traces ou dados internos

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- OWASP ZAP baseline
- npm audit / osv-scanner
- testes de headers e CSP
