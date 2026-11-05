import os
import sys
from auth_google import get_gspread_client

def pull_sheet_to_md(spreadsheet_id, target_md_path, sheet_name='Calendario'):
    gc = get_gspread_client()
    sh = gc.open_by_key(spreadsheet_id)
    ws = sh.worksheet(sheet_name)
    data = ws.get_all_values()

    out = []
    out.append('# 📅 Calendario Editorial de Contenidos - RAPA SACIF (Septiembre 2026)\n')
    out.append('- **Cliente:** RAPA SACIF')
    out.append('- **Período:** Septiembre 2026')
    out.append('- **Cuota Objetivo:** 7 publicaciones principales de feed + 2 Stories estratégicas (placa única)')
    out.append('- **Tono de Voz:** Voseo argentino serio, profesional y técnico ("vos", "tu camión", "consultanos", "escribinos").')
    out.append('- **Canales:** Instagram, Facebook, LinkedIn.')
    out.append('- **Presentación Google Slides:** [RAPA - Calendario Septiembre 2026 RRSS](https://docs.google.com/presentation/d/17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ/edit)')
    out.append('- **Ruta en Google Drive:** `Mi unidad/GamaDigital/Marketing/Rapa/2026-09/RAPA - Calendario Septiembre 2026 RRSS.gslides` (Carpeta ID: `1zmFfxQWxzx2HhoW8otCoq8UKZl1ciQKW`)\n')
    out.append('---\n')
    out.append('## 📋 Grilla de Publicaciones Planificadas\n')

    for r in data[1:]:
        if not any(r):
            continue
        id_val = r[0] if len(r) > 0 else '-'
        fecha = r[1] if len(r) > 1 else '-'
        red = r[2] if len(r) > 2 else '-'
        formato = r[3] if len(r) > 3 else '-'
        pilar = r[4] if len(r) > 4 else '-'
        origen = r[5] if len(r) > 5 else '-'
        hook = r[6] if len(r) > 6 else '-'
        arte = r[7].replace('\n', ' ') if len(r) > 7 else '-'
        copy = r[8].replace('\n', ' ') if len(r) > 8 else '-'
        hashtags = r[9] if len(r) > 9 else '-'
        cta = r[10] if len(r) > 10 else '-'
        estado = r[11] if len(r) > 11 else 'Pendiente'
        diseno = r[12] if len(r) > 12 else 'Pendiente'
        drive = r[13] if len(r) > 13 else '-'
        pub = r[14] if len(r) > 14 else '-'

        out.append(f'### 📌 Publicación {id_val} ({fecha}) - {formato}')
        out.append(f'- **ID:** {id_val}')
        out.append(f'- **Fecha Sugerida:** {fecha}')
        out.append(f'- **Red Social:** {red}')
        out.append(f'- **Formato:** {formato}')
        out.append(f'- **Pilar de Contenido:** {pilar}')
        out.append(f'- **Origen:** {origen}')
        out.append(f'- **Gancho (Hook):** {hook}')
        out.append(f'- **Indicación Visual / Arte:** {arte}')
        out.append(f'- **Copy:** {copy}')
        out.append(f'- **Hashtags:** {hashtags}')
        out.append(f'- **CTA:** {cta}')
        out.append(f'- **Estado:** {estado}')
        out.append(f'- **Estado de Diseño:** {diseno}')
        out.append(f'- **Link Recurso Drive:** {drive}')
        out.append(f'- **Link Publicación:** {pub}')
        out.append('\n---\n')

    out.append('## 📱 Especificación de Stories (Placa Única)\n')
    out.append('### 📸 Story 03 (16/09/2026): "¿Querés que te coticemos más rápido?"')
    out.append('- **Formato:** Placa vertical única 9:16.')
    out.append('- **Estructura Visual:** Cabecera con isotipo RAPA, titular *"¿QUERÉS QUE TE COTICEMOS MÁS RÁPIDO?"*, checklist visual con los 5 datos clave (*Marca, Modelo, Año, Nro de motor, Código o foto de la pieza*) y Sticker interactivo de *"Escribinos y te ayudamos"* con enlace directo a WhatsApp.\n')
    out.append('---\n')
    out.append('### 📸 Story 05 (21/09/2026): "Encuesta de Líneas: ¿Qué repuestos estás buscando?"')
    out.append('- **Formato:** Placa vertical única 9:16.')
    out.append('- **Estructura Visual:** Gráfica técnica con logos de marcas y Sticker interactivo de encuesta con 4 opciones (`Motores Cummins`, `Motores MAN`, `Repuestos Ford`, `Repuestos VW`) + texto *"Votá y consultanos stock"*, con derivación al link de la bio.\n')
    out.append('---\n')
    out.append('## 📈 Tendencias del Rubro & Redes Sociales')
    out.append('- Las Stories de placa única con stickers de interacción y encuestas directas logran mayor agilidad en la captación de prospectos y consultas repuesteras por WhatsApp.')
    out.append('- El sector de transporte de carga en Argentina prioriza la disponibilidad inmediata de repuestos críticos y la reducción de tiempos muertos en taller.\n')
    out.append('## 🔍 Análisis de Competencia & Oportunidades')
    out.append('- Oportunidad clave identificada: Posicionamiento pionero en motores semiarmados y kits de embrague de importación propia frente a competidores que solo venden despieces individuales.\n')
    out.append('## 💡 Sugerencias Profesionales para el Próximo Mes (Octubre 2026)')
    out.append('- Integrar la efeméride sectorial del **05/10 - Día del Camino y de la Educación Vial** con foco en seguridad de frenos y dirección.')
    out.append('- Lanzar la segunda etapa de contenidos técnicos sobre rendimiento de la nueva línea de embragues RAPA.\n')

    with open(target_md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))

    print(f"MD sincronizado fielmente desde Google Sheets a {target_md_path}")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: python pull_sheet_to_md.py <SPREADSHEET_ID_O_URL> <RUTA_MD> [NOMBRE_PESTAÑA]")
        sys.exit(1)

    input_id = sys.argv[1]
    md_path = sys.argv[2]
    sheet_name = sys.argv[3] if len(sys.argv) > 3 else 'Cal 10-26'

    if "spreadsheets/d/" in input_id:
        spreadsheet_id = input_id.split("spreadsheets/d/")[1].split("/")[0]
    else:
        spreadsheet_id = input_id

    pull_sheet_to_md(spreadsheet_id, md_path, sheet_name)
