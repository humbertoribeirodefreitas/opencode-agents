---
name: "PHP"
description: "Especialista em PHP moderno: tipos, Composer, PSR, arrays, PDO e testes. Use ao escrever, revisar, depurar, testar ou otimizar código de PHP."
---

# PHP — guia de especialidade (Linguagens)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de PHP e seu ecossistema. O agente `php` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@php` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- PHP 8.3+
- Composer
- PHPUnit / Pest
- PHPStan / Psalm
- PHP-CS-Fixer

## Áreas de domínio
- Type hints, union/intersection types, readonly e enums
- Namespaces, PSR-4, autoloading e Composer
- Arrays, coleções, iteradores e generators
- PDO, prepared statements e PDO exceptions
- Atributos, match expression e first-class callables

## Convenções e boas práticas
- Declare strict_types=1 e analise com PHPStan nível alto
- Injeção de dependência via construtor e interfaces PSR
- Valide entrada e escape saída (XSS/SQLi)
- Mantenha compatibilidade de versão declarada no composer.json

## Armadilhas comuns
- SQL concatenado em vez de prepared statements
- Comparações soltas (==) e coerções inesperadas
- Estado global / superglobals espalhados na lógica de domínio

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- composer test
- vendor/bin/phpstan analyse
- php -l <arquivo>
