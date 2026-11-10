"""
assign_initial_priorities.py
Asigna una prioridad lógica (Alta, Normal, Baja - SIN usar Urgente) a los 92 trabajos en Google Sheets
según sus características operativas:
- Alta: Trabajos con deadline próximo, renovaciones inminentes, o cierres de proyecto activos.
- Normal: Trabajos en curso estándar, fees de mantenimiento activos y tareas de desarrollo habituales.
- Baja: Trabajos en pausa/stand by (esperando feedback de terceros o materiales), tareas internas exploratorias y trabajos ya finalizados.
"""
import sys
import os
import gspread
from google.oauth2.credentials import Credentials

SPREADSHEET_ID = "1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58"
TOKEN_PATH = r".output\Tokens\google_token.json"

def assign_priorities():
    creds = Credentials.from_authorized_user_file(TOKEN_PATH)
    gc = gspread.authorize(creds)
    sh = gc.open_by_key(SPREADSHEET_ID)
    ws = sh.worksheet("Trabajos")

    rows = ws.get_all_values()
    # Encabezados: Cliente, Dev, Titulo, Estado, Prioridad, Deadline, Descripción
    # Fila 2 a 93

    priorities = []
    summary_counts = {"Alta": 0, "Normal": 0, "Baja": 0}

    for idx, r in enumerate(rows[1:], start=2):
        cliente = r[0].strip()
        titulo = r[2].strip()
        estado = r[3].strip()
        deadline = r[5].strip() if len(r) > 5 else ""

        # Lógica de asignación:
        if estado == "Finalizado":
            prio = "Baja"
        elif estado == "Pausado":
            prio = "Baja"
        elif estado == "En curso":
            # Si tiene deadline o es cierre inmediato / renovación de server
            if deadline or "migración" in titulo.lower() or "renovación" in titulo.lower() or "finalizar proyecto" in titulo.lower():
                prio = "Alta"
            elif any(k in titulo.lower() for k in ["fin de proyecto", "aprobado", "pruebas"]):
                prio = "Alta"
            else:
                prio = "Normal"
        elif estado == "Pendiente":
            # Cotizaciones comerciales o tareas internas
            if "cotizar" in titulo.lower():
                prio = "Normal"
            else:
                prio = "Baja"
        else:
            prio = "Normal"

        priorities.append([prio])
        summary_counts[prio] += 1

    # Actualización en bloque de la columna E (E2:E{len(rows)})
    range_target = f"E2:E{len(rows)}"
    ws.update(range_name=range_target, values=priorities)
    print(f"Prioridades actualizadas con éxito en rango {range_target}!")
    print(f"Resumen de asignación: Alta={summary_counts['Alta']}, Normal={summary_counts['Normal']}, Baja={summary_counts['Baja']}")

if __name__ == "__main__":
    assign_priorities()

