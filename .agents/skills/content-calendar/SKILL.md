---
name: content-calendar
description: Procedimiento para diseñar calendarios de contenido editorial basados en el perfil del cliente (profile.md), análisis de competencia y tendencias del rubro, persistencia exclusiva en Markdown (.md) y sincronización directa por API a Google Sheets.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## Objetivo
Estructurar la grilla mensual de publicaciones respetando la cuota, desglose de formatos y tono de voz definidos en `Marketing/[NombreCliente]/profile.md`, investigando la competencia y tendencias del mercado, guardando el resultado localmente **exclusivamente en formato Markdown (`.md`)** y sincronizando la tabla directamente por API a la pestaña `Calendario` de Google Sheets.

---

## Instrucciones de Procedimiento Paso a Paso

### Paso 1: Lectura del Perfil del Cliente (`Marketing/[Cliente]/profile.md`)
1. Abrir y consultar `Marketing/[NombreCliente]/profile.md`.
2. Extraer cuota mensual, formatos acordados, tono de voz, restricciones y URL del Google Sheet.
3. Tomar en cuenta los recursos disponibles en la pestaña estándar `Recursos` del Google Sheet del cliente (ej: columna **Frases Comodín** para cierres persuasivos o eslóganes).

### Paso 2: Lectura de Memoria Histórica Local (`Marketing/[Cliente]/`)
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
3. **Uso Opcional de Recursos ("Frases Comodín"):** Cuando la ocasión lo amerite y agregue valor al copy, integrar frases de cierre o ganchos de la columna *Frases Comodín* de la pestaña `Recursos`.
4. Respetar la estructura exacta de 13 columnas para la tabla:
   `| ID | Fecha Sugerida | Red Social | Formato | Pilar de Contenido | Origen | Gancho (Hook) | Copy | Hashtags | CTA | Estado | Link Recurso Drive | Link Publicación |`
   - **ID:** Sin negritas ni asteriscos (ej: `01`, `02`).
   - **Copy:** Texto enriquecido sin etiquetas HTML (`<br>`), con iconografía/emojis moderados y listo para publicación en redes.
   - **Estado:** `Pendiente` (por defecto en generación).
   - **Link Recurso Drive:** `-` (hasta que el diseñador adjunte el asset).
   - **Link Publicación:** `-` (hasta que la pieza sea publicada).

### Paso 6: Persistencia Exclusiva en Markdown (`.md`)
1. Crear/actualizar la carpeta `Marketing/[NombreCliente]/`.
2. Guardar la grilla únicamente en el archivo `.md`: `Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md`.
3. **Queda prohibido guardar archivos `.csv` en disco.**

### Paso 7: Sincronización Directa por API a Google Sheets
1. Ejecutar el script:
   `python .agents/scripts/sync_to_sheets.py <SPREADSHEET_ID_O_URL> Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md Calendario`
2. El script parseará la tabla Markdown directamente en memoria y actualizará la pestaña `Calendario` en Google Sheets con formato visual estético.
