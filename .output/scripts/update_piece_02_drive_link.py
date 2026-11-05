import os
import sys
import gspread
from auth_google import get_gspread_client

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gc = get_gspread_client()
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')

all_values = ws10.get_all_values()
for idx, r in enumerate(all_values):
    print(f"Row {idx+1}: ID={r[0] if len(r)>0 else ''} | Title={r[5] if len(r)>5 else ''} | Link={r[13] if len(r)>13 else ''}")

# Actualizamos Link Recurso Drive para Pieza 02 (Fila 3, Columna N)
new_link_p02 = "https://drive.google.com/open?id=1w6ST1H8d7BZZrUQcZhqJ-Qs0anRdwDaA&usp=drive_fs"
ws10.update_acell('N3', new_link_p02)
print(f"Updated N3 to: {new_link_p02}")
