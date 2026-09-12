---
name: content-calendar
description: Procedimiento para diseñar calendarios de contenido editorial basados en el perfil del cliente (profile.md), análisis de competencia y tendencias del rubro, persistencia exclusiva en Markdown (.md) y aprovisionamiento / sincronización automatizada a Google Sheets con validaciones de datos y estilos condicionales.
---

# Skill: Content Calendar (Planificación Editorial y Social Media)

## Objetivo
Estructurar la grilla mensual de publicaciones respetando la cuota, desglose de formatos y tono de voz definidos en `.output/Marketing/[NombreCliente]/profile.md`, investigando la competencia y tendencias del mercado, guardando el resultado localmente **exclusivamente en formato Markdown (`.md`)** y aprovisionando/sincronizando automáticamente la tabla por API a la pestaña `Calendario` de Google Sheets (incluso si la planilla del cliente está totalmente en blanco).

---

## 🏛️ Estándar Oficial de la Grilla (15 Columnas Obligatorias)

Toda grilla generada en Markdown o volcada a Google Sheets debe respetar estrictamente esta secuencia de 15 columnas:

| # | Columna | Tipo / Comportamiento | Alineación | Valores Permitidos / Descripción |
| :---: | :--- | :--- | :---: | :--- |
| **A** | **ID** | Texto corto | Centro | `01`, `02`, `03`... (sin negritas ni asteriscos). |
| **B** | **Fecha Sugerida** | Fecha | Centro | Formato `DD/MM/YYYY`. |
| **C** | **Red Social** | Texto | Izquierda | Plataformas destino (ej: `Instagram, Facebook, LinkedIn`). |
| **D** | **Formato** | Categoría | Centro | `Carrusel Técnico`, `Placa Estática`, `Video Reel`, `Story`. |
| **E** | **Pilar de Contenido** | Categoría | Centro | `Producto / Venta`, `Educativo / Técnico`, `Institucional`, etc. |
| **F** | **Origen** | Categoría | Centro | `Requerimiento Cliente`, `Benchmarking`, `Rotación Catálogo`, `Efeméride`. |
| **G** | **Gancho (Hook)** | Texto persuasivo | Izquierda | Titular o primeros 3 segundos de impacto. |
| **H** | **Indicación Visual / Arte** | Instrucción técnica | Izquierda | Guía para el diseñador (composición, elementos visuales, portada, slides). |
| **I** | **Copy** | Texto enriquecido | Izquierda | Redacción persuasiva estructurada (sin `<br>`, con emojis moderados). *(Excepción: En formato `Story`, **NO** es necesario redactar copy; la celda se deja vacía o con `-` ya que las historias no admiten pie de foto)*. |
| **J** | **Hashtags** | Etiquetas | Izquierda | `#Hashtag1 #Hashtag2` relevantes al nicho. |
| **K** | **CTA** | Llamado a la acción | Izquierda | Cierre comercial o derivación a WhatsApp / Web. |
| **L** | **Estado** | **Selector Desplegable** | Centro | **Flujo Editorial:** `Pendiente`, `Chequeado`, `Aprobado`, `Rechazado`, `Publicado`. *(Default: `Pendiente`)*. |
| **M** | **Estado de Diseño** | **Selector Desplegable + Color Condicional** | Centro | **Producción Gráfica:**<br>• `Pendiente` 🟡 (*Fondo amarillo pastel #FEF0CB*)<br>• `Realizado` 🟢 (*Fondo verde pastel #D9F2D9*)<br>• `Trabado` 🔴 (*Fondo rojo pastel #FCD7D7*) |
| **N** | **Link Recurso Drive** | Enlace / Texto | Centro | `-` por defecto hasta que el diseñador adjunte el asset. |
| **O** | **Link Publicación** | Enlace / Texto | Centro | `-` por defecto hasta que el CM publique la pieza. |

---

## 🎨 Comportamiento y Aprovisionamiento Automático en Google Sheets

Cuando se procesa un cliente nuevo con una hoja en blanco, el script de sincronización (`.output/scripts/sync_to_sheets.py`) aprovisiona y configura automáticamente:
1. **Creación de Pestaña:** Crea la pestaña `Calendario` si no existe.
2. **Encabezado Institucional:** Fila 1 con fondo azul marino (`#1B365D`), texto blanco en negrita `Roboto 11pt`, centrado y fila congelada (*freeze header*).
3. **Zebra Striping:** Filas alternadas con fondo sutil `#F8FAFC` para máxima legibilidad.
4. **Data Validation (Menús Desplegables Nativos):**
   - **Columna L (`Estado`):** Lista con `Pendiente, Chequeado, Aprobado, Rechazado, Publicado`.
   - **Columna M (`Estado de Diseño`):** Lista con `Pendiente, Realizado, Trabado`.
5. **Formato Condicional Exclusivo por Celda:**
   - Regla aplicada **únicamente sobre el rango `M2:M`** para colorear individualmente la celda según su estado (Verde / Rojo / Amarillo).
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
5. Redactar respetando rigurosamente las **15 columnas oficiales**.

### Paso 5: Generación de Notas Estratégicas al Pie
Al final del archivo `.md`, incluir siempre:
- **📈 Tendencias del Rubro & Redes Sociales**
- **🔍 Análisis de Competencia & Oportunidades**
- **💡 Sugerencias Profesionales para el Próximo Mes**

### Paso 6: Persistencia Exclusiva en Markdown (`.md`)
1. Guardar en `.output/Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md`.
2. Prohibido guardar `.csv` en disco; la persistencia es 100% Markdown.

### Paso 7: Aprovisionamiento y Sincronización Automática a Google Sheets
1. Ejecutar el comando del script:
   ```bash
   python .output/scripts/sync_to_sheets.py <SPREADSHEET_ID_O_URL> .output/Marketing/[NombreCliente]/[NombreCliente]_[Año]_[Mes].md Calendario
   ```
2. El script volcará la estructura completa de 15 columnas, creará la pestaña si es un cliente nuevo, aplicará los estilos premium, configurará los dos selectores desplegables y el formato condicional por celda de forma totalmente desatendida.

### Paso 8: Estructura de Assets y Google Slides en Google Drive
1. **Jerarquía en Drive (Carpeta Raíz `ID: 18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH`):**
   - Carpeta Cliente: `{CLIENTE}/`
   - Carpeta Período: `{CLIENTE}/{YYYY}-{MM}/`
   - Documento de Presentación: `{CLIENTE} - Calendario {MES} {AÑO} RRSS.gslides`
   - Subcarpetas de Piezas: `{YYYY}-{MM}_{NUMERO DE PIEZA}/` (ej: `2026-09_01/`, `2026-09_02/`...).
   - **Subcarpeta de Versión Obligatoria:** `v{NNN}/` (ej: `v001/`, `v002/`...).
   - **Regla de Selección:** Al armar Google Slides se toma siempre por defecto la versión más reciente (`vNNN` más alto).
2. Consultar la habilidad [`google-slides`](file:///.agents/skills/google-slides/SKILL.md) para la generación automatizada de las diapositivas ejecutivas.
