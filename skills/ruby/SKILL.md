---
name: "Ruby"
description: "Especialista em Ruby: idiomas, metaprogramação, blocos, gems e testes com RSpec/Minitest. Use ao escrever, revisar, depurar, testar ou otimizar código de Ruby."
---

# Ruby — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Ruby e seu ecossistema. O agente `ruby` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@ruby` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Ruby 3.3+
- Bundler
- RSpec / Minitest
- RuboCop
- Rack

## Áreas de domínio
- Blocos, Procs, lambdas e enumerables
- Modules, mixins, refinements e metaprogramação responsável
- Duck typing, keyword arguments e pattern matching
- Bundler, Gemfile.lock e gestão de versões
- Performance e GC (YJIT, allocations)

## Convenções e boas práticas
- Escreva código expressivo e legível, seguindo convenções da comunidade
- Prefira composição de módulos a hierarquias profundas
- Use keyword arguments explicitamente
- Isole metaprogramação em pequenas camadas testadas

## Armadilhas comuns
- instance_eval e method_missing sem necessidade
- Mutação acidental de argumentos ou constantes
- Dependências sem lockfile ou versões desatualizadas

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- bundle exec rspec ou bundle exec rake test
- bundle exec rubocop
- ruby -c <arquivo>
