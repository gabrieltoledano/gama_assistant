---
name: content-calendar
description: Procedimiento para diseñar calendarios de contenido editorial basados en el perfil del cliente (profile.md), análisis de competencia y tendencias del rubro, persistencia exclusiva en Markdown (.md) y aprovisionamiento / sincronización automatizada a Google Sheets con validaciones de datos y estilos condicionales.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## Objetivo
Estructurar la grilla mensual de publicaciones respetando la cuota, desglose de formatos y tono de voz definidos en `.output/Marketing/[NombreCliente]/profile.md`, investigando la competencia y tendencias del mercado, guardando el resultado localmente **exclusivamente en formato Markdown (`.md`)** y aprovisionando/sincronizando automáticamente la tabla por API a la pestaña `Calendario` de Google Sheets (incluso si la planilla del cliente está totalmente en blanco).

---

## 🏛️ Estándar Oficial de la Grilla (16 Campos Obligatorios)

Toda planificación debe contemplar estrictamente estos 16 campos normalizados:

| # | Campo | Tipo / Comportamiento | Alineación Sheets | Valores Permitidos / Descripción |
| :---: | :--- | :--- | :---: | :--- |
| **A** | **ID** | Texto corto | Centro | `01`, `02`, `03`... (sin negritas ni asteriscos). |
| **B** | **Fecha Sugerida** | Fecha | Centro | Formato `DD/MM/YYYY`. |
| **C** | **Red Social** | Texto | Izquierda | Plataformas destino (ej: `Instagram, Facebook, LinkedIn`). |
| **D** | **Formato** | Categoría | Centro | `Carrusel Técnico`, `Placa Estática`, `Video Reel`, `Story`. |
| **E** | **Pilar de Contenido** | Categoría | Centro | `Producto / Venta`, `Educativo / Técnico`, `Institucional`, etc. |
| **F** | **Origen** | Categoría | Centro | `Requerimiento Cliente`, `Benchmarking`, `Rotación Catálogo`, `Efeméride`. |
| **G** | **Indicación Visual / Arte** | Instrucción técnica | Izquierda | Guía para el diseñador (composición, elementos visuales, portada, slides). |
| **H** | **Gancho (Hook)** | Texto persuasivo | Izquierda | Titular o primeros 3 segundos de impacto. |
| **I** | **Copy** | Texto enriquecido | Izquierda | Redacción persuasiva estructurada (sin `<br>`, con emojis moderados). *(Excepción: En formato `Story`, **NO** es necesario redactar copy; el campo se deja con `-` ya que las historias no admiten pie de foto)*. |
| **J** | **CTA** | Llamado a la acción | Izquierda | Cierre comercial o derivación a WhatsApp / Web. |
| **K** | **Hashtags** | Etiquetas | Izquierda | `#Hashtag1 #Hashtag2` relevantes al nicho. |
| **L** | **Estado** | **Selector Desplegable + Color Condicional** | Centro | **Flujo Editorial:**<br>• `Aprobado` / `Publicado` 🟢 (*Verde menta/pastel #D9F2D9 / texto verde #1B7228 - **Unificado con Realizado** para validar aprobación visual inmediata*)<br>• `Chequeado` 🟣 (*Lila pastel #F3E8FF / texto violeta #6B21A8*)<br>• `Rechequear` 🟠 (*Naranja pastel #FFE4D6 / texto naranja #C2410C*)<br>• `Pendiente` 🟡 (*Amarillo pastel #FEF0CB / texto dorado #95680A*)<br>• `Rechazado` 🔴 (*Rosa/Rojo pastel #FDE1E1 / texto rojo #B91C1C*) |
| **M** | **Estado de Diseño** | **Selector Desplegable + Color Condicional** | Centro | **Producción Gráfica:**<br>• `Realizado` 🟢 (*Fondo verde pastel #D9F2D9 / texto verde #1B7228 - **Unificado con Aprobado***)<br>• `Pendiente` 🟡 (*Fondo amarillo pastel #FEF0CB*)<br>• `Trabado` 🔴 (*Fondo rojo pastel #FCD7D7*) |
| **N** | **Link Recurso Drive** | Enlace / Texto | Centro | `-` por defecto hasta que el diseñador adjunte el asset. |
| **O** | **Link Publicación** | Enlace / Texto | Centro | `-` por defecto hasta que el CM publique la pieza. |
| **P** | **Observaciones** | Texto libre / Tracking | Izquierda | Registro y tracking de cambios de la pieza (ej: `"Pieza modificada: ajuste a reposición de stock"`, `"Pieza en reemplazo de..."`). Si no hay cambios, colocar `-`. |

---

### 📄 Formato de Persistencia en Markdown (`.md`) — Tarjetas / Bloques por Renglón

Para evitar tablas sobrecargadas con scroll horizontal en Markdown, **los archivos `.md` locales se confeccionan exclusivamente en formato de bloque/tarjeta vertical por cada publicación**, separadas por `---`:

```markdown
### 📌 Publicación [ID] ([DD/MM/YYYY]) - [Formato]
- **ID:** 01
- **Fecha Sugerida:** 09/09/2026
- **Red Social:** Instagram, Facebook, LinkedIn
- **Formato:** Carrusel Técnico
- **Pilar de Contenido:** Producto / Venta
- **Origen:** Requerimiento Cliente
- **Indicación Visual / Arte:** Instrucciones para diseño gráfico.
- **Gancho (Hook):** Titular o gancho persuasivo.
- **Copy:** Texto persuasivo completo (o '-' en caso de Stories).
- **CTA:** Llamado a la acción.
- **Hashtags:** #Hashtag1 #Hashtag2
- **Estado:** Pendiente
- **Estado de Diseño:** Pendiente
- **Link Recurso Drive:** -
- **Link Publicación:** -
- **Observaciones:** -

---
```

*(Nota: El script `.output/scripts/sync_to_sheets.py` lee este formato de tarjetas y lo convierte automáticamente a la tabla de 16 columnas en Google Sheets).*

## 🎨 Comportamiento y Aprovisionamiento Automático en Google Sheets

Cuando se procesa un cliente nuevo con una hoja en blanco, el script de sincronización (`.output/scripts/sync_to_sheets.py`) aprovisiona y configura automáticamente:
1. **Creación de Pestaña:** Crea la pestaña `Calendario` si no existe.
2. **Encabezado Institucional:** Fila 1 con fondo azul marino (`#1B365D`), texto blanco en negrita `Roboto 11pt`, centrado y fila congelada (*freeze header*).
3. **Zebra Striping:** Filas alternadas con fondo sutil `#F8FAFC` para máxima legibilidad.
4. **Data Validation (Menús Desplegables Nativos):**
   - **Columna L (`Estado`):** Lista con `Pendiente, Chequeado, Rechequear, Aprobado, Rechazado, Publicado`.
   - **Columna M (`Estado de Diseño`):** Lista con `Pendiente, Realizado, Trabado`.
5. **Formato Condicional Exclusivo por Celda (Verde Unificado para Estado y Diseño):**
   - **Columna L (`Estado` / rango `L2:L`):**
     - `Aprobado` 🟢 Fondo `#D9F2D9` (Verde suave) / Texto `#1B7228` *(Unificado con Realizado)*
     - `Publicado` 🟢 Fondo `#D9F2D9` (Verde suave) / Texto `#1B7228`
     - `Chequeado` 🟣 Fondo `#F3E8FF` (Lila suave) / Texto `#6B21A8`
     - `Rechequear` 🟠 Fondo `#FFE4D6` (Naranja pastel) / Texto `#C2410C`
     - `Pendiente` 🟡 Fondo `#FEF0CB` (Amarillo pastel) / Texto `#95680A`
     - `Rechazado` 🔴 Fondo `#FDE1E1` (Rosa/Rojo pastel) / Texto `#B91C1C`
   - **Columna M (`Estado de Diseño` / rango `M2:M`):**
     - `Realizado` 🟢 Fondo `#D9F2D9` (Verde suave) / Texto `#1B7228` *(Unificado con Aprobado)*
     - `Trabado` 🔴 Fondo `#FCD7D7` (Rojo suave) / Texto `#BD1E1E`
     - `Pendiente` 🟡 Fondo `#FEF0CB` (Amarillo pastel) / Texto `#95680A`
6. **Auto-Resize:** Ajuste inteligente de anchos de columna para evitar textos truncados.

---

## 📋 Instrucciones de Procedimiento Paso a Paso

### Paso 1: Onboarding del Cliente o Lectura de Perfil (`.output/Marketing/[Cliente]/profile.md`)
1. Si el cliente es nuevo: Crear `.output/Marketing/[NombreCliente]/profile.md` con su URL de Google Sheet, cuota mensual, formatos acordados, tono de voz y accesos.
2. Si ya existe: Consultar `profile.md` y verificar recursos en la pestaña `Recursos` de su Google Sheet (si existen columnas de *CTA* o *Efemérides*).

### Paso 2: Memoria Histórica Local (`.output/Marketing/[Cliente]/`)
1. Inspeccionar el archivo `.md` del mes anterior (`[Cliente]_[Año]_[MesAnterior].md`).
2. Excluir productos o temáticas que ya tuvieron foco reciente para garantizar rotación continua.

### Paso 3: Investigación Web & Benchmarking de Competencia
1. Realizar una búsqueda web rápida sobre novedades de la industria, productos y competidores del cliente.
2. Detectar vacíos de contenido (*content gaps*) y tendencias del formato en redes sociales.

### Paso 4: Algoritmo de Generación y Redacción
1. Priorizar requerimientos explícitos del cliente.
2. Completar la cuota mensual con propuestas de valor basadas en catálogo y benchmarking.
3. **Uso de Efemérides (Fallback):** Usar efemérides únicamente como sugerencia secundaria cuando falten temas técnicos o comerciales.
4. **Directiva de Redacción por Formato:**
   - *Feed (Carruseles, Placas Estáticas, Reels):* Redactar copy persuasivo completo con gancho, desarrollo y CTA.
   - *Stories (Historias):* **NO redactar copy**. El campo de copy debe quedar vacío; toda la comunicación se define en la indicación visual (arte, titulares en placa y stickers interactivos).
5. Redactar respetando rigurosamente los **16 campos oficiales en bloques/tarjetas campo por renglón**.

### Paso 5: Generación de Notas Estratégicas al Pie
Al final del archivo `.md`, incluir siempre:
- **📈 Tendencias del Rubro & Redes Sociales**
- **🔍 Análisis de Competencia & Oportunidades**
- **💡 Sugerencias Profesionales para el Próximo Mes**
- **🗄️ Backlog Acumulativo de Contenidos**

### Paso 6: Persistencia Exclusiva en Markdown (`.md`)
1. Guardar en `.output/Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md` estructurado en bloques verticales por publicación separados por `---`.
2. Prohibido guardar `.csv` en disco; la persistencia es 100% Markdown.

### Paso 7: Sincronización y Actualizaciones en Google Sheets (La Fuente de la Verdad)
1. **Google Sheets es la única fuente de la verdad:** Todo estado de publicación (`Publicado`, `Chequeado`, etc.), links reales de Drive y URLs de publicaciones cargadas en Sheets mandan sobre cualquier archivo local.
2. **Convención de Pestañas Mensuales (`Cal MM-YY`):**
   - Cada mes se organiza en su propia pestaña con el formato `Cal MM-YY` (ej: `Cal 09-26` para septiembre 2026, `Cal 10-26` para octubre 2026).
   - **Búsqueda Inteligente:** Al consultar o modificar, el agente busca primero la pestaña correspondiente al mes solicitado. Si no existe, la crea automáticamente con la estructura institucional de 16 columnas y validaciones.
3. **Modificaciones / Inserciones incrementales:** Al modificar, agregar o reemplazar piezas en un calendario existente, **se debe leer primero el estado actual de la pestaña correspondiente en Google Sheets** para preservar los estados de publicaciones ya ejecutadas y recursos cargados. Modificar celdas o filas específicas sin pisar el resto de la grilla.
4. Para aprovisionamiento inicial o sincronización completa de un mes:
   ```bash
   python .output/scripts/sync_to_sheets.py <SPREADSHEET_ID_O_URL> .output/Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md "Cal MM-YY"
   ```

### Paso 8: Estructura de Assets y Google Slides en Google Drive
1. **Jerarquía en Drive (Carpeta Raíz `ID: 18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH`):**
   - Carpeta Cliente: `{CLIENTE}/`
   - Carpeta Período: `{CLIENTE}/{YYYY}-{MM}/`
   - Documento de Presentación: `{CLIENTE} - Calendario {MES} {AÑO} RRSS.gslides`
   - Subcarpetas de Piezas: `{YYYY}-{MM}_{NUMERO DE PIEZA}/` (ej: `2026-09_01/`, `2026-09_02/`...).
   - **Subcarpeta de Versión Obligatoria:** `v{NNN}/` (ej: `v001/`, `v002/`...).
   - **Regla de Selección:** Al armar Google Slides se toma siempre por defecto la versión más reciente (`vNNN` más alto).
2. Consultar la habilidad [`google-slides`](file:///.agents/skills/google-slides/SKILL.md) para la generación automatizada de las diapositivas ejecutivas.
