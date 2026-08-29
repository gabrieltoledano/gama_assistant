---
name: content-calendar
description: Procedimiento para diseñar calendarios de contenido editorial basados en el perfil del cliente (profile.md), análisis de competencia y tendencias del rubro, persistencia exclusiva en Markdown (.md) y sincronización directa por API a Google Sheets.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## Objetivo
Estructurar la grilla mensual de publicaciones respetando la cuota, desglose de formatos y tono de voz definidos en `.output/Marketing/[NombreCliente]/profile.md`, investigando la competencia y tendencias del mercado, guardando el resultado localmente **exclusivamente en formato Markdown (`.md`)** y sincronizando la tabla directamente por API a la pestaña `Calendario` de Google Sheets.

---

## Instrucciones de Procedimiento Paso a Paso

### Paso 1: Lectura del Perfil del Cliente (`.output/Marketing/[Cliente]/profile.md`)
1. Abrir y consultar `.output/Marketing/[NombreCliente]/profile.md`.
2. Extraer cuota mensual, formatos acordados, tono de voz, restricciones, URL del Google Sheet y Drive de Recursos de Contenido.
3. Tomar en cuenta los recursos disponibles en la pestaña estándar `Recursos` del Google Sheet del cliente (ej: columna **CTA** para cierres persuasivos y columna **Efemérides** para fechas especiales).

### Paso 2: Lectura de Memoria Histórica Local (`.output/Marketing/[Cliente]/`)
1. Inspeccionar el archivo `.md` del mes anterior (`[Cliente]_[Año]_[MesAnterior].md`).
2. Identificar qué productos o temáticas se promovieron recientemente para excluirlos de la prioridad del mes activo.

### Paso 3: Análisis de Competencia & Tendencias del Rubro (*Benchmarking*)
1. Realizar una búsqueda rápida en la web (`search_web` / `read_url_content`) sobre competidores principales e innovaciones o noticias del rubro del cliente.
2. Identificar vacíos de contenido (*content gaps*) y temas en tendencia que puedan aprovecharse para posicionar la marca.

### Paso 4: Investigación Web del Cliente
1. Acceder al sitio web del cliente para extraer ventajas diferenciales y productos alternativos que permitan rotación.

### Paso 5: Generación y Algoritmo de Rotación
1. Ubicar las solicitudes explícitas recibidas en el prompt.
2. Generar las propuestas profesionales faltantes basándose en el análisis de competencia, tendencias y rotación del catálogo.
3. **Uso de Efemérides (Recurso Secundario / Fallback):** Las efemérides consultadas únicamente en la pestaña `Recursos` del Google Sheet de cada cliente se utilizan **exclusivamente como alternativa de sugerencia** cuando las ideas o requerimientos del cliente no alcancen para cubrir la cuota de publicaciones del mes. **NO es obligatorio usar efemérides.** Se recurre a ellas únicamente cuando no exista otro tema comercial, técnico o de producto más relevante para sugerir.
4. **Uso Opcional de Recursos ("CTA"):** Cuando la ocasión lo amerite y agregue valor al copy, integrar frases de cierre de la columna *CTA* de la pestaña `Recursos` del Google Sheet del cliente.
5. Respetar la estructura exacta de 14 columnas para la tabla:
   `| ID | Fecha Sugerida | Red Social | Formato | Pilar de Contenido | Origen | Gancho (Hook) | Indicación Visual / Arte | Copy | Hashtags | CTA | Estado | Link Recurso Drive | Link Publicación |`
   - **ID:** Sin negritas ni asteriscos (ej: `01`, `02`).
   - **Indicación Visual / Arte:** Instrucción técnica sobre la portada, composición gráfica o primeros 3s del video.
   - **Copy:** Texto enriquecido sin etiquetas HTML (`<br>`), con iconografía/emojis moderados y listo para publicación en redes.
   - **Estado:** `Pendiente` (por defecto en generación).
   - **Link Recurso Drive:** `-` (hasta que el diseñador adjunte el asset).
   - **Link Publicación:** `-` (hasta que la pieza sea publicada).

### Paso 6: Generación de Notas Estratégicas & Diagnóstico al Pie
Al final del archivo `.md`, incluir las tres secciones de cierre:
- **📈 Tendencias del Rubro & Redes Sociales:** Novedades de la industria y formato en plataformas.
- **🔍 Análisis de Competencia & Oportunidades:** Puntos clave del *benchmarking* y vacíos de contenido.
- **💡 Sugerencias Profesionales para el Próximo Mes:** Propuestas tácticas para la siguiente planificación.

### Paso 7: Persistencia Exclusiva en Markdown (`.md`)
1. Crear/actualizar la carpeta `.output/Marketing/[NombreCliente]/`.
2. Guardar el contenido completo únicamente en el archivo `.md`: `.output/Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md`.
3. **Queda prohibido guardar archivos `.csv` en disco.**

### Paso 8: Sincronización Directa por API a Google Sheets
1. Ejecutar el script:
   `python .output/scripts/sync_to_sheets.py <SPREADSHEET_ID_O_URL> .output/Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md Calendario`
2. El script parseará únicamente la tabla Markdown en memoria y actualizará la pestaña `Calendario` en Google Sheets con menú desplegable en *Estado*, colores aguados por fila y formato estético.
