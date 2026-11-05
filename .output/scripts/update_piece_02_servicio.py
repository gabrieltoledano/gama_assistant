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
    "Video Reel (15s) de servicio (música dinámica, sin voces habladas, con textos sobreimpresos):\n\n"
    "Plano 1 (0-5s):\n"
    "Asesor técnico de RAPA con headset atendiendo una consulta frente a pantalla de PC con amabilidad.\n"
    "Texto sobreimpreso:\n"
    "'¿DUDAS CON LA PIEZA EXACTA?\n"
    "Te ayudamos a identificar el repuesto correcto.'\n\n"
    "Plano 2 (6-11s):\n"
    "Depósito de RAPA con gran stock: dos empleados localizan la pieza en estanterías y la trasladan en carrito de ruedas.\n"
    "Texto sobreimpreso:\n"
    "'Asesoramiento técnico, stock permanente y variedad.'\n\n"
    "Placa Final (12-15s):\n"
    "Placa institucional azul con logo RAPA:\n"
    "'MÁS QUE UN REPUESTO, TE DAMOS LA SOLUCIÓN EXACTA.\n"
    "Consultanos por WhatsApp desde el link de la bio.'"
)

hook_text = "¿Dudas con la pieza exacta para tu camión? En RAPA te asesoramos para encontrar la solución correcta."

copy_text = (
    "Comprar un repuesto para tu camión no debería ser una pérdida de tiempo ni una apuesta al azar. 🚛⚙️\n\n"
    "En RAPA no solo vendemos piezas: nuestro equipo técnico te acompaña para identificar la aplicación exacta según tu marca, modelo y motorización.\n\n"
    "✔️ Asesoramiento técnico personalizado.\n"
    "✔️ Amplio stock y variedad en repuestos pesados.\n"
    "✔️ Despachos rápidos para que tu camión no pare.\n\n"
    "Mandanos tu consulta por WhatsApp y encontrá la solución a la primera. 📦📲"
)

# Preservar links preexistentes
existing_n3 = ws10.acell('N3').value or '-'
existing_o3 = ws10.acell('O3').value or '-'

new_row_02 = [
    '02',
    '07/10/2026',
    'Instagram, Facebook',
    'Video Reel (Servicio)',
    'Servicio / Asesoramiento',
    'Requerimiento Cliente',
    desc_arte,
    hook_text,
    copy_text,
    'Hacé clic en el link de nuestra bio y escribinos por WhatsApp para cotizar tu repuesto.',
    '#AsesoramientoTecnico #RepuestosCamiones #RAPASACIF #StockPermanente #CamionerosArgentinos #AtencionPersonalizada #Camiones',
    'Pendiente',
    'Pendiente',
    existing_n3,
    existing_o3,
    'Pieza 02 actualizada según requerimiento del cliente: RAPA te ayuda a identificar la pieza correcta (Reel: Asesor headset + Depósito con carrito + Placa cierre).'
]

# Actualización quirúrgica
ws10.update(range_name='A3:P3', values=[new_row_02])
ws10.format('G3:I3', {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'})

print("✅ [OK] Pieza 02 actualizada quirúrgicamente con la idea de asesoramiento y servicio.")
