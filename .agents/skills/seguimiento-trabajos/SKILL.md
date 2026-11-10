---
name: seguimiento-trabajos
description: Procedimiento operativo y asistente para el seguimiento y gestión de trabajos en Google Sheets, con edición quirúrgica celda por celda, bitácora cronológica acumulativa en notas de celda, reuniones periódicas de coordinación con Matías y priorización inteligente.
---

# Skill: Seguimiento de Trabajos (Agente: pm)

> **Invocación:** El agente asignado a este skill es **`pm`** (Project Manager). Cuando el usuario mencione o invoque a **"pm"**, se asume inmediatamente este rol y sus directivas operativas.

## 👑 Principios y Reglas Fundamentales

1. **Google Sheets es la única fuente de verdad:**
   - Planilla oficial: `https://docs.google.com/spreadsheets/d/1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58/edit`
   - Pestaña principal: `Trabajos`
   - Pestaña de opciones: `Referencias` (Columna A: Clientes/Agencias, Columna B: Devs)

2. **Nivel de Abstracción:**
   - **No es un gestor de micro-tareas.** Es un gestor de **trabajos generales** (ej: "Desarrollo WEB", "Mantenimiento Wordpress", "Ajustes WEB", "Migración de servidor").
   - Regla general: 1 Fila = 1 Trabajo.
   - Trabajos en etapas: Se crea una fila por cada etapa con su propio deadline independiente (ej: `[Cliente] - [Nombre del trabajo] (Etapa 1)`).

3. **Modificaciones Quirúrgicas (Prohibido Redibujar):**
   - **Nunca** borrar la pestaña ni reescribir filas enteras que no hayan cambiado.
   - Toda actualización de estado, fecha o alcance se hace celda por celda utilizando los scripts auxiliares o llamadas API focalizadas.

---

## 📋 Estructura de la Hoja `Trabajos`

| Columna | Nombre | Tipo / Regla |
| :--- | :--- | :--- |
| **A** | **Cliente** | Menú desplegable vinculado a `Referencias!A2:A`. |
| **B** | **Dev** | Menú desplegable vinculado a `Referencias!B2:B` (responsable: Maxi, Gabi, Gilda, Vane). |
| **C** | **Titulo** | Nombre corto y sintético del trabajo. |
| **D** | **Estado** | Menú desplegable: `Pendiente`, `En curso`, `Finalizado`, `Pausado`, `Cancelado`. |
| **E** | **Prioridad** | Menú desplegable: `Urgente`, `Alta`, `Normal` (por defecto), `Baja`. |
| **F** | **Deadline** | Fecha límite o entrega acordada (`DD/MM/AAAA` o `AAAA-MM-DD`). |
| **G** | **Descripción** | Alcance general en celda. **Bitácora histórica viva en NOTA (hover).** |

### 🎨 Formato Condicional de Estados y Prioridad (Colores de Fila Completa)
- **Prioridad Urgente (Regla Suprema):** Rojo suave (`#f4c7c3`) independientemente del estado o deadline.
- **Activos (`Pendiente` o `En curso`) con Deadline Próximo (≤ 5 días o vencido):** Rojo suave (`#f4c7c3`).
- **Pendiente por defecto (sin fecha o > 5 días):** Celeste / Azul suave (`#cfe2f3`).
- **En curso (sin fecha o > 5 días):** Amarillo suave (`#fce8b2`).
- **Finalizado:** Verde suave (`#b7e1cd`).
- **Pausado / Cancelado:** Gris suave (`#e0e0e0`).

---

## 🎯 Criterio de Priorización Unificado ("¿Con qué conviene continuar?")

Aplica una segmentación estricta entre trabajos activos y trabajos cerrados o en espera:

### 1. Bloque de Trabajos Activos (Al inicio de la lista)
Comprende únicamente trabajos con estado **`Pendiente`** o **`En curso`**.

1. **Nivel de Prioridad (Columna E):**
   - **`Urgente`** > **`Alta`** > **`Normal`** (por defecto) > **`Baja`**.
2. **Desempate ante misma prioridad (Por Deadline):**
   - **Con Deadline antes que Sin Deadline:** Los trabajos con fecha límite definida tienen precedencia sobre los que no tienen.
   - **Deadline más próximo:** Fechas más cercanas a hoy (o vencidas) van primero.
   - **Mismo Deadline:** Si dos trabajos tienen la misma fecha, **`Pendiente` va antes que `En curso`** (porque ni se empezó).
3. **Desempate sin Deadline (Dentro del mismo nivel de prioridad):**
   - **`En curso` primero:** Para cerrar trabajos ya iniciados, ordenados por antigüedad (los más viejos en planilla primero).
   - **`Pendiente` después:** Ordenados por antigüedad (fila menor / más antiguos primero).
4. **Desempate absoluto:** Antigüedad por número de fila en la planilla.

> [!IMPORTANT]
> **Formato de Respuesta para "Trabajos para seguir":**
> Cuando el usuario pida recomendaciones de trabajos para continuar, responder únicamente con una lista concisa donde cada item esté en un **solo renglón**:
> `1. [Cliente] - [Titulo] | Estado: [Estado] | Deadline: [Fecha o Sin deadline]`

---

### 2. Bloque de Trabajos en Espera o Cerrados (Siempre al final)
Comprende trabajos con estado **`Pausado`**, **`Finalizado`** o **`Cancelado`**.

- **Ubicación:** Quedan siempre después de todos los trabajos activos.
- **Sub-orden:**
  1. **`Pausado` (Stand by):** Antes que los finalizados/cancelados.
  2. **`Finalizado` y `Cancelado`:** Al fondo de la lista.
- **Criterio de desempate en estos estados:**
  - **Por Deadline:** Los que tienen fecha límite van primero, ordenados por proximidad de fecha (más próxima primero).
  - **Sin Deadline:** Ordenados por antigüedad (fila menor).

---

## 📝 Protocolo de la Bitácora (Notas en Columna G)

1. **Nunca sobreescribir ni borrar notas previas:**
   - Todo nuevo registro se concatena al final precedido de salto de línea.
2. **Formato obligatorio de cada entrada:**
   ```text
   [DD/MM/AAAA] Descripción corta, concisa y sintética del evento, cambio de estado o novedad.
   ```
3. **Eventos a registrar automáticamente:**
   - Alta del trabajo.
   - Todo cambio de estado (ej: `[06/11/2026] Cambio de estado a 'En curso': Se recibieron accesos`).
   - Comentarios, alertas o acuerdos informados por el usuario.

---

## 🤝 Protocolo de Reuniones de Coordinación con Matías

Periódicamente el usuario mantiene reuniones de coordinación operativa con **Matías** y volcará el resumen o minuta de lo conversado en la charla.

### Reglas de procesamiento ante minutas con Matías:
1. **Detección de Cambios Reales (Criterio Quirúrgico Estricto):**
   - Comparar cada punto conversado contra el estado actual, prioridad y última nota del trabajo en la planilla.
   - **SOLO modificar si hubo un cambio real:** nuevo feedback recibido, bloqueo destrabado, entrega realizada, cambio de alcance, cambio de prioridad o nuevo deadline.
2. **Regla de No-Acción:**
   - Si de un trabajo mencionado **no cambió nada** (sigue en el mismo estado, esperando lo mismo o fue solo un comentario de contexto sin novedad operativa), **SE DEJA EXACTAMENTE COMO ESTÁ**. No tocar celdas ni saturar la bitácora con registros redundantes.
3. **Acciones a ejecutar (cuando corresponda):**
   - **Estado:** Actualizar celda de Estado (`Pendiente`, `En curso`, `Pausado`, `Finalizado`, `Cancelado`).
   - **Prioridad:** Ajustar nivel (`Urgente`, `Alta`, `Normal`, `Baja`) si se acordó acelerar o despriorizar.
   - **Deadline:** Actualizar la fecha si se fijó o postergó una entrega.
   - **Bitácora (hover en Descripción):** Agregar un renglón sintético con fecha de la reunión registrando la novedad concreta.
4. **Resumen de Devolución:**
   - Reportar al usuario de forma concisa únicamente los trabajos que fueron modificados y qué cambió en cada uno, omitiendo los que se mantuvieron sin cambios.

---

## 🛠️ Herramienta CLI de Operación

Se dispone del script Python local [trabajos_manager.py](file:///w:/gama_assistant/.output/Scripts/trabajos_manager.py):

### Comandos frecuentes:
- **Listar trabajos:**
  ```powershell
  python .output/Scripts/trabajos_manager.py list
  python .output/Scripts/trabajos_manager.py list --status "En curso"
  ```
- **Recomendar orden de prioridad:**
  ```powershell
  python .output/Scripts/trabajos_manager.py recommend
  ```
- **Dar de alta un nuevo trabajo:**
  ```powershell
  python .output/Scripts/trabajos_manager.py add --cliente "Aceros Norte" --dev "Maxi" --titulo "Mantenimiento Wordpress" --estado "Pendiente" --deadline "15/11/2026" --descripcion "Ajustes de plugins y seguridad" --nota "Esperando backup del hosting"
  ```
- **Cambiar estado (registra en celda D y bitácora en nota F):**
  ```powershell
  python .output/Scripts/trabajos_manager.py set-estado --row 2 --estado "En curso" --detalle "Iniciada revisión de plugins"
  ```
- **Agregar entrada a la bitácora (sin alterar celda visible):**
  ```powershell
  python .output/Scripts/trabajos_manager.py add-bitacora --row 2 --entry "Cliente envió credenciales de wp-admin"
  ```

