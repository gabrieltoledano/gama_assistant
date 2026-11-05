import os
import sys
import gspread
from auth_google import get_gspread_client

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gc = get_gspread_client()
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')

desc_arte_compacta = (
    "Video Reel (15s) de servicio (música ágil, sin voces, textos cortos):\n\n"
    "Plano 1 (0-4s):\n"
    "Asesor de RAPA con headset atendiendo en mostrador/oficina.\n"
    "Texto en pantalla:\n"
    "'¿No sabés qué repuesto necesitás?'\n\n"
    "Plano 2 (5-10s):\n"
    "Depósito RAPA: empleados buscando y trasladando la pieza en carrito de ruedas.\n"
    "Texto en pantalla:\n"
    "'Te asesoramos y lo encontramos en el acto.'\n\n"
    "Placa Final (11-15s):\n"
    "Placa azul institucional con logo RAPA:\n"
    "'Más que repuestos, soluciones.\n"
    "Escribinos por WhatsApp.'"
)

hook_compacto = "¿No sabés qué repuesto necesitás? En RAPA te asesoramos y encontramos la pieza exacta."

# Actualización quirúrgica de G3 y H3
ws10.update_acell('G3', desc_arte_compacta)
ws10.update_acell('H3', hook_compacto)
ws10.format('G3', {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'})

print("✅ [OK] Celda G3 (Indicación Visual) y H3 (Hook) actualizadas con frases compactas.")
