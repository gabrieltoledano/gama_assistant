---
name: rrss-report
description: Procedimiento estandarizado para generar informes mensuales de rendimiento y métricas de redes sociales (Instagram y Facebook) en Google Slides, diferenciando clientes de Roig Digital (clonación con branding) y clientes directos (plantilla propia en carpeta de materiales).
---

# Skill: Informes Mensuales de Redes Sociales (RRSS Report)

## Objetivo
Generar y presentar informes mensuales ejecutivos de métricas y rendimiento en redes sociales (Instagram y Facebook) en **Google Slides**, consolidando crecimiento de audiencia, alcance, impresiones, demografía de público, estadísticas de contenido y piezas gráficas destacadas, con comparativas cuantitativas contra el mes anterior.

---

## 🏢 Regla de Negocio Crítica: Origen de la Cuenta / Cliente

Antes de crear o ubicar cualquier informe, se debe verificar el perfil del cliente en `.output/Clientes/[Cliente].md` (o fallback legacy `.output/Marketing/[Cliente]/profile.md`):

### 1. Clientes gestionados para Roig Digital (Ej: RAPA SACIF)
* **Modalidad de Creación:** **CLONACIÓN OBLIGATORIA** del informe del mes inmediato anterior (ej: clonar Agosto para generar Septiembre).
* **Branding e Identidad:** Mantener estrictamente el branding, tipografías, colores, íconos y **logo institucional de Roig Digital** (incluyendo el cierre `www.roigdigital.com`).
* **Ubicación en Google Drive:** Debe crearse y alojarse **en la misma carpeta del período mensual correspondiente** donde reside la presentación de calendario (`Mi unidad/GamaDigital/Marketing/{CLIENTE}/{YYYY}-{MM}/`), conviviendo ambos archivos (`.gslides`) en el mismo directorio.
* **Nomenclatura Oficial:** `[CLIENTE] - Reporte Orgánico RRSS [Mes] [Año]` *(Ej: `RAPA - Reporte Orgánico RRSS Septiembre 2026`)*.

### 2. Clientes directos de Gama Digital
* **Modalidad de Creación:** Generación con **plantilla/diseño propio** de Gama Digital.
* **Branding e Identidad:** Identidad visual de la marca del cliente combinada con el sello de Gama Digital.
* **Ubicación en Google Drive:** Debe crearse y alojarse dentro de la **carpeta del período mensual** correspondiente, en el mismo directorio donde reside la presentación de calendario (`Mi unidad/GamaDigital/Marketing/{CLIENTE}/{YYYY}-{MM}/`).

---

## 📊 Fuentes de Datos & Extracción de Métricas

Para generar el reporte se consolidan tres fuentes, organizadas localmente bajo la ruta `.output/Marketing/[Cliente]/assets/[YYYY-MM]/`:

1. **Publicaciones de Facebook (CSV):**
   - Exportado desde Meta Business Suite > *Estadísticas > Contenido > Exportar datos (Pestaña Facebook)*.
   - Guardar en `.output/Marketing/[Cliente]/assets/[YYYY-MM]/`.
   - Columnas clave: Título/Descripción, Visualizaciones, Alcance, Reacciones, Comentarios, Compartidos, Total de clics.
2. **Publicaciones de Instagram (CSV):**
   - Exportado desde Meta Business Suite > *Estadísticas > Contenido > Exportar datos (Pestaña Instagram)*.
   - Guardar en `.output/Marketing/[Cliente]/assets/[YYYY-MM]/`.
   - Columnas clave: Descripción, Visualizaciones, Alcance, Me gusta, Comentarios, Compartidos, Guardados.
3. **Público y Demografía (Capturas o Datos):**
   - Capturas oficiales desde Meta Business Suite > *Estadísticas > Público*:
     - **Facebook:** `Público.png` (Seguidores totales, % Hombres/Mujeres, edades predominantes, principales ciudades y países).
     - **Instagram:** `Público_IG.png` (Seguidores totales de IG, distribución etaria, top ciudades).
   - Guardar en `.output/Marketing/[Cliente]/assets/[YYYY-MM]/`.
4. **Métricas de Cuenta & Resumen:**
   - Visualizaciones totales, alcance pago vs. orgánico, seguidores netos ganados/perdidos (follows/unfollows) y visitas al perfil.

### Guía rápida de extracción en Meta Business Suite (paso a paso para el usuario)
1. **Destrabar fechas:** En `Estadísticas → Resultados`, fijar el rango del mes cerrado (`01` al `30/31`) y volver a `Resumen` (hereda el rango).
2. **Resumen (2 capturas):** En `Estadísticas → Resumen`, sacar captura de las tarjetas de *Rendimiento* para **Instagram** y otra cambiando el selector a **Facebook**.
3. **Público (2 capturas):** En `Estadísticas → Público`, sacar captura de pantalla completa (Seguidores, Edad/sexo, Principales ciudades y países) para **Instagram** y otra para **Facebook** (no requiere rango de fechas).
4. **Contenido Instagram (2 CSV):** En `Estadísticas → Contenido → Exportar datos`: pestaña **Instagram**, rango del mes, `Publicado` / `Total` / `Publicación` / `Fecha de creación` → exportar **Publicaciones** e **Historias** por separado.
5. **Contenido Facebook (CSV o captura):** Si la página aparece en el modal de *Exportar datos*, bajar el CSV de Facebook; si no aparece, filtrar por **Facebook** en la tabla de `Estadísticas → Contenido` y sacar captura de la lista del mes.

---

## 🏛️ Estructura Estándar del Informe (11 Diapositivas)

1. **Slide 1: Portada Ejecutiva**
   - Título: `[CLIENTE] - Reporte [Mes Año]`
   - Fondo institucional y logotipo corporativo.
2. **Slide 2: Resumen Instagram (`@[cuenta]`)**
   - Público total, follows y unfollows del mes.
   - Alcance total (% anuncios) vs. mes anterior.
   - Total interacciones vs. mes anterior.
3. **Slide 3: Demografía Instagram**
   - Captura/gráficos de distribución por edad, sexo y principales ciudades (`Público_IG.png`).
4. **Slide 4: Estadísticas de Contenido Instagram**
   - Desglose: Total contenidos, posts de feed, reels y stories.
   - Métricas acumuladas: Me gusta, comentarios, compartidos, guardados, toques en enlaces, visitas al perfil y alcance orgánico vs. mes anterior.
   - Tasa de Engagement % vs. mes anterior.
5. **Slide 5: Contenido Destacado Instagram (Top 3)**
   - 3 tarjetas con miniaturas en alta resolución de las piezas más vistas.
   - Métricas por pieza: Visualizaciones, alcance, likes, comentarios, compartidos y guardados.
6. **Slide 6: Contenido Destacado Instagram (Piezas Secundarias / Historias)**
   - Formatos adicionales (Reels, Stories interactivas o piezas técnicas) con sus métricas.
7. **Slide 7: Resumen Facebook (`/[pagina]`)**
   - Público total, follows y unfollows.
   - Alcance total vs. mes anterior.
   - Interacciones totales vs. mes anterior.
8. **Slide 8: Demografía Facebook**
   - Captura/gráficos oficiales de edad, sexo y principales ciudades (`Público.png`).
9. **Slide 9: Estadísticas de Contenido Facebook**
   - Total contenidos, posts, me gusta, compartidos, toques en enlaces, visitas al perfil y vistas orgánicas vs. mes anterior.
   - Engagement % vs. mes anterior.
10. **Slide 10: Contenido Destacado Facebook**
    - Miniatura de la pieza líder con sus visualizaciones, reacciones, comentarios y clics.
11. **Slide 11: Cierre Institucional**
    - Agradecimiento (`¡GRACIAS!`) y enlace web de la agencia correspondiente.

---

## ⚙️ Procedimiento de Ejecución Técnica (Python & Google Slides API)

1. **Subida de Assets de Audiencia a Drive:**
   - Subir `Público.png` y `Público_IG.png` a Drive y asignarles permisos de lectura pública (`role: 'reader'`, `type: 'anyone'`).
   - Obtener sus URLs directas: `https://lh3.googleusercontent.com/d/{file_id}`.
2. **Mapeo de Miniaturas de Piezas:**
   - Localizar en Google Drive las subcarpetas de las piezas del período (`{CLIENTE}/{YYYY}-{MM}/...`) y extraer el `file_id` de la última versión gráfica (`v002`, `v001`) para cada post destacado.
3. **Clonación / Creación en Carpeta Destino:**
   ```python
   # Para Roig Digital: clonar reporte anterior en la carpeta compartida
   copy_body = {'name': new_title, 'parents': [dest_folder_id]}
   new_file = drive_service.files().copy(fileId=source_pres_id, body=copy_body).execute()
   ```
4. **Actualización Quirúrgica en Lote (`batchUpdate`):**
   - Usar `replaceAllText` para meses y años.
   - Usar `deleteText` + `insertText` para actualizar números de seguidores, variaciones y badges.
   - Usar `replaceImage` con `imageReplaceMethod: 'CENTER_INSIDE'` para reemplazar gráficos de audiencia y miniaturas de piezas gráficas sin descalibrar el layout.
5. **Persistencia y Registro:**
   - Registrar el link en `.output/Marketing/[Cliente]/profile.md`.
