import os
import sys
import gspread
from auth_google import get_gspread_client

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gc = get_gspread_client()
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')

desc_arte = (
    "Reel (15s) de alto impacto con el material audiovisual recibido del cliente: "
    "Tomas dinámicas y de detalle del kit de embrague (placa de embrague, disco y crapodina) "
    "con iluminación de estudio/taller. Titular en pantalla: 'NUEVA LÍNEA DE EMBRAGUES DE IMPORTACIÓN DIRECTA'. "
    "Cierre con placa institucional de RAPA y botón de consulta por WhatsApp."
)

copy_text = (
    "Te presentamos oficialmente la nueva línea de embragues para camiones de importación directa RAPA. ⚙️ "
    "Desarrollados para responder al trabajo intensivo y a las exigencias térmicas del transporte de carga en Argentina, "
    "nuestros kits te garantizan un acoplamiento suave, alta resistencia al desgaste y durabilidad prolongada. 📦 "
    "Disponibles para entregas inmediatas en nuestro local comercial y envíos a todo el país. 🚛"
)

new_row_08 = [
    '08',
    '28/10/2026',
    'Instagram, Facebook',
    'Video Reel (Lanzamiento)',
    'Producto / Lanzamiento',
    'Requerimiento Cliente',
    desc_arte,
    'Te presentamos la nueva línea de embragues RAPA de importación directa.',
    copy_text,
    'Hacé clic en el link de nuestra bio y consultá disponibilidad para tu camión.',
    '#LanzamientoRAPA #EmbraguesDeCamion #ImportacionDirecta #RepuestosMecanicos #Camiones #RAPA',
    'Pendiente',
    'Pendiente',
    '-',
    '-',
    'Pieza incorporada al recibir el material audiovisual del cliente (Lanzamiento de Embragues); Reel de Cédula Verde preservado en Backlog.'
]

# Preservar links preexistentes de N9 y O9 si existían
existing_n9 = ws10.acell('N9').value or '-'
existing_o9 = ws10.acell('O9').value or '-'
new_row_08[13] = existing_n9
new_row_08[14] = existing_o9

# Actualización quirúrgica del rango A9:P9
ws10.update(range_name='A9:P9', values=[new_row_08])
print("✅ [OK] Fila 9 (Pieza 08) de 'Cal 10-26' actualizada quirúrgicamente con éxito.")

# Comprobar Backlog
ws_b = sh.worksheet('Backlog')
backlog_rows = ws_b.get_all_values()
has_cedula_verde = any('cédula verde' in r[1].lower() or 'cedula verde' in r[1].lower() for r in backlog_rows if len(r) > 1)

print(f"Estado en Backlog: Cédula Verde ya presente en Backlog = {has_cedula_verde}")
