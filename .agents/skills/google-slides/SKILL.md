---
name: google-slides
description: Procedimiento estandarizado para generar presentaciones ejecutivas de informes de campañas y calendarios de redes sociales en Google Slides, sincronizando automáticamente copys, metadatos y piezas gráficas (estáticas y carruseles) alojadas en Google Drive.
---

# Skill: Google Slides (Informes Visuales y Presentaciones de Campaña)

## Objetivo
Generar presentaciones profesionales en **Google Slides** listas para presentar a clientes comerciales, que exhiban la grilla de contenidos mensuales, previsualización de piezas gráficas (estáticas y carruseles múltiples), ganchos (hooks), textos persuasivos (copys), hashtags, llamados a la acción (CTAs) y secuencias de Stories estratégicas.

---

## 🏗️ Arquitectura de Autenticación & Acceso a Google Workspace

Las operaciones sobre Google Slides y Google Drive se realizan mediante **OAuth2 User Authorization** utilizando las credenciales y tokens almacenados en:
- **Tokens:** `.output/Tokens/google_token.json`
- **Client Secrets:** `.output/Tokens/client_secret.json`
- **Módulo Centralizado:** `.output/Scripts/auth_google.py`
- **Alcances (*Scopes*) Requeridos:**
  ```python
  SCOPES = [
      'https://www.googleapis.com/auth/presentations', # Crear y editar diapositivas
      'https://www.googleapis.com/auth/drive',         # Acceso a carpetas y assets
      'https://www.googleapis.com/auth/spreadsheets',  # Sincronización de planillas
      'https://www.googleapis.com/auth/documents'      # Documentos de texto
  ]
  ```

---

## 📁 Estándar Oficial de Carpetas & Nomenclatura en Google Drive

Toda presentación y asset visual de Marketing debe estructurarse obligatoriamente bajo la siguiente jerarquía dentro de Google Drive:

- **Ruta Absoluta en Drive:** `Mi unidad/GamaDigital/Marketing/{CLIENTE}/{YYYY}-{MM}/` (o `G:\Mi unidad\GamaDigital\Marketing\{CLIENTE}\{YYYY}-{MM}\`)
- **Carpeta Raíz de Marketing (Drive ID):** `18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH` (`https://drive.google.com/open?id=18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH&usp=drive_fs`).
- **Estructura de Directorios por Cliente, Período, Pieza y Versión:**
  ```text
  📁 Mi unidad/GamaDigital/Marketing/ (ID: 18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH)
  └── 📁 {CLIENTE} (Ej: Rapa - ID: 1yhIwHJ-2bjkvntIAfWVSaUmsOPsaWdWW)
      └── 📁 {YYYY}-{MM} (Ej: 2026-09 - ID: 1zmFfxQWxzx2HhoW8otCoq8UKZl1ciQKW)
          ├── 📊 {CLIENTE} - Calendario {MES} {AÑO} RRSS.gslides (Ej: RAPA - Calendario Septiembre 2026 RRSS.gslides)
          ├── 📁 {YYYY}-{MM}_{NUMERO DE PIEZA} (Ej: 2026-09_01/)
          │   └── 📁 v{VERSION} (Ej: v001/) -> Imagen/es o video/s de la pieza 01 versión 1
          ├── 📁 {YYYY}-{MM}_{NUMERO DE PIEZA} (Ej: 2026-09_02/)
          │   ├── 📁 v001/ -> Versión anterior
          │   └── 📁 v002/ -> Última versión disponible (utilizada para armar slides)
          ├── 📁 {YYYY}-{MM}_{NUMERO DE PIEZA} (Ej: 2026-09_03/)
          │   └── 📁 v001/
          └── 📁 ...
  ```

### Reglas de Ubicación, Versionado y Nomenclatura Obligatorias:
1. **Ubicación de la Presentación de Google Slides:**
   - Debe guardarse **exclusivamente dentro de la carpeta del período correspondiente**: `{CLIENTE}/{YYYY}-{MM}/` (ej: `Rapa/2026-09/`).
   - Nomenclatura del archivo: `{CLIENTE} - Calendario {MES} {AÑO} RRSS.gslides`
   - *Ejemplo:* `RAPA - Calendario Septiembre 2026 RRSS.gslides`
2. **Sincronización con Google Sheets:**
   - Los copys, fechas, formatos y metadatos se leen directamente desde la pestaña `Cal MM-YY` de Google Sheets del cliente.
   - El enlace de la presentación creada/actualizada se registra en el perfil del cliente (`.output/Clientes/[Cliente].md`) y en Google Drive.
3. **Subcarpetas de Piezas y Versionado (`vNNN`):**
   - La penúltima carpeta corresponde a la fecha y número de pieza: `{YYYY}-{MM}_{NUMERO DE PIEZA}` (ej: `2026-09_02/`).
   - **Subcarpeta de Versión Obligatoria:** Dentro de cada carpeta de pieza se organizan subcarpetas de versión con formato `v{NNN}` (ej: `v001/`, `v002/`, `v003/`).
   - **Regla de Selección Automática en Google Slides:** Al generar o actualizar la presentación de Google Slides, **se debe seleccionar SIEMPRE la última versión disponible** (la subcarpeta `vNNN` con el número más alto) de cada pieza, salvo que el usuario especifique explícitamente utilizar una versión anterior.
   - Adentro contendrán la/s imagen/es (PNG/JPG) o video/s finales de esa versión.

---

## 🏛️ Estructura Estándar de la Presentación de Campaña

Toda presentación de informe mensual para clientes debe componerse de las siguientes secciones estructuradas:

### 1. Diapositiva 1: Portada Ejecutiva (Dark/Brand Theme)
- Fondo oscuro institucional (`#0A1931` o color primario de marca).
- Título principal: `[CLIENTE] | CALENDARIO EDITORIAL - [MES AÑO]`.
- Subtítulo: Cantidad de piezas de feed + historias interactivas.
- Metadatos: Canales destino (Instagram, Facebook, LinkedIn), Agencia preparadora y fecha de emisión.

### 2. Diapositiva 2: Vista General del Feed (Overview)
- Cuadrícula o tira horizontal con las miniaturas (*thumbnails*) de todas las piezas gráficas del mes.
- Tarjeta debajo de cada miniatura con: N° de Pieza, Fecha programada, Título temático y Pilar de contenido.
- Resumen inferior de la estrategia de Historias (Stories).

### 3. Diapositivas 3 a N: Detalle de Cada Pieza Gráfica
- **Header Superior & Botón de Recurso:**
  - Título estructurado: `PIEZA {N} ({FECHA}) - {FORMATO}` y subtítulo de pilar.
  - **Botón a Carpeta en Google Drive (Obligatorio):** Ubicado en el extremo superior derecho del header (`X: 6,772,000 EMU`, `Y: 260,000 EMU`, ancho `2,000,000 EMU`, alto `420,000 EMU`) con texto `"📁 Ver en Drive ↗"` e hipervínculo directo al URL de la carpeta del asset en Drive registrado en el Google Sheet (`Link Recurso Drive`).
- **Columna Izquierda (Visual / Mockup / Placeholder):**
  - **Piezas Estáticas:** Imagen PNG en alta resolución (`3,450,000 x 3,450,000 EMU` / cuadrado 1:1 o 4:5).
  - **Carruseles (2 placas):** 2 imágenes lado a lado (`1,700,000 x 1,700,000 EMU` c/u).
  - **Carruseles (3 placas):** 3 láminas horizontales en proporción cuidada (ej: `1,100,000 x 1,375,000 EMU` para 4:5).
  - **Carruseles (4 placas):** Cuadrícula 2x2 (`1,700,000 x 1,700,000 EMU` c/u).
  - **Stories (Formato Vertical 9:16):** Imágenes verticales secuenciales (`1,650,000 x 2,933,333 EMU` c/u en secuencias dobles).
  - **Regla Estricta para Stories (Mockups Demo):** En piezas tipo `Story`, si en el repositorio de Drive existen versiones con el sufijo `_demo` (ej: `2026-11_01_..._demo_v001_01.png`), **es obligatorio usar prioritariamente las imágenes `_demo`**, ya que contienen la demostración visual real de cómo quedan insertadas las encuestas, trivias y stickers en Instagram.
  - **Reels / Videos:** Imagen del poster (`vNNN_poster.png`) en alta resolución.
  - **Reels / Piezas Sin Asset Gráfico (Esperando Material o En Proceso):** Tarjeta contenedora institucional con ícono/titular descriptivo y badge visible *"⏳ ESTADO: EN PROCESO DE PRODUCCIÓN"* o *"⏳ ESPERANDO MATERIAL AUDIOVISUAL"*.
- **Columna Derecha (Card de Información Editorial):**
  - Tarjeta rectangular limpia (`shapeType: 'RECTANGLE'`) con fondo `#FAFCFF` y borde sutil `#D9E1EB` (1pt).
  - Encabezado: Fecha sugerida, Pilar de contenido, Redes destino y Formato.
  - 🎯 **Gancho / Hook**
  - 📝 **Copywriting Persuasivo Estructurado** *(Para publicaciones de Feed / Reels)* ó **Estructura Interactiva & Stickers** *(Para Stories: sin bloque de copy de texto, resaltando stickers, encuestas o enlaces)*.
  - 🏷️ **Hashtags Oficiales**
  - 👉 **CTA Comercial** (WhatsApp, Bio, Sitio Web, Visita a local).

### 4. Diapositiva N+1: Estrategia de Historias (Stories)
- Desglose de 2 secuencias de stories estratégicas (Story 1 a 4).
- Objetivos de interacción: Stickers interactivos, encuestas, enlaces directos y filtros de compra.

### 5. Diapositiva Final: Próximos Pasos & Cronograma
- Flujo de validación con el cliente.
- Días y franjas horarias sugeridas para programación.
- Novedades y foco temático para el mes siguiente.
- Datos de contacto y mesa de ayuda.

---

## 🎨 Especificaciones Técnicas & Dimensiones (Google Slides API)

- **Formato de Pantalla:** Panorámico 16:9 (`width: 9,144,000 EMU`, `height: 5,143,500 EMU`).
- **Geometría de Tarjetas (Cards) & Cajas de Texto:** Utilizar estrictamente `shapeType: 'RECTANGLE'` con esquinas rectas limpias y un borde sutil (`#D9E1EB`, 1pt / 10,000 EMU). **Prohibido el uso de `ROUND_RECTANGLE` estándar**, ya que su radio de curvatura por defecto en Google Slides es excesivamente amplio, deforma el aspecto ejecutivo y resta área útil al texto.
- **Botón de Enlace a Drive en Header:**
  - Posición: `X: 6,772,000 EMU`, `Y: 260,000 EMU`, `Ancho: 2,000,000 EMU`, `Alto: 420,000 EMU`.
  - Forma: `shapeType: 'RECTANGLE'`.
  - Color: Fondo `#0A1931` (Navy) o `#005A9C` (Blue), texto blanco `#FFFFFF`, tipografía `8.5pt Montserrat Bold`, centrado vertical (`contentAlignment: 'MIDDLE'`) y horizontal (`alignment: 'CENTER'`).
  - Hipervínculo: `link: {'url': drive_url}` en `updateTextStyle`.
- **Dimensiones de Columnas (Diapositivas de Pieza):**
  - Columna Izquierda (Mockup / PNG): Ancho `3,450,000 EMU`, Alto `3,450,000 EMU` (X: `372,000 EMU`, Y: `950,000 EMU`).
  - Columna Derecha (Card Editorial): Ancho `4,620,000 EMU`, Alto `3,900,000 EMU` (X: `4,150,000 EMU`, Y: `950,000 EMU`).
- **Paleta Cromática Sugerida:**
  - Azul Marino Oscuro / Navy: `#0A1931` (RGB: `0.04, 0.10, 0.20`)
  - Azul Primario / Accent: `#005A9C` (RGB: `0.00, 0.35, 0.65`)
  - Naranja / Alerta Comercial: `#F26522` (RGB: `0.95, 0.40, 0.10`)
  - Fondo de Diapositiva: `#F4F7FA` (RGB: `0.96, 0.97, 0.98`)
  - Fondo de Tarjetas: `#FAFCFF` (RGB: `0.98, 0.99, 1.00`)
  - Borde Sutil: `#D9E1EB` (RGB: `0.85, 0.88, 0.92`)
- **Jerarquía Tipográfica & Legibilidad:**
  - Títulos de Diapositiva: `15pt Montserrat Bold`.
  - Badges y Metadatos superiores: `10pt Montserrat Bold` (`#F26522`).
  - Encabezados de Sección (🎯 GANCHO, 📝 COPY, 🏷️ HASHTAGS, 👉 CTA): `9pt Montserrat Bold`.
  - Cuerpo del Texto y Copys Persuasivos: `8pt Roboto Regular` (garantiza que textos extensos, emojis y llamadas a la acción queden holgados dentro de la tarjeta sin desbordes ni solapamientos).

---

## 🛠️ Inserción de Imágenes desde Google Drive

Para insertar imágenes alojadas en Google Drive dentro de Google Slides vía API:
1. Asegurar permiso público de lectura al archivo:
   ```python
   drive_service.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
   ```
2. Utilizar el endpoint directo de renderizado de Google User Content:
   ```python
   image_url = f'https://lh3.googleusercontent.com/d/{file_id}'
   ```
3. Ejecutar la operación `createImage` en el batch update de la presentación.

---

## 🚀 Procedimiento de Ejecución Paso a Paso

1. **Lectura de la Grilla Editorial:**
   Consultar el archivo `.output/Marketing/[Cliente]/[Cliente]_[Año]_[Mes].md`.
2. **Localización y Mapeo de Assets Gráficos:**
   - Ubicar la carpeta del cliente y del mes dentro de la raíz de Marketing (`ID: 18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH`):
     `{CLIENTE}/{YYYY}-{MM}/` (Ej: `Rapa/2026-09/`).
   - Ubicar la subcarpeta de cada pieza: `{YYYY}-{MM}_{NUMERO DE PIEZA}/` (Ej: `2026-09_01/`, `2026-09_02/`).
   - **Selección de Versión:** Inspeccionar las subcarpetas `vNNN/` (ej: `v001/`, `v002/`) y seleccionar **automáticamente la última versión disponible** (la de mayor numeración), salvo indicación en contrario. Extraer los IDs de Drive de sus imágenes/videos.
3. **Generación o Actualización de Presentación:**
   - Buscar o crear el archivo `{CLIENTE} - Calendario {MES} {AÑO} RRSS.gslides` dentro de `{CLIENTE}/{YYYY}-{MM}/`.
   - Ejecutar el script generador de diapositivas en `.output/Scripts/`:
     ```bash
     python .output/Scripts/generate_rapa_slides.py
     ```
4. **Edición Quirúrgica de Presentaciones Existentes:**
   - Para cambios puntuales de assets o textos en presentaciones ya creadas, **NO redibujar ni vaciar la presentación**.
   - Utilizar las operaciones quirúrgicas disponibles en el servidor MCP o vía API:
     - `replaceImage`: Reemplazar la imagen manteniendo la posición y escala original del elemento sin alterar el slide.
     - `replaceAllText` o `deleteText` + `insertText`: Actualizar fechas, copys o metadatos únicamente en sus rangos específicos.
5. **Manejo de Errores, UTF-16 y Limpieza Automática:**
   - Utilizar siempre `utf16_len()` y segmentación estructurada de textos para evitar desfases tipográficos producidos por emojis.
   - Validar que los `shapeType` utilicen enums válidos de la API (`ROUND_RECTANGLE`, `RECTANGLE`, `TEXT_BOX`).
   - En caso de error durante el `batchUpdate`, el script debe capturar la excepción y limpiar borradores inconsistentes.
6. **Entrega:**
   Entregar el enlace directo en modo edición (`https://docs.google.com/presentation/d/[ID]/edit`) para revisión del cliente o equipo de cuentas.

