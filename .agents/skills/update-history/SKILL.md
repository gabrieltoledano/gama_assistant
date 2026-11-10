---
name: update-history
description: Procedimiento para registrar automáticamente eventos en CHANGELOG.md y decisiones de arquitectura en DECISIONS.md dentro de .output/History/.
---

# Skill: Update History (Registro de Eventos y Decisiones)

## Objetivo
Garantizar que toda decisión relevante, avance significativo o evento de desarrollo quede formalmente documentado en la carpeta `.output/History/`.

## Instrucciones de Procedimiento

### 1. Registro de Eventos e Hitos (`.output/History/CHANGELOG.md`)
Al finalizar una sesión de trabajo o completar una característica:
1. Abrir [.output/History/CHANGELOG.md](file:///.output/History/CHANGELOG.md).
2. Agregar un bloque bajo la fecha actual `[YYYY-MM-DD] - Nombre del Evento`.
3. Resumir brevemente las acciones principales ejecutadas.

### 2. Registro de Decisiones e Ideas (`.output/History/DECISIONS.md`)
Cuando se tome una decisión de diseño (librerías, arquitectura, refactorización o ideas descartadas):
1. Abrir [.output/History/DECISIONS.md](file:///.output/History/DECISIONS.md).
2. Crear un nuevo bloque `ADR-XXX: Título de la decisión`.
3. Especificar:
   - **Estado:** ✅ Aprobado / ❌ Descartado / ⏳ En Propuesta
   - **Contexto:** Por qué surgió la necesidad.
   - **Decisión y Justificación:** Qué se decidió y por qué.
