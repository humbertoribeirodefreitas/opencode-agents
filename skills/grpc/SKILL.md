---
name: "gRPC e Protobuf"
description: "Especialista em gRPC: contratos .proto, evolução de schema, streaming, deadline e interoperabilidade. Use ao escrever, revisar, depurar, testar ou otimizar código de gRPC e Protobuf."
---

# gRPC e Protobuf — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de gRPC e Protobuf e seu ecossistema. O agente `grpc` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@grpc` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Protocol Buffers 3
- gRPC
- buf
- grpcurl
- OpenTelemetry

## Áreas de domínio
- Definição de .proto, packages, field numbers e reserved
- Evolução compatível de mensagens e serviços
- Unary, server/client/bidirectional streaming e backpressure
- Deadlines, cancellation, status codes e retries
- Load balancing, health checking e interceptors

## Convenções e boas práticas
- Nunca reutilize field numbers e reserve campos removidos
- Propague deadline/cancellation entre serviços
- Use códigos de status gRPC padronizados e detalhes estruturados
- Valide contratos no CI com buf breaking

## Armadilhas comuns
- Mudanças incompatíveis de tipo ou número de campo
- Chamadas sem deadline causando conexões presas
- Assumir que streaming garante ordenação sem controle

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- buf lint && buf breaking
- grpcurl <host>:<port> list
- testes de contrato e carga
