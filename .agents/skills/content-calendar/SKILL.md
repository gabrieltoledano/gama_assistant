---
name: content-calendar
description: Procedimiento para diseñar calendarios de contenido editorial basados en el perfil del cliente (profile.md), persistencia exclusiva en Markdown (.md) y sincronización directa por API a Google Sheets.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## Objetivo
Estructurar la grilla mensual de publicaciones respetando la cuota, desglose de formatos y tono de voz definidos en `Marketing/[NombreCliente]/profile.md`, guardando el resultado localmente **exclusivamente en formato Markdown (`.md`)** y sincronizando la tabla directamente por API a la pestaña `Calendario` de Google Sheets.

---

## Instrucciones de Procedimiento Paso a Paso

### Paso 1: Lectura del Perfil del Cliente (`Marketing/[Cliente]/profile.md`)
1. Abrir y consultar `Marketing/[NombreCliente]/profile.md`.
2. Extraer cuota mensual, formatos acordados, tono de voz, restricciones y URL del Google Sheet.

### Paso 2: Lectura de Memoria Histórica Local (`Marketing/[Cliente]/`)
1. Inspeccionar el archivo `.md` del mes anterior (`[Cliente]_[Año]_[MesAnterior].md`).
2. Identificar qué productos o temáticas se promovieron recientemente para excluirlos de la prioridad del mes activo.

### Paso 3: Generación y Algoritmo de Rotación
1. Ubicar las solicitudes explícitas recibidas en el prompt.
2. Generar las propuestas profesionales faltantes rotando catálogo y temáticas.
3. Respetar el desglose exacto de formatos (videos, historias, carruseles) y tono de voz.

### Paso 4: Persistencia Exclusiva en Markdown (`.md`)
1. Crear/actualizar la carpeta `Marketing/[NombreCliente]/`.
2. Guardar la grilla únicamente en el archivo `.md`: `Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md`.
3. **Queda prohibido guardar archivos `.csv` en disco.**

### Paso 5: Sincronización Directa por API a Google Sheets
1. Ejecutar el script:
   `python .agents/scripts/sync_to_sheets.py <SPREADSHEET_ID_O_URL> Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md Calendario`
2. El script parseará la tabla Markdown directamente en memoria y actualizará la pestaña `Calendario` en Google Sheets.
