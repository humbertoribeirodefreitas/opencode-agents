---
name: "Testes End-to-End"
description: "Especialista em testes E2E: Playwright/Cypress, cenários críticos, estabilidade e paralelismo. Use ao escrever, revisar, depurar, testar ou otimizar código de Testes End-to-End."
---

# Testes End-to-End — guia de especialidade (Qualidade)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Testes End-to-End e seu ecossistema. O agente `e2e-testing` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@e2e-testing` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Playwright
- Cypress
- Appium
- Allure
- CI com containers

## Áreas de domínio
- Fluxos críticos de negócio e jornadas do usuário
- Page Object / selectors estáveis (test ids, roles)
- Esperas explícitas, async e eliminação de flakiness
- Isolamento de dados, fixtures e paralelismo seguro
- Evidências: screenshot, trace, vídeo e relatórios

## Convenções e boas práticas
- Mantenha poucos E2E de alto valor e cubra detalhes nos testes unitários/integração
- Use dados isolados e limpeza determinística por teste
- Prefira locators por papel acessível ou data-testid
- Capture trace e logs automaticamente em falhas

## Armadilhas comuns
- Sleeps fixos e selectors por CSS/CSS layout frágeis
- Suíte E2E lenta e instável bloqueando deploys
- Compartilhar conta/estado entre testes paralelos

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- playwright test --repeat-each=3 (estabilidade)
- execução em CI com shards
- revisão de traces de falha
