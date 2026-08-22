import os
import sys
import json
import re
import gspread
from google.oauth2.credentials import Credentials

SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN_PATH = os.path.join(BASE_DIR, 'tokens', 'google_token.json')

def parse_markdown_table(md_filepath):
    """Extrae y parsea tablas de archivos Markdown (.md) directamente en memoria."""
    rows = []
    if not os.path.exists(md_filepath):
        print(f"Error: Archivo Markdown no encontrado en {md_filepath}")
        return rows

    with open(md_filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    for line in lines:
        stripped = line.strip()
        if stripped.startswith('|') and stripped.endswith('|'):
            if re.match(r'^\|[\s:-|-]+\|$', stripped):
                continue
            cells = [cell.strip() for cell in stripped.split('|')[1:-1]]
            if cells:
                rows.append(cells)

    return rows

def apply_premium_formatting(worksheet, num_rows, num_cols):
    """Aplica formato visual estético profesional a la pestaña de Google Sheets."""
    print("Aplicando formato estético premium a la pestaña de Google Sheets...")
    
    # 1. Congelar fila de encabezado
    try:
        worksheet.freeze(rows=1)
    except Exception as e:
        print(f"Aviso congelando filas: {e}")

    # 2. Formato del Encabezado (Fila 1) - Azul Marino Oscuro / Texto Blanco Negrita
    header_format = {
        "backgroundColor": {"red": 0.105, "green": 0.211, "blue": 0.364},  # #1B365D
        "textFormat": {
            "foregroundColor": {"red": 1.0, "green": 1.0, "blue": 1.0},
            "bold": True,
            "fontSize": 11,
            "fontFamily": "Roboto"
        },
        "horizontalAlignment": "CENTER",
        "verticalAlignment": "MIDDLE",
        "wrapStrategy": "WRAP"
    }

    worksheet.format(f"A1:{chr(64 + num_cols)}1", header_format)

    # 3. Formato de las Celdas de Datos (Filas 2 a N)
    if num_rows > 1:
        data_range = f"A2:{chr(64 + num_cols)}{num_rows}"
        
        # Ajuste de texto (Wrap) y Alineación Vertical centrada
        body_format = {
            "textFormat": {
                "fontSize": 10,
                "fontFamily": "Roboto"
            },
            "verticalAlignment": "MIDDLE",
            "wrapStrategy": "WRAP"
        }
        worksheet.format(data_range, body_format)

        # Centrar columnas cortas (ID, Fecha, Formato, Pilar, Origen)
        try:
            worksheet.format(f"A2:A{num_rows}", {"horizontalAlignment": "CENTER"})
            worksheet.format(f"B2:B{num_rows}", {"horizontalAlignment": "CENTER"})
            worksheet.format(f"D2:F{num_rows}", {"horizontalAlignment": "CENTER"})
        except Exception:
            pass

        # Formato Zebra Striping (Filas alternadas sutiles #F8FAFC)
        for r in range(2, num_rows + 1):
            if r % 2 == 0:
                row_bg = {"backgroundColor": {"red": 0.972, "green": 0.980, "blue": 0.988}} # #F8FAFC
                try:
                    worksheet.format(f"A{r}:{chr(64 + num_cols)}{r}", row_bg)
                except Exception:
                    pass

    # 4. Ajustar auto-ancho de columnas
    try:
        worksheet.columns_auto_resize(0, num_cols)
    except Exception as e:
        print(f"Aviso en auto-resize: {e}")

def sync_md_to_sheet(spreadsheet_id, md_filepath, sheet_name='Calendario'):
    if not os.path.exists(TOKEN_PATH):
        print(f"Error: Token de autorizacion no encontrado en {TOKEN_PATH}.")
        sys.exit(1)

    creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
    gc = gspread.authorize(creds)

    print(f"Abriendo Google Sheet con ID: {spreadsheet_id}")
    spreadsheet = gc.open_by_key(spreadsheet_id)

    try:
        worksheet = spreadsheet.worksheet(sheet_name)
        print(f"Pestaña '{sheet_name}' encontrada.")
    except gspread.exceptions.WorksheetNotFound:
        print(f"Pestaña '{sheet_name}' no encontrada. Creandola...")
        worksheet = spreadsheet.add_worksheet(title=sheet_name, rows="100", cols="20")

    rows = parse_markdown_table(md_filepath)

    if not rows:
        print(f"No se encontraron tablas validas en el archivo Markdown {md_filepath}.")
        sys.exit(1)

    print(f"Limpiando pestaña '{sheet_name}' y volcando {len(rows)} filas de Markdown...")
    worksheet.clear()
    worksheet.update(values=rows, range_name='A1')

    # Aplicar diseño estético profesional
    num_cols = len(rows[0])
    num_rows = len(rows)
    apply_premium_formatting(worksheet, num_rows, num_cols)

    print(f"[OK] Sincronizacion y formateo estetico completados con exito en la pestaña '{sheet_name}'.")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: python sync_to_sheets.py <SPREADSHEET_ID_O_URL> <RUTA_MD> [NOMBRE_PESTAÑA]")
        sys.exit(1)

    input_id = sys.argv[1]
    md_file = sys.argv[2]
    target_sheet = sys.argv[3] if len(sys.argv) > 3 else 'Calendario'

    if "spreadsheets/d/" in input_id:
        spreadsheet_id = input_id.split("spreadsheets/d/")[1].split("/")[0]
    else:
        spreadsheet_id = input_id

    sync_md_to_sheet(spreadsheet_id, md_file, target_sheet)
