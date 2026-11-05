import os
import sys
import json
from auth_google import get_gspread_client

def get_client():
    return get_gspread_client()

def clean_id(spreadsheet_id_or_url):
    if "spreadsheets/d/" in spreadsheet_id_or_url:
        return spreadsheet_id_or_url.split("spreadsheets/d/")[1].split("/")[0]
    return spreadsheet_id_or_url

def read_cell(spreadsheet_id, sheet_name, cell):
    gc = get_client()
    sh = gc.open_by_key(clean_id(spreadsheet_id))
    ws = sh.worksheet(sheet_name)
    val = ws.acell(cell).value
    print(f"[{sheet_name}] {cell} = {val}")
    return val

def update_cell(spreadsheet_id, sheet_name, cell, value):
    gc = get_client()
    sh = gc.open_by_key(clean_id(spreadsheet_id))
    ws = sh.worksheet(sheet_name)
    ws.update_acell(cell, value)
    print(f"✅ [OK] Celda {cell} actualizada con éxito en '{sheet_name}'.")

def read_sheet(spreadsheet_id, sheet_name):
    gc = get_client()
    sh = gc.open_by_key(clean_id(spreadsheet_id))
    ws = sh.worksheet(sheet_name)
    all_values = ws.get_all_values()
    print(json.dumps(all_values, ensure_ascii=False, indent=2))
    return all_values

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("Uso:")
        print("  python sheet_cell_updater.py read_cell <SPREADSHEET_ID> <TAB_NAME> <CELL>")
        print("  python sheet_cell_updater.py update_cell <SPREADSHEET_ID> <TAB_NAME> <CELL> <NUEVO_VALOR>")
        print("  python sheet_cell_updater.py read_sheet <SPREADSHEET_ID> <TAB_NAME>")
        sys.exit(1)

    action = sys.argv[1].lower()
    sheet_id = sys.argv[2]
    tab = sys.argv[3]

    if action == 'read_cell':
        cell = sys.argv[4]
        read_cell(sheet_id, tab, cell)
    elif action == 'update_cell':
        cell = sys.argv[4]
        val = sys.argv[5]
        update_cell(sheet_id, tab, cell, val)
    elif action == 'read_sheet':
        read_sheet(sheet_id, tab)
    else:
        print(f"Acción desconocida: {action}")
        sys.exit(1)
