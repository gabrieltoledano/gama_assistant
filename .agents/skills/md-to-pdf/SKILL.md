---
name: md-to-pdf
description: Procedimiento para compilar y convertir cualquier documento Markdown (.md) a formato PDF profesional bajo demanda.
---

# Skill: Markdown to PDF (Compilador de Documentos a PDF)

## Objetivo
Permitir la generación bajo demanda de archivos PDF profesionales a partir de cualquier archivo Markdown (`.md`) existente en el espacio de trabajo (auditorías SEO, presupuestos, notas técnicas o calendarios de marketing).

---

## 🛠️ Herramienta y Script de Conversión

La conversión se realiza mediante el motor local en Python ubicado en:
📁 [`.output/scripts/md_to_pdf.py`](file:///.output/scripts/md_to_pdf.py)

El script utiliza el motor headless del navegador instalado (Google Chrome o Microsoft Edge) para garantizar un renderizado tipográfico limpio, tablas sin desbordes, formato A4 con márgenes adecuados y compatibilidad total con emojis y código.

---

## 🚀 Procedimiento de Ejecución Paso a Paso

1. **Identificar el archivo Markdown de origen:**
   - Verificar la ruta del archivo `.md` solicitado por el usuario (ej: `.output/SEO/2026-09-18_seo_cliente.md`).

2. **Ejecutar la conversión por consola:**
   ```bash
   python .output/scripts/md_to_pdf.py "ruta/al/archivo.md"
   ```
   *Opcional: Si se desea una ruta o nombre de salida específico:*
   ```bash
   python .output/scripts/md_to_pdf.py "ruta/al/archivo.md" -o "ruta/al/destino.pdf"
   ```

3. **Verificación y Entrega:**
   - Validar que el archivo `.pdf` resultante exista en disco y no esté vacío.
   - Proveer al usuario el enlace markdown directo al archivo PDF generado.
