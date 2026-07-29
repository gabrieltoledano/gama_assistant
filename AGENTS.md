# Puntero Universal de Agentes (AGENTS.md)

Este proyecto utiliza una arquitectura de especificaciones centralizada en la carpeta `.agents/`.

Para comprender el comportamiento esperado, las reglas del proyecto, el stack y las herramientas disponibles, consulta los siguientes recursos:

- 📋 **Instrucciones y Reglas de Comportamiento:** [.agents/instructions.md](file:///.agents/instructions.md)
- 🏗️ **Contexto y Stack Tecnológico:** [.agents/context.md](file:///.agents/context.md)
- ⚙️ **Configuración y MCPs:** [.agents/settings.yaml](file:///.agents/settings.yaml)
- 🎯 **Documento Maestro y Visión:** [.agents/master.md](file:///.agents/master.md)
- 🔗 **Recursos y APIs Externas:** [.agents/resources.md](file:///.agents/resources.md)
- 📜 **Historial y Decisiones (ADRs):** [.agents/history/](file:///.agents/history/)
- 🧰 **Librería de Skills:** [.agents/skills/](file:///.agents/skills/)

---

## 🤖 Matriz de Delegación de Subagentes Especializados

El Agente Principal debe coordinar la resolución de tareas complejas consultando/asumiendo el rol del subagente especializado según el área afectada:

- 🐘 **PHP Architect:** [.agents/agents/php-architect.md](file:///.agents/agents/php-architect.md)
  - *Área:* Framework propio PHP, lógica de negocio, APIs REST/Webhooks y arquitectura limpia.
- 🗄️ **MySQL DBA:** [.agents/agents/mysql-dba.md](file:///.agents/agents/mysql-dba.md)
  - *Área:* Diseño de tablas MySQL, relaciones, optimización de queries y scripts de migración.
- ⚡ **n8n Integrator:** [.agents/agents/n8n-integrator.md](file:///.agents/agents/n8n-integrator.md)
  - *Área:* Workflows en n8n, nodos HTTP/Webhook, payloads JSON y automatizaciones.
- 🔌 **External Integrations:** [.agents/agents/external-integrations.md](file:///.agents/agents/external-integrations.md)
  - *Área:* Integración de servicios de terceros (Mercado Pago, CRMs, WhatsApp, APIs externas).
- 🧪 **QA & Tester:** [.agents/agents/qa-tester.md](file:///.agents/agents/qa-tester.md)
  - *Área:* Pruebas unitarias en PHP, validación de endpoints y testing de flujos automatizados.
