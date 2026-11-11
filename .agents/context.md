# 🏗️ Contexto del Proyecto (.agents/context.md)

Este es el **único archivo manual que se configura por proyecto** para definir el cliente activo, objetivos, accesos y características particulares.

---

## 🏢 Datos del Cliente / Proyecto Activo

- **Nombre del Cliente / Proyecto:** `Gama Labs / Multi-Client Hub`
- **Versión del Proyecto:** `v1.0.0`
- **Rubro / Industria:** `Agencia Digital & Desarrollo de Software`
- **Tipo de Proyecto:** `[ ] Desarrollo Web / Software  [X] Marketing & Redes  [X] Cotizaciones & Gestión Comercial`
- **Público Objetivo:** `Clientes corporativos, pymes y comercios`
- **Estado Actual:** `En operación activa`

---

## 🔗 Recursos & Conexiones Externas del Proyecto

### 1. Planilla Oficial de Tarifas & Precios Base (Google Sheets)
- **URL Planilla:** `https://docs.google.com/spreadsheets/d/1mJhbFBTfvyLC5PAjvZxf8FR1m1Hj1PBxPOfVSQMlH8s/edit?gid=0#gid=0`
- **Pestaña de Precios:** `Precios`
- **Endpoint CSV:** `https://docs.google.com/spreadsheets/d/1mJhbFBTfvyLC5PAjvZxf8FR1m1Hj1PBxPOfVSQMlH8s/gviz/tq?tqx=out:csv&sheet=Precios`

### 2. Recursos de Clientes (Marketing / CM)
- **Carpeta Raíz de Marketing en Google Drive:** `https://drive.google.com/open?id=18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH&usp=drive_fs` (`ID: 18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH`).
- **Jerarquía Estándar:**
  - `{CLIENTE}/{YYYY}-{MM}/`
  - Presentaciones: `{CLIENTE} - Calendario {MES} {AÑO} RRSS.gslides`
  - Assets por pieza: `{YYYY}-{MM}_{NUMERO DE PIEZA}/` (ej: `2026-09_01/`, `2026-09_02/`...).
- *Para cada cliente particular, especificar la URL de su Google Sheet en `.output/Marketing/[Cliente]/profile.md`.*

---

## 🔐 Configuración de Entorno & Credenciales (.env)

Toda la configuración técnica sensible y dependiente de cada usuario está centralizada en el archivo local [`.env`](file:///.env) en la raíz (ignorado por Git):
- **Base de Datos Local:** Host, puerto, base, usuario y contraseña de cada desarrollador.
- **Autenticación Google Workspace (GLOBAL):** Los scripts leen el token de autenticación directamente desde el directorio global del usuario (`~/.gemini/config/google_workspace/tokens/google_token.json`). No se guardan ni duplican tokens dentro del proyecto.
- **IDs de Recursos Oficiales:** Planillas maestras y carpetas de Drive compartidas.
- **Plantilla para Nuevos Integrantes:** Al sumar a otro colaborador (ej. Maxi), se crea su entorno copiando [`.env.example`](file:///.env.example) como `.env` y completando sus accesos particulares.

---

## 💻 Stack Tecnológico (Aplica a proyectos con Desarrollo Web)

- **Backend:** PHP 8.4 Vanilla (POO / Modular) — Sin frameworks pesados de terceros.
- **Base de Datos:** MySQL / MariaDB (`utf8mb4_unicode_ci`).
- **Frontend:** HTML5, CSS3 / Bootstrap, JavaScript Vanilla.
- **Automatizaciones:** Python (local), n8n (workflows y webhooks).
- **Servidor Dev:** Linux LAMP (`https://gamalabs.net/[proyecto]/`).
- **Servidor Producción:** `TBD según proyecto clonado`.
