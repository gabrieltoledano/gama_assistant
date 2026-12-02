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
   - **Identidad del trabajo (`Cliente + Título`):** Un trabajo se define por la combinación de Cliente y Título. Puede haber títulos repetidos entre distintos clientes y múltiples trabajos para un mismo cliente.
   - **Prohibido titular trabajos como "Presupuesto ...":** El título debe nombrar el proyecto o servicio real (ej: `"Desarrollo de sitio web"`), nunca una etapa previa. La elaboración, envío o aprobación de un presupuesto es parte del ciclo continuo de ese trabajo y se registra únicamente en la **bitácora (notas de la columna G)** de la misma fila.
   - **Integridad y No Duplicación (Reapertura):** Evitar duplicar filas para un mismo trabajo (ej. una fila para el presupuesto y otra para el desarrollo). Si un trabajo estaba `Finalizado` y el cliente solicita modificaciones o una nueva etapa sobre lo mismo, se **reabre** la misma fila cambiando su estado y registrando la novedad en la bitácora.
   - **Unificación de Duplicados:** Si existen 2 o más filas que tratan sobre el mismo trabajo, se unifican en una sola fila conservando el título que mejor refleje la esencia del trabajo, fusionando las entradas de bitácora y asignando el estado según esta jerarquía de prioridad (menor número = mayor prioridad):
     1. `En curso`
     2. `Pendiente`
     3. `Pausado`
     4. `Finalizado`
     5. `Cancelado`
   - **Regla general (1 Fila = 1 Trabajo):** por defecto, todo trabajo es una sola línea.
   - **Etapas y Deadlines intermedios:** si el trabajo tiene varias etapas, se gestionan en la **bitácora** de la misma fila, actualizando la columna `Deadline` a medida que se cumplen las metas intermedias y conservando el **deadline general final en la bitácora** para tenerlo a mano.
   - **Única excepción para dividir en líneas separadas:** cuando una tarea o etapa específica la debe realizar **otra persona** (`Dev` distinto), se crea una línea separada para poder asignarla a ese responsable.
   - **Indicación explícita del usuario:** Si el usuario especifica expresamente que se trata de un **nuevo trabajo**, se crea como una fila nueva sin unificarlo con trabajos previos.

3. **Modificaciones Quirúrgicas (Prohibido Redibujar):**
   - **Nunca** borrar la pestaña ni reescribir filas enteras que no hayan cambiado.
   - Toda actualización de estado, fecha o alcance se hace celda por celda utilizando los scripts auxiliares o llamadas API focalizadas.

4. **Identificación por Nombre de Empresa (Sin Código Previo):**
   - Si el usuario menciona un trabajo por su nombre de empresa (sin indicar el código `T-XXX`) y no se puede identificar con certeza cuál es —ya sea porque existen múltiples trabajos para esa empresa o porque se supone que podría ser uno distinto al que existe en la planilla—, **preguntar al usuario a qué trabajo se refiere** antes de actuar (el usuario responderá con el código correspondiente).

---

## 📋 Estructura de la Hoja `Trabajos`

| Columna | Nombre | Tipo / Regla |
| :--- | :--- | :--- |
| **A** | **ID** | Identificador único correlativo (`T-001`, `T-002`, etc.). |
| **B** | **Cliente** | Menú desplegable vinculado a `Referencias!A2:A`. |
| **C** | **Dev** | Menú desplegable vinculado a `Referencias!B2:B` (responsable: Maxi, Gabi, Gilda, Vane). |
| **D** | **Titulo** | Nombre corto y sintético del trabajo. |
| **E** | **Estado** | Menú desplegable: `Pendiente`, `En curso`, `Finalizado`, `Pausado`, `Cancelado`, `Fee`. |
| **F** | **Prioridad** | Menú desplegable: `Urgente`, `Alta`, `Normal` (por defecto), `Baja`. |
| **G** | **Deadline** | Fecha límite o entrega acordada (`DD/MM/AAAA` o `AAAA-MM-DD`). |
| **H** | **Descripción** | Alcance general en celda. **Bitácora histórica viva en NOTA (hover).** |

### 🎨 Formato Condicional de Estados y Prioridad (Colores de Fila Completa)
- **Finalizado (Prioridad máxima):** Verde suave (`#b7e1cd`) — pisa cualquier otra regla, incluida la de Urgente.
- **Prioridad Urgente (en trabajos no finalizados):** Rojo suave (`#f4c7c3`) independientemente del estado o deadline.
- **Activos (`Pendiente` o `En curso`) con Deadline Próximo (≤ 5 días o vencido):** Rojo suave (`#f4c7c3`).
- **Pendiente por defecto (sin fecha o > 5 días):** Celeste / Azul suave (`#cfe2f3`).
- **En curso (sin fecha o > 5 días):** Amarillo suave (`#fce8b2`).
- **Finalizado:** Verde suave (`#b7e1cd`).
- **Pausado / Cancelado:** Gris suave (`#e0e0e0`).
- **Fee (Mantenimiento permanente):** Violeta / lavanda suave (`#d9d2e9`). Nunca vencen. Su `Deadline` corresponde al **día 5 de cada mes**; en cada intervención sobre la planilla donde se detecte un trabajo `Fee` con fecha vencida o actualizable, se debe actualizar su `Deadline` al día 5 del mes siguiente correspondiente.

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
> Cuando el usuario pida recomendaciones de trabajos para continuar, responder únicamente con una lista concisa donde cada item esté en un **solo renglón**, evaluando la bitácora para incluir entre paréntesis cualquier aclaración, bloqueo o próximo paso relevante:
> `1. [Cliente] - [Titulo] | Estado: [Estado] | Deadline: [Fecha o Sin deadline] ([Aclaración relevante de bitácora si aplica])`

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
   - Todo nuevo registro se concatena al final separado por una línea corta de guiones (`---`) para destacar visualmente cada entrada.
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
5. **Regla ante Ambigüedad o Información Insuficiente:**
   - Si no se logra identificar con certeza a qué trabajo corresponde un punto o la información provista es insuficiente para actuar, **no realizar ninguna modificación** sobre ese trabajo y consultar al usuario al final de la respuesta por el chat.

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


---

## 🔗 Integración Comercial y Cuenta Corriente

- **Columna `Agencia` (`B`):** desplegable vinculado a `Referencias!A2:A` (usar `GamaDigital` si es cliente propio).
- **Sincronización de listas:** mantener sincronizadas las listas de `Referencias` (Agencias/Clientes) y `Staff`/`Devs` entre la planilla de `Trabajos` y la de `Cuenta Corriente` (`152rKPxcXRo-Z1W1th6yMygnQ_OpQ_qJ_SC7ttlsDY7I`).
- **Bitácora de presupuesto:** cuando se conozca el monto presupuestado de un trabajo, registrarlo en la **nota de la columna I (`Descripción`)** para reutilizarlo en Cuenta Corriente.
- **Valores por defecto:** si no se informa responsable (`Dev`), asumir **`Gabi`**; si no se informa `Prioridad`, asumir **`Normal`**.
- **Alta en Cuenta Corriente al aprobarse un trabajo:** todo trabajo en `Trabajos` está aprobado. Cuando un presupuesto/trabajo principal se apruebe, crear su registro en `Trabajos` y en la hoja del año en curso (`2026`) de Cuenta Corriente siguiendo [cuenta-corriente/SKILL.md](file:///w:/gama_assistant/.agents/skills/cuenta-corriente/SKILL.md). **Excepción:** no necesariamente todo trabajo agregado en `Trabajos` debe registrarse en CC, ya que puede tratarse de un sub-trabajo o etapa separada (ej. `Migración de sitio` asignada a otra persona) que forma parte de un presupuesto ya registrado en CC.
- **Código de colores por operación:** todo trabajo **nuevo** agregado se pinta con fondo suave **amarillo** (`#fff2cc`), y todo trabajo **modificado** se pinta con fondo suave **celeste** (`#cfe2f3`).
