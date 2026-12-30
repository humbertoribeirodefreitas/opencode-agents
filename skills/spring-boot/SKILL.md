---
name: "Spring Boot"
description: "Especialista em Spring Boot: DI, Spring MVC/WebFlux, JPA, transações, config e actuator. Use ao escrever, revisar, depurar, testar ou otimizar código de Spring Boot."
---

# Spring Boot — guia de especialidade (Backend)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Spring Boot e seu ecossistema. O agente `spring-boot` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@spring-boot` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- Spring Boot 3.x
- Java 21
- Spring Data JPA
- JUnit 5 / MockMvc
- Maven / Gradle

## Áreas de domínio
- Beans, scopes, profiles e @ConfigurationProperties
- Spring MVC/WebFlux, validação Bean Validation e exception handler
- JPA/Hibernate: entidades, fetch, transações e migrations (Flyway)
- Security, OAuth2 Resource Server e method security
- Actuator, health checks, metrics e config externa

## Convenções e boas práticas
- Prefira constructor injection e imutabilidade
- Delimite transações na camada de serviço e entenda @Transactional
- Use Flyway/Liquibase para evoluir schema
- Externalize config e segredos sem commitar propriedades sensíveis

## Armadilhas comuns
- LazyInitializationException e N+1 em relations JPA
- @Transactional em métodos privados ou chamadas internas
- Expor actuator sem autenticação ou restrição de rede

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- ./mvnw test ou ./gradlew test
- ./gradlew bootJar
- spring-boot:run + /actuator/health
