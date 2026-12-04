---
name: content-calendar
description: Procedimiento para planificar, auditar y gestionar calendarios de contenido editorial de redes sociales con persistencia y fuente de la verdad EXCLUSIVA en Google Sheets (pestañas Cal MM-YY), edición quirúrgica celda por celda y regla estricta de criterio de redacción.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## 👑 Ley Fundamental: Google Sheets es la ÚNICA Fuente de la Verdad (Palabra Santa)

1. **PROHIBICIÓN TOTAL DE CALENDARIOS LOCALES EN MARKDOWN (`.md`):**
   - **No existen ni deben crearse archivos de calendario `.md` locales** en ninguna carpeta del proyecto.
   - En el disco local (`.output/Marketing/[Cliente]/`) únicamente persisten:
     - `profile.md`: Parámetros contractuales, URL del Google Sheet, accesos y tono de voz del cliente.
     - `assets/`: Imágenes, despieces, mockups y recursos gráficos generados localmente.
   - **Toda la información del calendario vive exclusivamente en la nube dentro del Google Sheet del cliente.**

2. **MODIFICACIONES QUIRÚRGICAS (SOLO LAS CELDAS QUE COMPETEN AL PEDIDO):**
   - **Quien manda es el Google Sheet.**
   - Al realizar un ajuste, corrección o actualización, **SOLO se modifica la celda o conjunto exacto de celdas solicitadas por el usuario** (ej: Celda `G6` para la indicación visual de la pieza 05).
   - **PROHIBICIÓN ABSOLUTA:**
     - 🚫 **NUNCA** ejecutar borrados completos de pestaña (`worksheet.clear()`).
     - 🚫 **NUNCA** sobreescribir la hoja entera ni volcar datos masivos que pisen columnas no involucradas.
     - 🚫 **NUNCA** alterar estados (`Estado`, `Estado de Diseño`), enlaces colocados (`Link Recurso Drive`, `Link Publicación`) u observaciones ya registradas, salvo que el usuario ordene expresamente modificar ese campo puntual.

3. **REGLA DE ORO DE CRITERIO DE REDACCIÓN Y SIMPLIFICACIÓN CONCEPTUAL:**
   - **No complejizar las ideas del cliente:** Tender siempre a lo más simple y minimalista conceptualmente hablando.
   - Si el cliente ya nos da una idea de título para la pieza y frase secundaria, **se usa esa idea directa sin inventar nada extraordinario ni enredar el diseño**.
   - **No forzar piezas técnicas sin material gráfico real:** Si el cliente no provee material gráfico (fotos de productos, planos o piezas técnicas), queda terminantemente prohibido inventar o sugerir fotos de repuestos o piezas complejas que no existen. La IA no refleja el rigor técnico necesario para componentes mecánicos específicos.
   - **Tres Pasos Estrictos ante sugerencias del Cliente:**
     - **Paso 1:** Si tal como la sugiere el cliente está bien redactada, **se usa esa frase exacta**.
     - **Paso 2:** Si no está del todo bien redactada y se puede salvar modificándola lo menos posible, **se aplica ese cambio mínimo indispensable**.
     - **Paso 3:** Si no tiene solución de corrección menor, **se crea otra frase de reemplazo manteniendo fielmente el espíritu y términos que quiso expresar el cliente**.

4. **INSTRUCCIONES DE ARTE / INDICACIÓN VISUAL DIRECTAS (SIN EXPLICACIONES REDUNDANTES):**
   - **Prohibido hacer guiones explicativos extensos, justificativos o llenos de slides innecesarios.** No hay que convencer a nadie ni extenderse.
   - Las instrucciones en la **Columna G (Indicación Visual / Arte)** deben ser breves, sintéticas y al grano.
   - Esquema directo de referencia para slides/piezas:
     ```text
     Slide 1
     Título: [Texto]
     Fondo: [Color/Estilo plano o institucional]
     Frase al pie: [Texto secundario]
     ```
   - **Botón de WhatsApp:** Siempre que se dé la indicación de incluir un botón o sticker de WhatsApp, **se debe agregar obligatoriamente el link directo a la indicación** (ej: `https://wa.me/5491137393003`).

5. **REGLAS ESTRICTAS PARA EL FORMATO STORY (HISTORIAS):**
   - En publicaciones tipo **Story**:
     - **NO VA Gancho (Hook):** La celda de Gancho (Columna H) se completa con `-`.
     - **NO VA Copy:** La celda de Copy (Columna I) se completa con `-`.
     - **NO VA CTA de texto en celda:** La celda de CTA (Columna J) se completa con `-` (la acción se resuelve exclusivamente en la pieza visual con sticker/enlace directo).
     - **Hashtags:** En Stories **NO se colocan hashtags** en la celda (Columna K con `-`), salvo pedido puntual del cliente mediante sticker interactivo.
     - **Prioridad de Imágenes `_demo` en Presentaciones:** Al sincronizar o maquetar presentaciones en Google Slides, si en la carpeta de Drive existen archivos con sufijo `_demo` (ej: `..._demo_v001_01.png`), se deben utilizar **siempre esas imágenes demo**, ya que exhiben la simulación real de encuestas, trivias y stickers interactivos nativos sobre la placa.

6. **USO OBLIGATORIO DE BAJADAS DE LÍNEA EN TEXTOS LARGOS (LEGIBILIDAD):**
   - En celdas con textos extensos o estructurados (especialmente **Columna G - Indicación Visual / Arte** y **Columna I - Copy**), es **obligatorio aplicar saltos de renglón (`\n` o `Alt+Enter`)**:
     - **En Indicación Visual / Carruseles:** Separar nítidamente cada lámina (`Slide 1:\n...`, `Slide 2:\n...`, `Slide 3:\n...`).
     - **En Copys persuasivos:** Separar párrafos (`\n\n`) y estructurar los ítems/viñetas en renglones individuales (`\n1️⃣ ...\n2️⃣ ...`).
     - 🚫 **Prohibido compactar textos largos en bloques continuos sin saltos de línea.** Todas las celdas deben formatearse con ajuste de texto (*wrap text*) para una lectura limpia y cómoda.

7. **INMUTABILIDAD ABSOLUTA DE NÚMEROS DE PIEZA (ID):**
   - Cuando un calendario ya existe y se requiere **cambiar de posición, cambiar fecha de publicación o eliminar una pieza**, **NUNCA JAMÁS se alteran ni renumeran los números de pieza (`ID`) de las piezas ya existentes**.
   - No importa que, ante un reordenamiento o eliminación, los números de pieza dejen de ser correlativos en la grilla.
   - **Alta de nuevas piezas:** Toda pieza nueva que se agregue llevará siempre el número inmediatamente posterior al **mayor número de pieza histórico existente** en ese calendario (esté presente o haya sido eliminado de la planilla).
     - *Ejemplo:* Si el calendario originalmente tenía piezas del `01` al `08`, se elimina la pieza `08` y luego se crea una nueva, la nueva pieza será obligatoriamente la **`09`** (nunca reutilizar el `08`).

---

## 🏛️ Estándar Oficial de la Grilla (16 Campos Obligatorios en Google Sheets)

Toda pestaña mensual de calendario (`Cal MM-YY`) se estructura estrictamente en 16 columnas:

| # | Col | Campo | Tipo | Alineación | Valores Permitidos / Descripción |
| :-: | :-: | :--- | :--- | :-: | :--- |
| **1** | **A** | **ID** | Texto | Centro | `01`, `02`, `03`... (sin negritas). **INMUTABLE:** nunca renumerar al mover/eliminar; nuevas piezas usan el siguiente al mayor ID histórico. |
| **2** | **B** | **Fecha Sugerida** | Fecha | Centro | Formato `DD/MM/YYYY`. |
| **3** | **C** | **Red Social** | Texto | Izquierda | Plataformas destino (ej: `Instagram, Facebook`). |
| **4** | **D** | **Formato** | Categoría | Centro | `Carrusel Técnico`, `Placa Estática`, `Video Reel`, `Story`. |
| **5** | **E** | **Pilar de Contenido** | Categoría | Centro | `Producto / Venta`, `Educativo / Técnico`, `Institucional`, etc. |
| **6** | **F** | **Origen** | Categoría | Centro | `Requerimiento Cliente`, `Benchmarking`, `Rotación Catálogo`, `Efeméride`. |
| **7** | **G** | **Indicación Visual / Arte** | Instrucción técnica | Izquierda | Guía para el diseñador (composición, elementos visuales, portada, slides). El texto principal debe identificar inequívocamente el producto/tema sin textos ambiguos. |
| **8** | **H** | **Gancho (Hook)** | Texto persuasivo | Izquierda | Titular o primeros 3 segundos de impacto. |
| **9** | **I** | **Copy** | Texto enriquecido | Izquierda | Redacción persuasiva estructurada (en formato `Story`, se coloca `-`). |
| **10** | **J** | **CTA** | Llamado a la acción | Izquierda | Cierre comercial o derivación a WhatsApp / Bio. |
| **11** | **K** | **Hashtags** | Etiquetas | Izquierda | `#Hashtag1 #Hashtag2` relevantes al nicho. |
| **12** | **L** | **Estado** | **Selector Desplegable** | Centro | `Pendiente` 🟡, `Chequeado` 🟣, `Rechequear` 🟠, `Aprobado` 🟢, `Rechazado` 🔴, `Publicado` 🟢. |
| **13** | **M** | **Estado de Diseño** | **Selector Desplegable** | Centro | `Pendiente` 🟡, `Realizado` 🟢, `Trabado` 🔴. |
| **14** | **N** | **Link Recurso Drive** | Enlace / Texto | Centro | Link al asset en Google Drive. `-` por defecto. **INMUTABLE si ya fue cargado.** |
| **15** | **O** | **Link Publicación** | Enlace / Texto | Centro | URL del post publicado. `-` por defecto. **INMUTABLE si ya fue cargado.** |
| **16** | **P** | **Observaciones** | Texto libre | Izquierda | Tracking de cambios o notas específicas. `-` por defecto. |

---

## 🎨 Convenciones de Pestañas Mensuales en Google Sheets

1. **Nomenclatura Obligatoria:** `Cal MM-YY` (Ej: `Cal 09-26` para Septiembre 2026, `Cal 10-26` para Octubre 2026).
2. **Creación de Nuevo Mes (Estética y Orden de Espacios Obligatorios):**
   - **Referencia estética:** Tomar como estándar visual la pestaña del mes anterior (ej. `Cal 11-26`), copiando su formato (`PASTE_FORMAT`) y validaciones (`PASTE_DATA_VALIDATION`).
   - **Encabezado:** Fila 1 congelada (`frozenRowCount: 1`), fondo azul marino institucional (`#1B365D`), texto blanco en negrita.
   - **Tipografía y alineación:** Fuente estándar (`Arial` 10pt), alineación horizontal según tabla (Centro para ID, Fecha, Formato, Pilar, Origen, Estado, Estado de Diseño, Links; Izquierda para Red Social, Indicación Visual, Gancho, Copy, CTA, Hashtags, Observaciones), ajuste de texto (*wrap text*) activado en todas las celdas.
   - **Anchos y espacios:** Anchos de columna coherentes según su tipo de contenido (columnas cortas para ID, fechas y estados; columnas amplias para Indicación Visual y Copy, evitando textos cortados o espacios desproporcionados) y altura de filas suficiente para textos con saltos de línea.
   - **Bordes y estados:** Bordes definidos en toda la grilla y validaciones de dropdown con colores condicionales en columnas **L (`Estado`)** y **M (`Estado de Diseño`)**.
   - Las filas de contenido se insertan directamente en el Sheet.
3. **Consulta / Lectura:**
   - Para responder consultas, auditar o diseñar piezas, se leen los datos directamente de la pestaña correspondiente de Google Sheets mediante la API de Google / Python.

---

## 📋 Flujo de Trabajo Operativo

### 1. Lectura de Parámetros (`.output/Clientes/[Cliente].md`)
- Obtener el Spreadsheet ID del cliente, tono de voz, cuota mensual y particularidades de marca desde `.output/Clientes/[Cliente].md` (o fallback legacy `.output/Marketing/[Cliente]/profile.md`).

### 2. Edición o Corrección de Celdas Existentes (Quirúrgica)
- Identificar la fila (`ID`) y la columna (`A` a `P`) objetivo.
- Modificar **únicamente esa celda** en el Google Sheet vía script de actualización puntual.

### 3. Creación de un Nuevo Mes de Planificación
- Diseñar la grilla completa con sus 16 campos respetando los requerimientos del cliente y la jerarquía de redacción.
- Escribir directamente en la pestaña `Cal MM-YY` de Google Sheets.

### 4. Producción Gráfica y Google Slides
- Los assets generados localmente se guardan en `.output/Marketing/[Cliente]/assets/`.
- La sincronización con Google Slides lee la información directamente desde Google Sheets (consultar [`google-slides`](file:///.agents/skills/google-slides/SKILL.md)).
