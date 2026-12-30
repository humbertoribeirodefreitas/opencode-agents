---
name: "Autenticação e OAuth2"
description: "Especialista em autenticação: OAuth2/OIDC, JWT, sessões, MFA, RBAC/ABAC e gestão de segredos. Use ao escrever, revisar, depurar, testar ou otimizar código de Autenticação e OAuth2."
---

# Autenticação e OAuth2 — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Autenticação e OAuth2 e seu ecossistema. O agente `auth-oauth2` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@auth-oauth2` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- OAuth 2.1 / OIDC
- JWT / JWE
- Passkeys / WebAuthn
- PKCE
- Keycloak / Auth0

## Áreas de domínio
- Fluxos Authorization Code + PKCE, client credentials e device flow
- Tokens: access/refresh, rotação, expiração e revogação
- Validação de JWT (iss, aud, alg, exp) e JWKS
- Sessões, cookies SameSite, CSRF e logout
- Autorização RBAC/ABAC, least privilege e auditoria

## Convenções e boas práticas
- Nunca aceite alg=none ou chaves vindas do token
- Use PKCE em clientes públicos e armazene tokens com segurança
- Separe autenticação de autorização e verifique permissões no servidor
- Registre eventos de login/falha sem vazar credenciais

## Armadilhas comuns
- Confiar em decoded JWT sem verificar assinatura e claims
- Refresh tokens sem rotação ou revogação
- Guardar segredos/Session IDs em localStorage vulnerável a XSS

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes de fluxo OAuth e expiração
- validação de JWKS e claims
- revisão OWASP Authentication Cheat Sheet
