import os
import sys
import json
import re
from auth_google import get_gspread_client

FIELDS_16 = [
    'ID', 'Fecha Sugerida', 'Red Social', 'Formato', 'Pilar de Contenido',
    'Origen', 'Indicación Visual / Arte', 'Gancho (Hook)', 'Copy',
    'CTA', 'Hashtags', 'Estado', 'Estado de Diseño',
    'Link Recurso Drive', 'Link Publicación', 'Observaciones'
]

FIELD_ALIASES = {
    'id': 'ID',
    'fecha': 'Fecha Sugerida',
    'fecha sugerida': 'Fecha Sugerida',
    'red social': 'Red Social',
    'redes': 'Red Social',
    'formato': 'Formato',
    'pilar': 'Pilar de Contenido',
    'pilar de contenido': 'Pilar de Contenido',
    'origen': 'Origen',
    'gancho': 'Gancho (Hook)',
    'gancho (hook)': 'Gancho (Hook)',
    'hook': 'Gancho (Hook)',
    'indicacion visual / arte': 'Indicación Visual / Arte',
    'indicación visual / arte': 'Indicación Visual / Arte',
    'indicacion visual': 'Indicación Visual / Arte',
    'indicación visual': 'Indicación Visual / Arte',
    'arte': 'Indicación Visual / Arte',
    'copy': 'Copy',
    'hashtags': 'Hashtags',
    'cta': 'CTA',
    'estado': 'Estado',
    'estado de diseño': 'Estado de Diseño',
    'estado de diseno': 'Estado de Diseño',
    'link recurso drive': 'Link Recurso Drive',
    'recurso drive': 'Link Recurso Drive',
    'drive': 'Link Recurso Drive',
    'link publicacion': 'Link Publicación',
    'link publicación': 'Link Publicación',
    'publicacion': 'Link Publicación',
    'publicación': 'Link Publicación',
    'observaciones': 'Observaciones',
    'observacion': 'Observaciones',
    'observación': 'Observaciones',
    'notas': 'Observaciones',
    'tracking': 'Observaciones',
    'cambios': 'Observaciones'
}

def parse_markdown_table(md_filepath):
    """Extrae y parsea la grilla de publicaciones (.md), admitiendo formato tabla o formato lista/tarjeta."""
    if not os.path.exists(md_filepath):
        print(f"Error: Archivo Markdown no encontrado en {md_filepath}")
        return []

    with open(md_filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # 1. Intentar parsear como tabla Markdown tradicional
    table_rows = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('|') and stripped.endswith('|'):
            if re.match(r'^\|[\s:-|-]+\|$', stripped):
                continue
            cells = [cell.strip() for cell in stripped.split('|')[1:-1]]
            if cells:
                table_rows.append(cells)

    if len(table_rows) > 1:
        return table_rows

    # 2. Si no hay tabla, parsear formato de lista/bloques por renglón
    rows = [FIELDS_16]
    current_item = {}

    for line in lines:
        stripped = line.strip()
        if stripped.startswith('---') or re.match(r'^###?\s+.*(Publicaci[oó]n|ID|Pieza)', stripped, re.IGNORECASE):
            if 'ID' in current_item:
                row = [current_item.get(f, '-') for f in FIELDS_16]
                rows.append(row)
                current_item = {}

        m = re.match(r'^[-*]\s+\*\*([^*:]+):\*\*\s*(.*)$', stripped)
        if m:
            raw_key = m.group(1).strip().lower()
            val = m.group(2).strip()
            std_key = FIELD_ALIASES.get(raw_key)
            if std_key:
                current_item[std_key] = val

    if 'ID' in current_item:
        row = [current_item.get(f, '-') for f in FIELDS_16]
        rows.append(row)

    return rows

def apply_premium_formatting(worksheet, num_rows, num_cols, spreadsheet):
    """Aplica formato visual estético profesional y dropdowns de validación de datos."""
    print("Aplicando formato estético premium y selectores desplegables...")
    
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

        # Centrar columnas cortas (ID, Fecha, Formato, Pilar, Origen, Estado, Estado de Diseño, Links)
        try:
            worksheet.format(f"A2:A{num_rows}", {"horizontalAlignment": "CENTER"})
            worksheet.format(f"B2:B{num_rows}", {"horizontalAlignment": "CENTER"})
            worksheet.format(f"D2:F{num_rows}", {"horizontalAlignment": "CENTER"})
            worksheet.format(f"L2:M{num_rows}", {"horizontalAlignment": "CENTER"})
            worksheet.format(f"N2:O{num_rows}", {"horizontalAlignment": "CENTER"})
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

    # 5. Agregar menús desplegables (Data Validation) para Estado (Col L / 11) y Estado de Diseño (Col M / 12)
    sheet_id = worksheet.id
    requests = [
        # Limpiar cualquier validación previa residual en columnas de texto (A a K y N a Z)
        {
            "setDataValidation": {
                "range": {
                    "sheetId": sheet_id,
                    "startRowIndex": 0,
                    "endRowIndex": 100,
                    "startColumnIndex": 0,
                    "endColumnIndex": 11
                }
            }
        },
        {
            "setDataValidation": {
                "range": {
                    "sheetId": sheet_id,
                    "startRowIndex": 0,
                    "endRowIndex": 100,
                    "startColumnIndex": 13,
                    "endColumnIndex": 26
                }
            }
        },
        # Dropdown para 'Estado' (Columna L / index 11) -> Pendiente, Chequeado, Rechequear, Aprobado, Rechazado, Publicado
        {
            "setDataValidation": {
                "range": {
                    "sheetId": sheet_id,
                    "startRowIndex": 1,
                    "endRowIndex": num_rows,
                    "startColumnIndex": 11,
                    "endColumnIndex": 12
                },
                "rule": {
                    "condition": {
                        "type": "ONE_OF_LIST",
                        "values": [
                            {"userEnteredValue": "Pendiente"},
                            {"userEnteredValue": "Chequeado"},
                            {"userEnteredValue": "Rechequear"},
                            {"userEnteredValue": "Aprobado"},
                            {"userEnteredValue": "Rechazado"},
                            {"userEnteredValue": "Publicado"}
                        ]
                    },
                    "showCustomUi": True,
                    "strict": True
                }
            }
        },
        # Dropdown para 'Estado de Diseño' (Columna M / index 12) -> Pendiente, Realizado, Trabado
        {
            "setDataValidation": {
                "range": {
                    "sheetId": sheet_id,
                    "startRowIndex": 1,
                    "endRowIndex": num_rows,
                    "startColumnIndex": 12,
                    "endColumnIndex": 13
                },
                "rule": {
                    "condition": {
                        "type": "ONE_OF_LIST",
                        "values": [
                            {"userEnteredValue": "Pendiente"},
                            {"userEnteredValue": "Realizado"},
                            {"userEnteredValue": "Trabado"}
                        ]
                    },
                    "showCustomUi": True,
                    "strict": True
                }
            }
        },
        # Formato Condicional para Columna L ('Estado') y Columna M ('Estado de Diseño'):
        # --- COLUMNA L: ESTADO ---
        # 1. 'Chequeado' -> Lila suave / texto violeta
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 11,
                        "endColumnIndex": 12
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Chequeado"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.953, "green": 0.910, "blue": 1.0}, # #F3E8FF
                            "textFormat": {
                                "foregroundColor": {"red": 0.420, "green": 0.130, "blue": 0.660}, # #6B21A8
                                "bold": True
                            }
                        }
                    }
                },
                "index": 0
            }
        },
        # 2. 'Rechequear' -> Naranja / Ámbar pastel / texto naranja oscuro
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 11,
                        "endColumnIndex": 12
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Rechequear"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 1.0, "green": 0.894, "blue": 0.839}, # #FFE4D6
                            "textFormat": {
                                "foregroundColor": {"red": 0.761, "green": 0.255, "blue": 0.047}, # #C2410C
                                "bold": True
                            }
                        }
                    }
                },
                "index": 1
            }
        },
        # 3. 'Pendiente' -> Amarillo pastel / texto dorado
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 11,
                        "endColumnIndex": 12
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Pendiente"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.996, "green": 0.941, "blue": 0.796}, # #FEF0CB
                            "textFormat": {
                                "foregroundColor": {"red": 0.584, "green": 0.408, "blue": 0.039}, # #95680A
                                "bold": True
                            }
                        }
                    }
                },
                "index": 2
            }
        },
        # 4. 'Aprobado' -> Verde suave / texto verde oscuro (Unificado con Realizado)
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 11,
                        "endColumnIndex": 12
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Aprobado"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.851, "green": 0.949, "blue": 0.851}, # #D9F2D9
                            "textFormat": {
                                "foregroundColor": {"red": 0.106, "green": 0.447, "blue": 0.157}, # #1B7228
                                "bold": True
                            }
                        }
                    }
                },
                "index": 3
            }
        },
        # 5. 'Publicado' -> Verde suave / texto verde oscuro
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 11,
                        "endColumnIndex": 12
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Publicado"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.851, "green": 0.949, "blue": 0.851}, # #D9F2D9
                            "textFormat": {
                                "foregroundColor": {"red": 0.106, "green": 0.447, "blue": 0.157}, # #1B7228
                                "bold": True
                            }
                        }
                    }
                },
                "index": 4
            }
        },
        # 6. 'Rechazado' -> Rojo suave / texto rojo oscuro
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 11,
                        "endColumnIndex": 12
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Rechazado"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.992, "green": 0.882, "blue": 0.882}, # #FDE1E1
                            "textFormat": {
                                "foregroundColor": {"red": 0.725, "green": 0.110, "blue": 0.110}, # #B91C1C
                                "bold": True
                            }
                        }
                    }
                },
                "index": 5
            }
        },
        # --- COLUMNA M: ESTADO DE DISEÑO ---
        # 7. 'Realizado' -> Verde suave / texto verde oscuro
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 12,
                        "endColumnIndex": 13
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Realizado"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.851, "green": 0.949, "blue": 0.851}, # #D9F2D9
                            "textFormat": {
                                "foregroundColor": {"red": 0.106, "green": 0.447, "blue": 0.157}, # #1B7228
                                "bold": True
                            }
                        }
                    }
                },
                "index": 6
            }
        },
        # 8. 'Trabado' -> Rojo suave / texto rojo oscuro
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 12,
                        "endColumnIndex": 13
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Trabado"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.988, "green": 0.843, "blue": 0.843}, # #FCD7D7
                            "textFormat": {
                                "foregroundColor": {"red": 0.741, "green": 0.118, "blue": 0.118}, # #BD1E1E
                                "bold": True
                            }
                        }
                    }
                },
                "index": 7
            }
        },
        # 9. 'Pendiente' -> Amarillo / Naranja suave
        {
            "addConditionalFormatRule": {
                "rule": {
                    "ranges": [{
                        "sheetId": sheet_id,
                        "startRowIndex": 1,
                        "endRowIndex": num_rows,
                        "startColumnIndex": 12,
                        "endColumnIndex": 13
                    }],
                    "booleanRule": {
                        "condition": {
                            "type": "TEXT_EQ",
                            "values": [{"userEnteredValue": "Pendiente"}]
                        },
                        "format": {
                            "backgroundColor": {"red": 0.996, "green": 0.941, "blue": 0.796}, # #FEF0CB
                            "textFormat": {
                                "foregroundColor": {"red": 0.584, "green": 0.408, "blue": 0.039}, # #95680A
                                "bold": True
                            }
                        }
                    }
                },
                "index": 8
            }
        }
    ]

    try:
        spreadsheet.batch_update({"requests": requests})
        print("Selectores desplegables (dropdowns) configurados con éxito.")
    except Exception as e:
        print(f"Aviso configurando validación de datos: {e}")



def sync_md_to_sheet(spreadsheet_id, md_filepath, sheet_name='Calendario'):
    gc = get_gspread_client()

    print(f"Abriendo Google Sheet con ID: {spreadsheet_id}...")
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

    print(f"Limpiando pestaña '{sheet_name}' y volcando {len(rows)} filas de Markdown ({len(rows[0])} columnas)...")
    worksheet.clear()
    worksheet.update(values=rows, range_name='A1')

    # Aplicar diseño estético profesional y validación de datos
    num_cols = len(rows[0])
    num_rows = len(rows)
    apply_premium_formatting(worksheet, num_rows, num_cols, spreadsheet)

    print(f"✅ [OK] Sincronización permanente completada con éxito en la pestaña '{sheet_name}'.")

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
