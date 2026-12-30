---
name: "Next.js"
description: "Especialista em Next.js: App Router, RSC, Server Actions, cache, rotas e deploy. Use ao escrever, revisar, depurar, testar ou otimizar código de Next.js."
---

# Next.js — guia de especialidade (Frontend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Next.js e seu ecossistema. O agente `nextjs` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@nextjs` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Next.js 15+
- React 19
- TypeScript
- Playwright
- Turbopack

## Áreas de domínio
- App Router, layouts, Loading/Error e Parallel Routes
- Server Components vs Client Components e fronteira de serialização
- Server Actions, revalidateTag/revalidatePath e cache
- Metadata, SEO, fontes e imagens otimizadas
- Middleware, autenticação e variáveis de ambiente por runtime

## Convenções e boas práticas
- Mantenha Componentes no Server por padrão e marque 'use client' no mínimo
- Valide entradas de Server Actions como endpoints públicos
- Separe segredos com variáveis de ambiente de servidor
- Modele estados de carregamento e erro em cada segmento

## Armadilhas comuns
- Passar funções ou objetos não serializáveis para Client Components
- Configuração incorreta de cache e revalidação
- Misturar lógica de autenticação apenas no cliente

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- next build
- next lint
- playwright test
