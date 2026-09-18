---
name: seo-audit
description: Procedimiento para auditar y diagnosticar el SEO técnico, indexación en Google Search Console, buenas prácticas On-Page/Off-Page y generar un plan de acción correctivo.
---

# Skill: SEO Audit (Diagnóstico y Auditoría Web)

## Objetivo
Guiar la inspección metódica de un sitio web integrando datos de **Google Search Console (API)** y análisis técnico/On-Page para identificar problemas de indexación, evaluar el cumplimiento de buenas prácticas y elaborar un plan de acción correctivo para lograr un sitio 100% *SEO Friendly*.

## 🏗️ Autenticación & Conexión Oficial a Google APIs

Las consultas a Google Search Console y servicios asociados de Google se realizan **exclusivamente por vía de API oficial** utilizando credenciales OAuth2 / cuentas de servicio disponibles:
- **Tokens de Usuario:** `.output/tokens/google_token.json` (o `.output/tokens/search_console_token.json`).
- **Client Secrets:** `.output/docs/client_secret_*.json`.
- **Alcances (*Scopes*) Requeridos:**
  ```python
  SCOPES = [
      'https://www.googleapis.com/auth/webmasters.readonly', # Lectura de sitios y métricas de Search Console
      'https://www.googleapis.com/auth/webmasters',          # Administración e inspección de Search Console
      'https://www.googleapis.com/auth/drive.readonly'       # Acceso a assets/documentación complementaria si aplica
  ]
  ```
- **Flujo de Reautenticación de Usuario:** Si el token no existe, está revocado o expiró y no es posible renovarlo automáticamente con el refresh token, el agente debe **solicitar explícitamente al usuario que complete la autenticación interactiva** (ejecutando el script de autorización local con Python).

---

## Instrucciones de Procedimiento

### 1. Diagnóstico e Indexación con Google Search Console (API)
1. **Conexión e Inspección API:**
   - Conectar con la API de Google Search Console (`google-api-python-client` / `searchconsole`) mediante Python usando las credenciales y tokens vigentes.
   - Analizar el **estado de cobertura e indexación** (páginas indexadas vs. no indexadas, errores 404, 5xx, bloqueadas por robots.txt, excluidas por etiqueta `noindex`, redirecciones y rastreo con problemas).

   - Inspeccionar el rendimiento y consultas clave (impresiones, clics, CTR promedio y posición media).
   - Identificar anomalías en sitemaps XML enviados y errores de usabilidad móvil o Core Web Vitals reportados por GSC.

### 2. Inspección SEO On-Page, HTML y Buenas Prácticas
1. **Encabezados y Jerarquía:**
   - Verificar la presencia de un único `<h1>` relevante y descriptivo por página.
   - Evaluar la coherencia de la jerarquía semántica (`<h2>`, `<h3>`, etc.).
2. **Metadatos y Snippets:**
   - `Title Tag`: 50-60 caracteres, presencia de palabra clave principal e intención de búsqueda.
   - `Meta Description`: 120-155 caracteres, persuasiva y con llamado a la acción (CTA).
   - Validar etiquetas `canonical` para prevenir contenido duplicado.
   - Revisar directivas de indexación (`robots`, `googlebot`).
   - Validar etiquetas Open Graph y Twitter Cards.
3. **Multimedia y Accesibilidad:**
   - Atributos `alt` descriptivos en imágenes (sin keyword stuffing ni textos vacíos).
   - Formatos modernos (WebP/AVIF), compresión y dimensiones explícitas.
4. **Arquitectura Web y URLs:**
   - Jerarquía de URLs limpia, amigable, sin parámetros innecesarios ni caracteres especiales.
   - Enlazado interno (anchor text contextual, distribución de link equity y detección de enlaces rotos).

### 3. Estructura, Esquemas y SEO Técnico
1. **Datos Estructurados (Schema.org):**
   - Validar e identificar esquemas implementados (`Organization`, `LocalBusiness`, `Article`, `FAQPage`, `BreadcrumbList`, etc.).
   - Detectar faltantes de schemas estratégicos según el tipo de negocio.
2. **Rastreo e Indexabilidad:**
   - Validación de archivo `robots.txt` y `sitemap.xml`.
   - Rendimiento y velocidad de carga (Core Web Vitals: LCP, INP, CLS).

### 4. Generación del Informe y Plan de Acción
1. **Ubicación y Nomenclatura:**
   - Guardar el reporte en `.output/SEO/`.
   - Nomenclatura obligatoria: `yyyy-mm-dd_seo_cliente.md` (ejemplo: `2026-09-18_seo_acme.md`).

2. **Estructura Obligatoria y Simplificada del Informe:**
   - **Título General:** Indicando cliente, dominio y fecha de auditoría.
   - **Resumen general:** Texto breve y directo explicando la situación actual del sitio, salud SEO general y estado en Google Search Console.
   - **Aspectos correctos:** Lista plana y clara de puntos e implementaciones que están bien resueltos (sin anidar subitems para mantener lectura ágil).
   - **Aspectos con fallos o mejoras necesarias:** Lista plana y directa de errores, faltantes o elementos a optimizar (sin subitems complejos).
   - **Plan de acción:** Tabla priorizada de pasos a seguir.
     - En la columna de prioridad utilizar **únicamente el círculo de color**:
       - 🔴 (Crítico / Urgente)
       - 🟡 (Importante / Mediano plazo)
       - 🟢 (Oportunidad de mejora)
       - *(No colocar las palabras "Crítico", "Importante", etc. Solo el emoji/círculo de color).*
      - Columnas: `| Paso | Prioridad | Acción / Tarea | Ubicación / Código | Objetivo & Impacto |`

3. **Formato Exclusivo:**
   - La persistencia y entrega del informe se realiza **exclusivamente en formato Markdown (`.md`)**.





