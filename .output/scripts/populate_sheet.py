"""
populate_sheet.py
Inserta los 92 trabajos en la hoja 'Trabajos' y asocia las notas/bitácoras a la columna Descripción (F)
"""
import sys
import os
import gspread
from google.oauth2.credentials import Credentials

sys.path.append(r'.output\Scripts')
from doc_items_data import ITEMS

SPREADSHEET_ID = '1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58'
TOKEN_PATH = r'.output\Tokens\google_token.json'

def populate():
    creds = Credentials.from_authorized_user_file(TOKEN_PATH)
    gc = gspread.authorize(creds)
    sh = gc.open_by_key(SPREADSHEET_ID)
    ws = sh.worksheet('Trabajos')
    trabajos_id = ws.id

    rows_data = []
    notes_requests = []

    start_row = 2
    for i, item in enumerate(ITEMS):
        row_num = start_row + i
        row_vals = [
            item['cliente'],
            item['dev'],
            item['titulo'],
            item['estado'],
            item['deadline'],
            item['descripcion']
        ]
        rows_data.append(row_vals)

        # Preparar request de nota en columna F (índice 5, 0-based)
        if item.get('bitacora'):
            notes_requests.append({
                'updateCells': {
                    'range': {
                        'sheetId': trabajos_id,
                        'startRowIndex': row_num - 1,
                        'endRowIndex': row_num,
                        'startColumnIndex': 5,
                        'endColumnIndex': 6
                    },
                    'rows': [
                        {
                            'values': [
                                {
                                    'note': item['bitacora']
                                }
                            ]
                        }
                    ],
                    'fields': 'note'
                }
            })

    # Escribir los valores en bloque quirúrgico A2:F{start_row + len(ITEMS) - 1}
    end_row = start_row + len(rows_data) - 1
    range_target = f'A{start_row}:F{end_row}'
    print(f'Actualizando valores de {range_target}...')
    ws.update(range_name=range_target, values=rows_data)

    # Escribir notas en lotes de 50 para evitar exceder límites de batchUpdate
    print(f'Actualizando {len(notes_requests)} notas de bitácora...')
    batch_size = 50
    for chunk_start in range(0, len(notes_requests), batch_size):
        chunk = notes_requests[chunk_start:chunk_start + batch_size]
        sh.batch_update({'requests': chunk})
        print(f'Notas {chunk_start + 1} a {min(chunk_start + batch_size, len(notes_requests))} insertadas.')

    print(f'Población inicial completada con éxito: {len(ITEMS)} trabajos registrados.')

if __name__ == '__main__':
    populate()

