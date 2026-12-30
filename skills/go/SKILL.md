---
name: "Go"
description: "Especialista em Go: goroutines, channels, interfaces, errors e ferramentas padrão. Use ao escrever, revisar, depurar, testar ou otimizar código de Go."
---

# Go — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Go e seu ecossistema. O agente `go` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@go` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Go 1.23+
- go test
- golangci-lint
- go vet
- pprof

## Áreas de domínio
- Goroutines, channels, select e context.Context
- Interfaces pequenas, composição e embed
- Tratamento explícito de erros, wrapping e sentinel errors
- Concorrência segura, sync primitives e race detector
- Tooling: go modules, generics, pprof e benchmarking

## Convenções e boas práticas
- Aceite interfaces e retorne structs concretas
- Propague context e respeite cancelamento
- Prefira composição simples a hierarquias e frameworks pesados
- Escreva benchmarks e exemplos executáveis

## Armadilhas comuns
- Goroutine leaks por canais nunca fechados
- Captura de variável de loop em goroutines
- Ignorar erros ou usar panic para fluxo normal

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- go test ./...
- go vet ./...
- go test -race ./...
