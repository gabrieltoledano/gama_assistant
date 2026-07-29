---
name: token-saver
description: Optimización de consumo de contexto y lectura eficiente de archivos para el agente.
---

# Skill: Token Saver (Optimización de Contexto)

## Objetivo
Optimizar la lectura de archivos y la utilización de contexto por parte del agente para evitar el gasto innecesario de tokens.

## Instrucciones de Procedimiento
1. Utilizar búsquedas orientadas (`grep_search` / `ripgrep`) antes de leer archivos enteros.
2. Leer rangos específicos de líneas si el archivo es extenso.
3. Evitar recargar archivos que no hayan sufrido modificaciones durante la sesión.
