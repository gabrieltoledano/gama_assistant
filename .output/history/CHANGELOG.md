# 📜 Historial de Eventos y Registro del Proyecto (CHANGELOG.md)

Este archivo registra cronológicamente los hitos, sesiones de trabajo y eventos significativos ocurridos durante el desarrollo del proyecto asistido por IA.

---

## 🕒 Registro Cronológico

### [2026-11-05] - Creación de Base de Reporte RRSS RAPA Octubre 2026 y Reestructuración de Assets
- **Evento:** Creación de la presentación en Google Slides para el reporte mensual de redes sociales de RAPA (Octubre 2026) y reorganización de carpetas locales de assets por período.
- **Acciones:**
  - Clonada la presentación de Septiembre 2026 manteniendo el branding y pie institucional de Roig Digital.
  - Ubicación en Google Drive: alojada en la misma carpeta del período `2026-10` (`ID: 1mQxxyPgFURGI5r8bHPxdxaaoPMc5XQzE`).
  - Título oficial: `RAPA - Reporte Orgánico RRSS Octubre 2026` (`ID: 1CeIWzJtq8C45TgYIt13P1oekEcs_N5DuNuTrZiINavg`).
  - Reemplazos de texto globales iniciales aplicados (Septiembre -> Octubre y comparativas con Septiembre).
  - Creada estructura local de assets por cliente y período (`.output/Marketing/Rapa/assets/2026-09/` y `2026-10/`).
  - Actualizado [profile.md](file:///w:/gama_assistant/.output/Marketing/Rapa/profile.md) y [rrss-report/SKILL.md](file:///w:/gama_assistant/.agents/skills/rrss-report/SKILL.md).

### [2026-10-15] - Creación de Presupuesto Auting (Renovación Web & Mantenimiento)
- **Evento:** Emisión de propuesta comercial para Auting a partir de solicitud de cambios sobre sitio WordPress a medida y documento adjunto.
- **Acciones:**
  - Relevamiento de especificaciones técnicas: SEO On-Page (H1-H3), carrusel institucional de clientes, dinámicas multimedia y marcas de agua, módulo de News con enfoque en beneficios, integración de newsletter y consentimientos de cookies, y retiro/resguardo de idioma portugués.
  - Conexión y consulta de tarifas oficiales en tiempo real desde la planilla Google Sheets (multiplicador H4=9, tarifa $13.500/h).
  - Estructuración en dos partes comerciales: Proyecto cerrado de Renovación Web Integral ($380.000.- ARS) + Planes de Mantenimiento unificados (Mantenimiento Web + 4 hs a $120.000.-/mes y Mantenimiento Web + 8 hs a $160.000.-/mes, integrando soporte WordPress, seguridad, News mensuales y Newsletters).
  - Archivo actualizado y persistido en `.output/Presupuestos/2026-10-15_Auting-renovacion_web_y_mantenimiento.md`.

### [2026-10-03] - Eliminación de Calendarios Locales .md y Google Sheets como Única Fuente de la Verdad
- **Evento:** Reestructuración obligatoria de la arquitectura de calendarios de redes sociales. Eliminación definitiva de archivos `.md` locales de calendarios y adopción de Google Sheets como única fuente de la verdad inmutable, con edición exclusivamente quirúrgica celda por celda.
- **Acciones:**
  - Eliminados definitivamente los archivos Markdown locales de calendarios (`Rapa_2026_09.md` y `Rapa_2026_10.md`).
  - Reescrita la skill [content-calendar](file:///.agents/skills/content-calendar/SKILL.md) como "Palabra Santa": prohibición absoluta de borrados masivos (`clear`), prohibición de sobrescrituras completas de hojas y aplicación estricta de edición quirúrgica celda por celda.
  - Incorporada la Regla de Oro de criterio de redacción en 3 pasos para pedidos del cliente (respetar la redacción del cliente, ajuste mínimo si es necesario, o reemplazo fiel al espíritu del cliente sin inventar tecnicismos).
  - Actualizados los subagentes y skills vinculadas ([marketing.md](file:///.agents/agents/marketing.md), [marketing-qa](file:///.agents/skills/marketing-qa/SKILL.md), [google-slides](file:///.agents/skills/google-slides/SKILL.md)).
  - Creado script utilitario `.output/scripts/sheet_cell_updater.py` para lectura y modificación quirúrgica celda por celda sin riesgo de sobreescritura de datos.
  - Registrado ADR-005 en `DECISIONS.md`.

### [2026-09-24] - Actualización de Calendario Octubre 2026 (RAPA) & Estándar de 16 Columnas
- **Evento:** Devolución de cliente RAPA procesada, inclusión de tracking de cambios en Columna P (Observaciones), nuevo estado editorial "Rechequear" y sincronización a Google Sheets.
- **Acciones:**
  - Actualizado el estándar editorial a 16 columnas obligatorias incorporando Col P (`Observaciones`) para tracking y el nuevo estado editorial `Rechequear` en `.agents/skills/content-calendar/SKILL.md`.
  - Actualizado `.output/scripts/sync_to_sheets.py` para admitir 16 columnas dinámicas y validación con `Rechequear`.
  - Ajustado el calendario de Octubre 2026 ([Rapa_2026_10.md](file:///w:/gama_assistant/.output/Marketing/Rapa/Rapa_2026_10.md)) con la reposición de stock de radiadores (Pieza 01) y la incorporación del Video Reel pedagógico de Cédula Verde (Pieza 08).
  - Volcado y consolidación del Backlog acumulativo de contenidos no utilizados.
  - Sincronización exitosa con la pestaña `Cal 10-26` del Google Sheet del cliente.

### [2026-08-31] - Integración Google Slides & Presentación RAPA Septiembre 2026
- **Evento:** Configuración de permisos completos Google Workspace OAuth2 (5 TB) y generación de presentación en Google Slides para RAPA.
- **Acciones:**
  - Configurado flujo de autenticación OAuth2 para Google Slides, Drive, Sheets y Docs con persistencia en `.output/tokens/google_token.json`.
  - Generada presentación visual ejecutiva de 10 diapositivas para RAPA (Septiembre 2026) con integración de imágenes PNG desde Google Drive (`17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ`) alojada en `Mi unidad/GamaDigital/Marketing/Rapa/2026-09`.
  - Creada nueva skill estandarizada `.agents/skills/google-slides/SKILL.md` e incorporada en `.agents/instructions.md`.
  - Creado script reutilizable `.output/scripts/generate_rapa_slides.py`.

### [2026-07-28] - Estructura Base y Configuración Inicial de Gama Specs
- **Evento:** Inicialización de la arquitectura base de especificaciones `.agents/`.
- **Acciones:**
  - Creados punteros universales `AGENTS.md`, `CLAUDE.md` y `CODEX.md`.
  - Creados 5 subagentes especializados (`php-architect`, `mysql-dba`, `n8n-integrator`, `external-integrations`, `qa-tester`).
  - Creado el sistema de historial continuo `.agents/history/`.
