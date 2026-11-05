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
    "Video Reel (15s) institucional y emotivo:\n\n"
    "0-4s:\n"
    "Tomas cinematográficas de camiones pesados avanzando en ruta al amanecer. Titular en pantalla:\n"
    "'A LOS QUE MUEVEN EL PAÍS KILÓMETRO A KILÓMETRO 🚛🇦🇷'\n\n"
    "5-10s:\n"
    "Secuencia dinámica de ruta, cabina y mate en mano:\n"
    "'Detrás de cada viaje hay esfuerzo, compromiso y una familia esperando en casa.'\n\n"
    "11-15s:\n"
    "Cierre institucional con logo oficial RAPA sobre fondo azul:\n"
    "'¡FELIZ DÍA A TODOS LOS QUE HACEN DEL CAMINO SU LUGAR!\n"
    "RAPA SACIF | Más de 60 años junto al transporte argentino.'"
)

hook_text = "🚛🇦🇷 A los que pasan horas en la ruta y mueven al país: ¡Feliz día a todos los camioneros!"

copy_text = (
    "Ser camionero no es solo un trabajo, es una forma de vivir. 🚛🛣️\n\n"
    "Son las madrugadas en la ruta, el mate como compañero infaltable, el esfuerzo de dejar a la familia en casa y el orgullo de saber que sobre tus espaldas se mueve el país entero.\n\n"
    "En este día, desde RAPA SACIF queremos hacerles llegar nuestro más sincero saludo y reconocimiento a todos los choferes y transportistas que le ponen el pecho a cada kilómetro.\n\n"
    "¡Gracias por su entrega diaria y muy feliz día en la ruta! 🇦🇷🙌"
)

# Preservar links preexistentes
existing_n3 = ws10.acell('N3').value or '-'
existing_o3 = ws10.acell('O3').value or '-'

new_row_02 = [
    '02',
    '05/10/2026',
    'Instagram, Facebook',
    'Video Reel (Institucional)',
    'Institucional / Homenaje',
    'Efeméride / Reconocimiento',
    desc_arte,
    hook_text,
    copy_text,
    'Dejanos tu saludo en los comentarios para todos los camioneros en su día. 👇🚛',
    '#DiaDelCamionero #DiaDelCamino #CamionerosArgentinos #OrgulloCamionero #TransporteDeCarga #RAPASACIF #Camiones',
    'Pendiente',
    'Pendiente',
    existing_n3,
    existing_o3,
    'Pieza institucional de saludo y homenaje al camionero de parte de RAPA (sin tecnicismos ni componentes).'
]

# Actualización quirúrgica
ws10.update(range_name='A3:P3', values=[new_row_02])
ws10.format('G3:I3', {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'})

print("✅ [OK] Pieza 02 actualizada quirúrgicamente como Homenaje al Camionero.")
