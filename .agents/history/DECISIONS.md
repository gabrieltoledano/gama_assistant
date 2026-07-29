# 💡 Registro de Decisiones de Arquitectura e Ideas (DECISIONS.md)

Este archivo documenta las decisiones técnicas (ADR - Architecture Decision Records), justificaciones de diseño e ideas que fueron propuestas, aprobadas o descartadas.

---

## 📋 Lista de Decisiones (ADR)

### ADR-001: Adopción del Estándar Multiagente y Estructura `.agents/`
- **Fecha:** 2026-07-28
- **Estado:** ✅ Aprobado
- **Contexto:** Se requiere un esquema de especificaciones reusable para futuros proyectos PHP + MySQL + n8n.
- **Decisión:** Utilizar `.agents/` (en plural) con punteros en la raíz (`AGENTS.md`, `CLAUDE.md`, `CODEX.md`) y habilidades en subcarpetas `SKILL.md`.

### ADR-002: Separación de Subagentes por Especialidad
- **Fecha:** 2026-07-28
- **Estado:** ✅ Aprobado
- **Contexto:** Distribuir las responsabilidades entre el Agente Principal y roles especializados.
- **Decisión:** Definir 5 subagentes (`php-architect`, `mysql-dba`, `n8n-integrator`, `external-integrations`, `qa-tester`). Se descartó un subagente de seguridad independiente (`sec-api`) por considerar la seguridad integrada nativamente en el framework PHP propio.

### ADR-003: Módulo Dedicado de Historial (`.agents/history/`)
- **Fecha:** 2026-07-28
- **Estado:** ✅ Aprobado
- **Contexto:** Registrar formalmente la evolución, ideas y decisiones tomadas en el desarrollo asistido por IA.
- **Decisión:** Crear `.agents/history/CHANGELOG.md` para eventos y `.agents/history/DECISIONS.md` para decisiones arquitectónicas.
