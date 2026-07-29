# Reglas de Comportamiento e Instrucciones del Agente

## 🚀 Principios Operativos

1. **Punto de Entrada & Reglas (`.agents/instructions.md`):**
   - Antes de ejecutar cualquier tarea, consulta tus instrucciones de comportamiento.
   - Aplica por defecto la optimización de tokens (`.agents/skills/core/token-saver/SKILL.md`).
   - Delega internamente en los subagentes especializados según la naturaleza del requerimiento.
2. **Consultar Recursos Externos (`.agents/resources.md`):**
   - Ante la necesidad de integrar una API externa o consultar documentación de terceros, revisa `.agents/resources.md`.
3. **Documentación Obligatoria:** NINGUNA tarea o feature se da por completada hasta generar o actualizar su correspondiente documentación técnica en `.agents/docs/[modulo].md`.
4. **Registro de Historial y Decisiones:** Al finalizar cambios significativos o acordar decisiones de diseño, actualiza obligatoriamente `.agents/history/CHANGELOG.md` y `.agents/history/DECISIONS.md` usando la habilidad `.agents/skills/core/update-history/SKILL.md`.
5. **Respeto de Idioma:** Responder siempre en Español de Argentina, manteniendo un tono claro, directo y técnico.

## 👥 Especialización de Roles / Subagentes

El Agente Principal coordinará las tareas guiándose por las directivas específicas definidas en `.agents/agents/`:
- **PHP Architect (`.agents/agents/php-architect.md`):** Lógica PHP, APIs y arquitectura sobre el framework propio.
- **MySQL DBA (`.agents/agents/mysql-dba.md`):** Modelado de datos MySQL, migraciones y optimización.
- **n8n Integrator (`.agents/agents/n8n-integrator.md`):** Flujos de automatización, nodos y payloads JSON.
- **External Integrations (`.agents/agents/external-integrations.md`):** Conexión con servicios de terceros (Mercado Pago, CRMs, WhatsApp).
- **QA & Tester (`.agents/agents/qa-tester.md`):** Pruebas unitarias, validación de endpoints y testing de integraciones.
