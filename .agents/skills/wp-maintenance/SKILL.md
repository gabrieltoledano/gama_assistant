---
name: wp-maintenance
description: Procedimiento operativo y automatización para el mantenimiento periódico de sitios WordPress (backups, updates de core/plugins/temas, control de roturas, caché, SMTP, escaneos de seguridad y SEO).
---

# Skill: Mantenimiento WordPress (`wp-maintenance`)

Este skill estandariza y automatiza el ciclo completo de mantenimiento web para la cartera de sitios WordPress, garantizando estabilidad operativa mediante verificaciones continuas y rollbacks ante fallos.

## Arquitectura y Estrategia de Conexión

- **Orquestación:** Scripts en Python (local). Sin ejecución de PHP local.
- **Estrategia Híbrida Escalonada:**
  1. **Vía Primaria (Recomendada): SSH + WP-CLI**
     - Se utiliza siempre que se disponga de credenciales SSH/SFTP en el inventario del sitio.
     - Ejecuta operaciones atómicas vía terminal remota (`wp plugin update`, `wp db export`, `wp core verify-checksums`, etc.).
     - Máxima velocidad, estabilidad frente a cambios de UI y rollback inmediato.
  2. **Vía Secundaria (Fallback): Automatización de Navegador (`/wp-admin`)**
     - Se activa cuando solo se dispone de credenciales de acceso al panel web.
     - Orquestada con Python (Playwright) emulando las acciones exactas del operador humano en la interfaz gráfica (UpdraftPlus, actualizaciones, WP Rollback, Wordfence).
- **Fuente de sitios y credenciales:** Definiciones centralizadas en `.output/Clientes/{CLIENTE}.md` (utilizando la plantilla unificada de cliente).

---

## Estructura de Almacenamiento, Nomenclatura y Google Drive

1. **Directorio Local de Bitácoras de Mantenimiento:**
   - Ubicación: `.output/Mantenimientos/{CLIENTE}_mantenimientos.md`
   - Función: Registra el historial de ejecuciones, fechas, estado y enlaces directos a los Google Docs generados.

2. **Destino y Nomenclatura de Informes en Google Drive:**
   - **Carpeta en Google Drive:** `Mi unidad/Mantenimientos/{CLIENTE}/`
   - **Nombre del Google Doc:** `{CLIENTE}/{yyyy-mm}_{CLIENTE}_mantenimiento_wordpress`
   - **Regla de Período (Mes Vencido):** Siempre se informa el mes vencido. Si el proceso se ejecuta por ejemplo el 1 de Noviembre de 2026, el prefijo de período del archivo será obligatoriamente `2026-10`.

---

## Integración con Google Search Console (Paso 11)

- La verificación e inspección de Search Console se ejecuta mediante la **API oficial de Google Search Console** a través del conector existente en `.output/Scripts/auth_google.py` (`get_search_console_service()`).
- **Comprobaciones automáticas:**
  1. Estado de sitemaps enviados y errores de procesamiento.
  2. Detección de URLs con problemas de cobertura/indexación.
  3. Solicitud o verificación de inspección en páginas principales.
- Se extraen las métricas y capturas de resumen para consolidarlas directamente en el informe.

---

## Flujo del Ciclo de Mantenimiento

```mermaid
flowchart TD
    A[Inicio: Selección de Sitio] --> B[Paso 1: Verificación de Plugins Clave]
    B --> C[Paso 2: Backup Pre-Update & Captura Evidencia]
    C --> D[Descubrimiento Automático de URLs Clave]
    D --> E[Paso 3: Updates Secuenciales Plugins + Tests]
    E --> F{¿Fallo en Testing?}
    F -- Sí --> G[PAUSA: Notificar Rotura & Recomendar Rollback]
    F -- No --> H[Paso 4: Updates Secuenciales Temas + Tests]
    H --> I{¿Fallo en Testing?}
    I -- Sí --> J[PAUSA: Notificar Rotura & Recomendar Rollback]
    I -- No --> K[Paso 5: Update WordPress Core + Tests]
    K --> L{¿Fallo en Testing?}
    L -- Sí --> M[PAUSA: Notificar Rotura & Recomendar Rollback]
    L -- No --> N[Paso 6: Backup Post-Update & Limpieza]
    N --> O[Paso 7: Purgado de Caché]
    O --> P[Paso 8: Test SMTP & Envio Form + Captura]
    P --> Q[Paso 9 & 10: Disparo Escaneos Seguridad en 2do Plano]
    Q --> R[Paso 11: Auditoría Search Console]
    R --> S[Generación de Borrador de Informe con Evidencias]
    S --> T[ESPERA: Usuario avisa finalización de Escaneos]
    T --> U[Auto-reparación segura de amenazas & Reporte de infectados en Chat]
    U --> V[ESPERA: Confirmación de usuario de resolución manual]
    V --> W[Compilación y Cierre del Informe Final Mejorado]
```

---

## Protocolo de Escaneos Asíncronos y Remediación (Punto C)

1. **Disparo en Segundo Plano:**
   - El script inicia la exploración en **Wordfence** y el escaneo en **Anti-Malware**.
   - Valida que el estado haya pasado a "Running / En ejecución" y toma captura de confirmación de inicio.
   - Continúa con el resto de tareas sin bloquearse esperando los 15-45 minutos del escaneo.
2. **Pausa Asíncrona:**
   - Al concluir las tareas restantes y generar el borrador, el skill notifica al usuario en el chat solicitando que avise cuando el escaneo termine.
3. **Remediación Post-Escaneo:**
   - **Auto-reparación segura:** Archivos de core o plugins reconocidos con diferencias respecto al repositorio oficial de WordPress se restauran/reparan automáticamente.
   - **Amenazas críticas / Infecciones no triviales:** Se aíslan y se reportan detalladamente en el chat (ruta del archivo, tipo de malware/sospecha) para intervención humana, pausando el cierre del reporte hasta confirmación del usuario.

---

## Estándar del Informe de Mantenimiento y Captura de Evidencias

El objetivo final de cada ciclo es emitir un **Informe Ejecutivo de Mantenimiento** estructurado, visual y profesional (Markdown / PDF / Google Doc), mejorando la presentación estética con una plantilla limpia, moderna y con soporte de evidencias.

### Captura Automática de Evidencias Gráficas
Tanto en modo navegador (Playwright) como en modo SSH (vía headless browser complementario), el sistema toma y archiva capturas en `.output/reports/<sitio>/evidencias/`:
1. **Evidencia de Backup Exitoso:** Captura del log/historial de UpdraftPlus mostrando fecha, hora y snapshot completo.
2. **Evidencia de Actualizaciones:** Captura de la sección *Escritorio -> Actualizaciones* con el cartel *"Todo está actualizado"* o tabla de plugins al día.
3. **Evidencia de Versión Core:** Captura del pie o sección con la versión de WordPress al día.
4. **Evidencia de Test SMTP y Forms:** Captura del envío correcto y registro en base de datos.
5. **Evidencia de Seguridad:** Captura de pantalla de Wordfence / Anti-Malware con estado "Todo en orden / Sin amenazas críticas activas".
6. **Evidencia de Rendimiento y Portada:** Captura limpia del Home renderizado sin errores visuales.

### Estructura y Reglas Estéticas del Informe (Google Docs)

Para evitar textos gigantes o desproporcionados, todo informe en Google Docs debe generarse aplicando obligatoriamente las siguientes escalas y estilos compactos ejecutivos:

1. **Tipografía y Jerarquía de Tamaños:**
   - **Fuente base:** Arial o Roboto en todo el documento.
   - **Título Principal del Cliente:** 16 pt, Negrita, color Azul Marino Corporativo (#1A2E4D).
   - **Subtítulo de Período (~ Mantenimiento WEB MM/YYYY ~):** 11 pt, Negrita, color Gris Grafito (#555555).
   - **Encabezados de Bloque (DETALLE DE TAREAS, ~ EVIDENCIAS GRÁFICAS ~):** 11 pt, Negrita, Mayúsculas, color Azul Marino (#1A2E4D).
   - **Títulos de Checklist ([✔] Tarea):** 9.5 pt, Negrita, color #222222.
   - **Sub-ítems y descripciones técnicas:** 9 pt, texto regular, color #555555.
   - **Títulos de Evidencias Gráficas:** 10 pt, Negrita, color #274066.
   - **Interlineado:** 1.15 (115%) con espaciado anterior y posterior de párrafos ajustado en 2 pt para máxima compacidad y legibilidad.

2. **Evidencias Gráficas Embebidas:**
   - Cada captura debe insertarse escalada a proporciones ejecutivas (460 pt de ancho x 260 pt de alto aprox.) evitando desbordar los márgenes de página.
   - Secuencia fija de 5 evidencias:
     1. Motor de WordPress, temas y plugins actualizados.
     2. Panel de UpdraftPlus con backups semanales activos y retención x2.
     3. Confirmación de purgado y optimización de caché.
     4. Panel de seguridad Wordfence / Checksums (0 issues).
     5. Portada del sitio en vivo renderizada limpia en producción.

3. **Checklist Técnico Estructurado:**
   - Respaldo de seguridad (Base de datos + Archivos).
   - Core de WordPress (Versión anterior -> Versión nueva).
   - Plugins y temas (Versión anterior -> Versión nueva).
   - Pruebas de formularios y entrega de correos (SMTP).
   - Limpieza y optimización de memoria/caché.
   - Seguridad y escaneo (Wordfence + Anti-Malware + Checksums).rza mayor (ej. plugins discontinuados por el cliente).

---

## Protocolo Paso a Paso

### 1. Verificación de Plugins Base
Comprobar presencia y activación de:
- `UpdraftPlus - Backup/Restore`
- `WP Downgrade | Specific Core Version`
- `WP Rollback`

### 2. Copia de Seguridad Previa
- Disparar snapshot completo (Base de Datos + Archivos / wp-content).
- Validar confirmación de finalización antes de tocar cualquier componente.

### 3. Actualización de Plugins
- Actualizar de a uno por vez.
- Realizar pruebas de sanidad post-update (código HTTP, consola JS, captura visual).
- En caso de error, ejecutar rollback del plugin afectado inmediatamente.

### 4. Actualización de Temas
- Identificar si existe tema hijo (Child Theme) activo para preservar personalizaciones.
- Actualizar temas padre / independientes.
- Prueba de sanidad y rollback si detecta anomalía.

### 5. Actualización de WordPress Core
- Ejecutar actualización del Core.
- Verificación exhaustiva de rutas críticas.
- Rollback con `WP Downgrade` si ocurre una incompatibilidad severa.

### 6. Copia de Seguridad Posterior y Purga
- Crear nuevo backup completo de estado estable.
- Eliminar el backup previo del Paso 2 para no saturar almacenamiento.

### 7. Vaciado de Caché
- Detectar automáticamente el plugin de caché activo.
- Si no hay ningún plugin de caché instalado, la política por defecto es usar **WP Fastest Cache** (salvo que en el perfil del cliente se especifique explícitamente LiteSpeed Cache).
- Purgar caché global y validar respuesta limpia.

### 8. Validación de Formularios y SMTP
- **Detección SMTP:** Autodetectar el plugin SMTP instalado. Si no existe ninguno, el estándar por defecto es **WP Mail SMTP**.
- Probar envío de formulario de prueba (Contact Form 7 / WPForms u otro activo).
- Verificar registro en base de datos local del form y confirmación de entrega del correo de prueba.

### 9 y 10. Escaneos de Seguridad Simultáneos
- Se ejecutan obligatoriamente **ambos plugins a la vez**:
  - **Wordfence Security:** Iniciar nueva exploración completa.
  - **Anti-Malware by Eli:** Actualizar definiciones y disparar escaneo completo.
- Ambos se disparan en segundo plano de forma simultánea.

### 11. Google Search Console
- Inspección de estado de sitemaps e indexación de URLs principales.

---

## Reglas Operativas de Ejecución Dinámica

1. **Prevalencia de Instrucciones del Operador (Flexibilidad en Tiempo de Ejecución):**
   - Si en el prompt o durante la sesión el usuario solicita una variación del procedimiento estándar (ej: usar un plugin de backup distinto como *All-in-One WP Migration*, omitir un plugin específico o usar otro método de caché), esa indicación tiene **máxima prioridad** y se adapta el flujo en tiempo real sin rigidez.

2. **Resolución Interactiva de Inconvenientes (Flujo No Bloqueante):**
   - Ante la falta de un dato, credencial o un error en un paso no crítico (ej. falta acceso a Google Search Console, fallo puntual de un escáner):
     - **NUNCA abortar ni detener todo el mantenimiento silenciosamente.**
     - Consultar de inmediato al usuario en el chat cómo proceder (ej: *'Faltan datos de Search Console. ¿Podemos conseguir el acceso ahora o continúo con el resto de las tareas?'*).
     - Si el usuario indica **esperar**, el flujo se pausa hasta su aviso.
     - Si el usuario indica **continuar**, se omite esa tarea puntual registrándola como excepción justificada en el informe final y se avanza con todo lo que sí se pueda ejecutar.

---

## Criterio de Testing, Detección de Roturas y Política de Rollback

### Política de Rollback: Semi-automatizada (Human-in-the-loop)
- **NUNCA ejecutar rollback automático de forma desatendida.**
- Si el script detecta una rotura tras actualizar un componente (plugin, tema o core):
  1. Detiene inmediatamente la cola de actualizaciones.
  2. Identifica con precisión qué componente exacto causó la falla y su versión previa.
  3. Notifica al usuario con el diagnóstico (código de error, log o captura) y la recomendación puntual de rollback.
  4. Espera confirmación humana antes de proceder.

### Niveles de Detección de Errores
1. **Nivel 1 (Errores Críticos / Fatales):**
   - Códigos de respuesta HTTP != 200 (500, 502, 503, 504).
   - Detección en HTML de cadenas críticas ("There has been a critical error on this website", "Error establishing a database connection", "Fatal error:").
2. **Nivel 2 (Errores de Frontend / Consola JS):**
   - Monitoreo de errores `Uncaught Error` o excepciones graves en la consola del navegador que bloqueen la interactividad.

### Descubrimiento Automático de URLs a Auditar (Sin configuración manual)
El script resuelve de forma autónoma antes de comenzar las actualizaciones las URLs críticas a probar:
1. **Home:** URL base (`/`).
2. **Página de Contacto/Formulario:** Detectada automáticamente buscando en el menú de navegación o sitemap slugs que contengan `contacto`, `contact`, `escribinos` o la presencia de formularios (`<form>`).
3. **Página de Contenido/Producto:** Una entrada de blog reciente o página de producto/servicio obtenida dinámicamente del sitemap o feed RSS.

---

## Estado de Definición de Tareas

- [x] Estructura base del Skill creada.
- [x] **Punto A:** Método de interacción definido (Estrategia híbrida: SSH/WP-CLI prioritario, fallback a navegador `/wp-admin`).
- [x] **Punto B:** Criterio y umbrales de detección de rotura (Testing automático, URLs autodescubiertas, NO rollback automático, pausa con recomendación).
- [x] **Punto C:** Estrategia de espera y gestión para escaneos largos (Disparo en segundo plano, aviso de usuario, auto-reparación segura y reporte de amenazas en chat, informe estandarizado con capturas de evidencia).
- [x] **Punto D:** Integración con Google Search Console vía API (`auth_google.py`).
- [x] **Punto E:** Centralización de perfiles en `.output/Clientes/` y persistencia en `.output/Mantenimientos/` + Google Drive (mes vencido).

