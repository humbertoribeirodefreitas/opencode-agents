---
name: "Desenvolvimento de Jogos"
description: "Especialista em jogos: game loop, física, ECS, renderização 2D/3D, input e otimização. Use ao escrever, revisar, depurar, testar ou otimizar código de Desenvolvimento de Jogos."
---

# Desenvolvimento de Jogos — guia de especialidade (Especialidades)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Desenvolvimento de Jogos e seu ecossistema. O agente `game-development` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@game-development` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Unity / Godot / Unreal
- C# / GDScript / C++
- ECS
- Shader language
- Profilers

## Áreas de domínio
- Game loop com delta time fixo/variável e atualização determinística
- Arquitetura por componentes (ECS), cenas e gerenciamento de recursos
- Colisão, física, pathfinding e animação
- Pipeline de render, shaders, LOD, batching e culling
- Input, salvamento, rede e otimização de frame budget

## Convenções e boas práticas
- Separe simulação lógica de renderização para determinismo e testes
- Evite alocações por frame (object pooling) em caminhos críticos
- Perfiled GPU e CPU por frame e respeite orçamento de ms
- Versione assets e valide carregamento assíncrono

## Armadilhas comuns
- Lógica dependente de framerate sem fixed timestep
- Alocações por frame e Find() em Update causando GC spikes
- Física/compute excessivo sem culling ou LOD

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- perfil de CPU/GPU por frame
- testes de simulação determinística
- build em dispositivo-alvo com métricas de fps
