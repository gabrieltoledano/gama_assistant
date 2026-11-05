# 💡 Registro de Decisiones de Arquitectura e Ideas (DECISIONS.md)

Este archivo documenta las decisiones técnicas (ADR - Architecture Decision Records), justificaciones de diseño e ideas que fueron propuestas, aprobadas o descartadas.

---

## 📋 Lista de Decisiones (ADR)

### ADR-005: Eliminación de Calendarios Locales .md y Google Sheets como Única Fuente de la Verdad Inmutable
- **Fecha:** 2026-10-03
- **Estado:** ✅ Aprobado (Palabra Santa)
- **Contexto:** La sincronización masiva y los archivos `.md` de calendarios locales provocaban sobreescrituras no deseadas de celdas modificadas directamente en Google Sheets por el usuario (como links cargados, observaciones o estados de diseño ya en 'Realizado').
- **Decisión:**
  - **Eliminación total:** Se eliminan y prohíben definitivamente los archivos `.md` de calendarios locales de redes sociales.
  - **Gobernanza absoluta:** El Google Sheet de cada cliente es la única e inmutable fuente de la verdad operativa.
  - **Edición quirúrgica celda por celda:** Toda actualización, corrección o ajuste solicitado por el usuario debe realizarse **exclusivamente sobre las celdas que competen al pedido** (ej: celda puntual G6), prohibiendo de forma terminante cualquier borrado masivo (`worksheet.clear()`) o sobreescritura de columnas no solicitadas.

### ADR-004: Inclusión de Columna P (Observaciones) y Estado "Rechequear" en Calendarios Editoriales
- **Fecha:** 2026-09-24
- **Estado:** ✅ Aprobado
- **Contexto:** Al recibir feedback de clientes o realizar modificaciones sobre piezas ya planificadas/chequeadas, se necesita un registro explícito de qué cambió (historial por fila) y un estado intermedio que alerte al equipo que una pieza previamente chequeada requiere nueva revisión.
- **Decisión:** 
  - Ampliar el estándar de la grilla de 15 a 16 columnas agregando la Columna P (`Observaciones`).
  - Incorporar el valor `Rechequear` en el selector desplegable de la columna L (`Estado`).
  - Mantener en el `.md` local y en el Google Sheet un registro claro de tracking para cambios y reemplazos de piezas.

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
