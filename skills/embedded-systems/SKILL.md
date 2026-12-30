---
name: "Sistemas Embarcados"
description: "Especialista em embarcados: microcontroladores, RTOS, periféricos, interrupções e baixo consumo. Use ao escrever, revisar, depurar, testar ou otimizar código de Sistemas Embarcados."
---

# Sistemas Embarcados — guia de especialidade (Especialidades)

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de Sistemas Embarcados e seu ecossistema. O agente `embedded-systems` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@embedded-systems` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
- C / C++
- STM32 / ESP32 / ARM Cortex
- FreeRTOS / Zephyr
- PlatformIO / CMake
- JTAG / SWD / Logic Analyzer

## Áreas de domínio
- Registradores, GPIO, SPI/I2C/UART, DMA e interrupções (ISR)
- RTOS: tasks, semáforos, filas, prioridades e deadlocks
- Gestão de memória e stack em dispositivos restritos
- Baixo consumo: sleep modes, clock gating e wake-up sources
- Firmware updates (OTA/DFU), watchdog e robustez a falhas

## Convenções e boas práticas
- Mantenha ISRs curtas e use filas/flags para delegar trabalho
- Volatile para registros e barreiras de memória quando necessário
- Projete watchdog, brown-out e recovery por padrão
- Valide protocolos com osciloscópio/analisador lógico

## Armadilhas comuns
- Alocação dinâmica em runtime sem determinismo
- Race conditions entre ISR e loop principal sem proteção
- Bloqueio longo impedindo alimentação do watchdog

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
- build cross-compile + flash em placa
- testes em hardware / HIL
- medição de consumo, timing e DRAM/stack usage
