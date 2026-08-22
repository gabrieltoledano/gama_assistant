---
name: content-calendar
description: Procedimiento para diseñar calendarios de contenido editorial basados en el perfil del cliente (Marketing/[Cliente]/profile.md), doble persistencia (Google Sheets y local) y control de no repetición de temas.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## Objetivo
Estructurar la grilla mensual de publicaciones respetando la cuota, desglose de formatos y tono de voz definidos en `Marketing/[NombreCliente]/profile.md`, sincronizando el resultado en la pestaña `Calendario` del Google Sheet y en el archivo local `Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md`.

---

## Instrucciones de Procedimiento Paso a Paso

### Paso 1: Lectura del Perfil del Cliente (`Marketing/[Cliente]/profile.md`)
1. Abrir y consultar `Marketing/[NombreCliente]/profile.md`.
2. Extraer los datos contractuales y técnicos:
   - URL del Google Sheet y Pestaña por defecto (`Calendario`).
   - Cuota mensual ($N$ publicaciones).
   - Desglose de formatos acordados (ej: 2 Videos, 2 Stories, 4 Carruseles/Imágenes).
   - Tono de voz (ej: Formal, conservador) y Restricciones (ej: Sin humor).

### Paso 2: Lectura de Memoria Histórica Local (`Marketing/[Cliente]/`)
1. Inspeccionar el archivo del mes anterior (`[Cliente]_[Año]_[MesAnterior].md`).
2. Identificar qué productos o temáticas se promovieron recientemente para excluirlos de la prioridad del mes activo (regla de no repetición prematura).

### Paso 3: Mapeo de Ideas del Prompt ($K$ solicitudes del usuario)
1. Extraer las $K$ ideas enviadas en la solicitud del mes.
2. Asignarles el formato que mejor se adapte según las cuotas de formatos disponibles en `profile.md`.

### Paso 4: Algoritmo de Completado & Respeto Estricto de Formatos ($N - K$ piezas)
1. Calcular la cantidad de piezas faltantes ($N - K$).
2. Asignar los formatos restantes exactos para cumplir el desglose de `profile.md` (ej: completar los 2 videos, 2 stories y 4 carruseles).
3. Seleccionar temáticas no promovidas el mes anterior navegando la web del cliente o su catálogo.
4. Aplicar estrictamente el tono de comunicación y restricciones (formal vs informal, con/sin humor).

### Paso 5: Doble Persistencia & Sincronización
1. Cargar la grilla en la pestaña `Calendario` del Google Sheet indicado en `profile.md`.
2. Guardar la copia local idéntica en `Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md`.
