---
name: "Criptografia Aplicada"
description: "Especialista em criptografia aplicada: algoritmos modernos, TLS, hashing, KMS, assinatura e gestão de chaves. Use ao escrever, revisar, depurar, testar ou otimizar código de Criptografia Aplicada."
---

# Criptografia Aplicada — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Criptografia Aplicada e seu ecossistema. O agente `cryptography` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@cryptography` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- AES-GCM / ChaCha20
- Argon2id / scrypt
- Ed25519 / ECDSA
- TLS 1.3
- KMS / HSM / Tink

## Áreas de domínio
- Criptografia simétrica autenticada (AEAD) vs modo ECB/CBC
- Hashing de senhas com salt e KDF lento (Argon2id)
- Assinatura digital, MAC, nonce/IV único e replay protection
- TLS 1.3, certificate pinning e gestão de certificados
- Rotação, armazenamento e destruição de chaves (KMS/HSM)

## Convenções e boas práticas
- Use bibliotecas maduras e APIs de alto nível, nunca criptografia própria
- Garanta nonce/IV único por chave e autentique todo ciphertext
- Armazene segredos em KMS/cofre e rotacione com janela de compatibilidade
- Documente algoritmo, modo, tamanho de chave e política de rotação

## Armadilhas comuns
- Reutilizar nonce com AES-GCM (catastrófico)
- SHA-256 sem salt para senhas ou MD5/SHA-1
- Chaves ou IVs hardcoded no código/fonte

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- testes vetoriais conhecidos (NIST/RFC)
- revisão de uso de nonce e KDF
- scan de segredos e auditoria TLS (testssl.sh)
