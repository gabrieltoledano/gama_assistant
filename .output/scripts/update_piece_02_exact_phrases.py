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
    "Video Reel (15s) de servicio (música ágil, sin voces habladas, textos sobreimpresos):\n\n"
    "Plano 1 (0-5s):\n"
    "Asesor de RAPA con headset atendiendo una consulta en mostrador/oficina.\n"
    "Texto en pantalla:\n"
    "'En RAPA no solo vendemos repuestos: te brindamos atención personalizada y asesoramiento.'\n\n"
    "Plano 2 (6-10s):\n"
    "Depósito de RAPA: empleados buscando y trasladando la pieza en carrito con ruedas.\n"
    "Texto en pantalla:\n"
    "'Contamos con amplio stock y variedad.'\n\n"
    "Placa Final (11-15s):\n"
    "Placa institucional azul con logo RAPA y botón de WhatsApp:\n"
    "'Hacé clic en el link de nuestra bio y escribinos'"
)

# Actualización quirúrgica de G3 (Arte) y J3 (CTA)
ws10.update_acell('G3', desc_arte)
ws10.update_acell('J3', 'Hacé clic en el link de nuestra bio y escribinos')
ws10.format('G3', {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'})

print("✅ [OK] Celda G3 y J3 actualizadas con las frases exactas solicitadas.")
