"""
trabajos_manager.py
Helper CLI y módulo Python para operaciones quirúrgicas sobre la planilla de Trabajos.
Columnas:
A: Cliente
B: Dev
C: Titulo
D: Estado
E: Prioridad (Urgente, Alta, Normal, Baja)
F: Deadline
G: Descripción (Bitácora acumulativa en la NOTA de celda)
"""

import sys
import os
import argparse
from datetime import datetime
import gspread
from google.oauth2.credentials import Credentials

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))
except ImportError:
    pass

try:
    from config import TOKEN_PATH
except (ImportError, ValueError):
    from .config import TOKEN_PATH

SPREADSHEET_ID = os.getenv("GOOGLE_SHEET_TRABAJOS_ID", "1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58")

PRIORITY_MAP = {
    "Urgente": 0,
    "Alta": 1,
    "Normal": 2,
    "Baja": 3
}

def get_client():
    token_file = os.path.abspath(TOKEN_PATH)
    creds = Credentials.from_authorized_user_file(token_file)
    gc = gspread.authorize(creds)
    return gc

def get_trabajos_sheet():
    gc = get_client()
    sh = gc.open_by_key(SPREADSHEET_ID)
    return sh, sh.worksheet("Trabajos"), sh.worksheet("Referencias")

def set_cell_note(sh, sheet_id, row, col, note_text):
    """Actualiza la nota de una celda quirúrgicamente (row y col 1-based)"""
    body = {
        "requests": [
            {
                "updateCells": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": row - 1,
                        "endRowIndex": row,
                        "startColumnIndex": col - 1,
                        "endColumnIndex": col
                    },
                    "rows": [
                        {
                            "values": [
                                {
                                    "note": note_text
                                }
                            ]
                        }
                    ],
                    "fields": "note"
                }
            }
        ]
    }
    sh.batch_update(body)

def get_cell_note(sh, sheet_id, row, col):
    """Obtiene la nota de una celda específica"""
    meta = sh.fetch_sheet_metadata()
    for sheet in meta.get("sheets", []):
        if sheet.get("properties", {}).get("sheetId") == sheet_id:
            for row_data in sheet.get("data", []):
                rows = row_data.get("rowData", [])
                if len(rows) >= row:
                    cells = rows[row - 1].get("values", [])
                    if len(cells) >= col:
                        return cells[col - 1].get("note", "")
    return ""

def list_trabajos(filter_status=None):
    sh, ws, _ = get_trabajos_sheet()
    rows = ws.get_all_values()
    if len(rows) <= 1:
        print("No hay trabajos registrados.")
        return []

    data = []
    
    # Obtener notas para la bitácora
    trabajos_id = ws.id
    meta = sh.fetch_sheet_metadata()
    sheet_data = next((s for s in meta.get("sheets", []) if s.get("properties", {}).get("sheetId") == trabajos_id), {})
    
    notes_by_row = {}
    for row_data in sheet_data.get("data", []):
        row_metadata = row_data.get("rowData", [])
        for r_idx, r_val in enumerate(row_metadata):
            cells = r_val.get("values", [])
            # Columna H es índice 7 (Descripción)
            if len(cells) > 7:
                note = cells[7].get("note", "")
                if note:
                    notes_by_row[r_idx + 1] = note

    for idx, r in enumerate(rows[1:], start=2):
        padded = r + [""] * (8 - len(r))
        job_id, cliente, dev, titulo, estado, prioridad, deadline, descripcion = padded[:8]
        
        if filter_status and estado.lower() != filter_status.lower():
            continue

        item = {
            "row": idx,
            "id": job_id,
            "cliente": cliente,
            "dev": dev,
            "titulo": titulo,
            "estado": estado,
            "prioridad": prioridad if prioridad else "Normal",
            "deadline": deadline,
            "descripcion": descripcion,
            "bitacora": notes_by_row.get(idx, "")
        }
        
        # Parsear deadline si existe
        deadline_dt = None
        if deadline:
            for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
                try:
                    deadline_dt = datetime.strptime(deadline.strip(), fmt)
                    break
                except ValueError:
                    pass
        item["deadline_dt"] = deadline_dt
        data.append(item)

    return data

def add_trabajo(cliente, dev, titulo, estado="Pendiente", prioridad="Normal", deadline="", descripcion="", initial_note=""):
    sh, ws, ws_ref = get_trabajos_sheet()
    
    clientes_validos = [c.strip() for c in ws_ref.col_values(1)[1:] if c.strip()]
    devs_validos = [d.strip() for d in ws_ref.col_values(2)[1:] if d.strip()]
    
    if cliente not in clientes_validos:
        print(f"ADVERTENCIA: '{cliente}' no figura en la columna Clientes de Referencias.")
    if dev not in devs_validos:
        print(f"ADVERTENCIA: '{dev}' no figura en la columna Devs de Referencias.")

    estados_validos = ["Pendiente", "En curso", "Finalizado", "Pausado", "Cancelado", "Fee"]
    if estado not in estados_validos:
        raise ValueError(f"Estado inválido: {estado}. Debe ser uno de {estados_validos}")

    prioridades_validas = ["Urgente", "Alta", "Normal", "Baja"]
    if prioridad not in prioridades_validas:
        raise ValueError(f"Prioridad inválida: {prioridad}. Debe ser una de {prioridades_validas}")

    all_values = ws.get_all_values()
    next_row = len(all_values) + 1

    max_id = 0
    for r in all_values[1:]:
        if r and r[0].startswith("T-") and r[0][2:].isdigit():
            max_id = max(max_id, int(r[0][2:]))
    new_id = f"T-{max_id + 1:03d}"

    row_values = [new_id, cliente, dev, titulo, estado, prioridad, deadline, descripcion]
    range_name = f"A{next_row}:H{next_row}"
    ws.update(range_name=range_name, values=[row_values])

    today_str = datetime.now().strftime("%d/%m/%Y")
    full_note = f"[{today_str}] Alta de trabajo"
    if initial_note:
        full_note += f" - {initial_note}"
    
    set_cell_note(sh, ws.id, next_row, 8, full_note)
    print(f"Trabajo agregado exitosamente en fila {next_row} ({new_id}): {cliente} - {titulo} [{prioridad}] ({estado})")
    return next_row

def update_bitacora(row, new_entry):
    """Agrega un item cronológico a la bitácora (nota de la columna H) preservando todo lo previo"""
    sh, ws, _ = get_trabajos_sheet()
    notes = ws.get_notes()
    current_note = ""
    if len(notes) >= row and len(notes[row - 1]) >= 8:
        current_note = notes[row - 1][7] or ""
    
    today_str = datetime.now().strftime("%d/%m/%Y")
    entry_line = f"[{today_str}] {new_entry.strip()}"
    
    if current_note.strip():
        updated_note = f"{current_note.strip()}\n---\n{entry_line}"
    else:
        updated_note = entry_line
        
    set_cell_note(sh, ws.id, row, 8, updated_note)
    print(f"Bitácora actualizada en fila {row}: {entry_line}")

def update_field(row, col_letter, new_value):
    """Actualización quirúrgica de una única celda"""
    sh, ws, _ = get_trabajos_sheet()
    cell_coord = f"{col_letter.upper()}{row}"
    ws.update_acell(cell_coord, new_value)
    print(f"Celda {cell_coord} actualizada a: {new_value}")

def update_estado(row, nuevo_estado, motivo_o_detalle=""):
    """Actualiza quirúrgicamente el estado y registra el cambio en la bitácora"""
    estados_validos = ["Pendiente", "En curso", "Finalizado", "Pausado", "Cancelado", "Fee"]
    if nuevo_estado not in estados_validos:
        raise ValueError(f"Estado inválido: {nuevo_estado}. Debe ser uno de {estados_validos}")
    
    update_field(row, "E", nuevo_estado)
    detalle = f"Cambio de estado a '{nuevo_estado}'"
    if motivo_o_detalle:
        detalle += f": {motivo_o_detalle}"
    update_bitacora(row, detalle)

def update_prioridad(row, nueva_prioridad, motivo=""):
    """Actualiza quirúrgicamente la prioridad (Col E) y registra en bitácora si hay motivo"""
    prioridades_validas = ["Urgente", "Alta", "Normal", "Baja"]
    if nueva_prioridad not in prioridades_validas:
        raise ValueError(f"Prioridad inválida: {nueva_prioridad}. Debe ser una de {prioridades_validas}")
    
    update_field(row, "F", nueva_prioridad)
    detalle = f"Prioridad cambiada a '{nueva_prioridad}'"
    if motivo:
        detalle += f": {motivo}"
    update_bitacora(row, detalle)

def recommend_next_jobs(include_all=True):
    """
    Criterio unificado de ordenamiento:
    1. Agrupación por Estado:
       - Activos: 'Pendiente' y 'En curso' (al inicio).
       - Inactivos/Cerrados: 'Pausado', 'Finalizado', 'Cancelado' (al final).
    2. Para Activos ('Pendiente' / 'En curso'):
       a) Prioridad: Urgente (0) > Alta (1) > Normal (2) > Baja (3).
       b) Con Deadline antes que Sin Deadline.
       c) Deadline más próximo primero.
       d) Mismo Deadline: 'Pendiente' antes que 'En curso'.
       e) Sin Deadline: 'En curso' antes que 'Pendiente' (más antiguos en planilla primero).
       f) Desempate: fila menor.
    3. Para Inactivos/Cerrados ('Pausado', 'Finalizado', 'Cancelado'):
       a) Pausado antes que Finalizado / Cancelado.
       b) Desempate por Deadline:
          - Con Deadline antes que Sin Deadline.
          - Deadline más próximo primero.
       c) Desempate sin Deadline: fila menor (antigüedad).
    """
    trabajos = list_trabajos()
    if not trabajos:
        print("No hay trabajos registrados.")
        return []

    max_future_date = datetime(2099, 12, 31)

    def sort_key(item):
        estado = item["estado"]
        # Grupo 0: Activos (Pendiente, En curso)
        # Grupo 1: Pausados (Stand by)
        # Grupo 2: Finalizados / Cancelados
        if estado in ("Pendiente", "En curso"):
            group = 0
        elif estado == "Pausado":
            group = 1
        else:
            group = 2

        # 1. Grupo
        # 2. Prioridad (solo relevante en activos o desempate general)
        prio_rank = PRIORITY_MAP.get(item["prioridad"], 2)

        # 3. Deadline handling
        has_dl = 0 if item["deadline_dt"] is not None else 1
        dl_date = item["deadline_dt"] if item["deadline_dt"] is not None else max_future_date

        if group == 0:
            # Activos
            if item["deadline_dt"] is not None:
                status_order = 0 if estado == "Pendiente" else 1
            else:
                status_order = 0 if estado == "En curso" else 1
            return (group, prio_rank, has_dl, dl_date, status_order, item["row"])
        else:
            # Pausados y Finalizados / Cancelados:
            # Desempate principal por deadline (más próximo primero)
            return (group, has_dl, dl_date, prio_rank, item["row"])

    trabajos.sort(key=sort_key)
    return trabajos

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gestor quirúrgico de Trabajos en Google Sheets")
    subparsers = parser.add_subparsers(dest="action")

    # Listar
    p_list = subparsers.add_parser("list")
    p_list.add_argument("--status", choices=["Pendiente", "En curso", "Finalizado", "Pausado", "Cancelado", "Fee"])
    
    # Recomendar
    subparsers.add_parser("recommend")

    # Add
    p_add = subparsers.add_parser("add")
    p_add.add_argument("--cliente", required=True)
    p_add.add_argument("--dev", required=True)
    p_add.add_argument("--titulo", required=True)
    p_add.add_argument("--estado", default="Pendiente", choices=["Pendiente", "En curso", "Finalizado", "Pausado", "Cancelado", "Fee"])
    p_add.add_argument("--prioridad", default="Normal", choices=["Urgente", "Alta", "Normal", "Baja"])
    p_add.add_argument("--deadline", default="")
    p_add.add_argument("--descripcion", default="")
    p_add.add_argument("--nota", default="")

    # Update estado
    p_st = subparsers.add_parser("set-estado")
    p_st.add_argument("--row", type=int, required=True)
    p_st.add_argument("--estado", required=True, choices=["Pendiente", "En curso", "Finalizado", "Pausado", "Cancelado", "Fee"])
    p_st.add_argument("--detalle", default="")

    # Update prioridad
    p_pr = subparsers.add_parser("set-prioridad")
    p_pr.add_argument("--row", type=int, required=True)
    p_pr.add_argument("--prioridad", required=True, choices=["Urgente", "Alta", "Normal", "Baja"])
    p_pr.add_argument("--motivo", default="")

    # Update bitacora
    p_bit = subparsers.add_parser("add-bitacora")
    p_bit.add_argument("--row", type=int, required=True)
    p_bit.add_argument("--entry", required=True)

    args = parser.parse_args()

    if args.action == "list":
        res = list_trabajos(filter_status=args.status)
        for t in res:
            print(f"Fila {t['row']} | {t['cliente']} | {t['dev']} | {t['titulo']} | [{t['estado']}] | Prio: {t['prioridad']} | Deadline: {t['deadline']} | Desc: {t['descripcion']}")
            if t['bitacora']:
                print(f"   Nota / Bitácora:\n   " + "\n   ".join(t['bitacora'].split("\n")))
    elif args.action == "recommend":
        res = recommend_next_jobs()
        print("\n--- Trabajos recomendados para continuar (Orden por Prioridad + Deadline) ---")
        for i, t in enumerate(res, 1):
            dl = t['deadline'] if t['deadline'] else "Sin deadline"
            print(f"{i:2d}. [Fila {t['row']:2d}] {t['cliente']} - {t['titulo']} | Prio: {t['prioridad']} | Estado: {t['estado']} | Dev: {t['dev']} | Deadline: {dl}")
    elif args.action == "add":
        add_trabajo(args.cliente, args.dev, args.titulo, args.estado, args.prioridad, args.deadline, args.descripcion, args.nota)
    elif args.action == "set-estado":
        update_estado(args.row, args.estado, args.detalle)
    elif args.action == "set-prioridad":
        update_prioridad(args.row, args.prioridad, args.motivo)
    elif args.action == "add-bitacora":
        update_bitacora(args.row, args.entry)
    else:
        parser.print_help()
