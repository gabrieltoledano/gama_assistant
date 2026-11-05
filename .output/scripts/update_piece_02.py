import os
import sys
import gspread
from auth_google import get_gspread_client

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gc = get_gspread_client()
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')

# 1. Preparar contenido estructurado con saltos de línea para la Pieza 02
desc_arte = (
    "Video Reel (15s) dinámico / Motion graphics:\n\n"
    "Gancho (0-3s):\n"
    "Camión pesado en ruta al amanecer y titular de impacto en pantalla:\n"
    "'05 DE OCTUBRE | DÍA DEL CAMINO\n"
    "3 COMPONENTES QUE NO PUEDEN FALLAR EN TU VIAJE'\n\n"
    "Desarrollo (4-11s):\n"
    "Tomas dinámicas y de detalle con inserts técnicos:\n"
    "1. Frenos: Cintas, campanas y válvulas de aire\n"
    "2. Dirección y Suspensión: Extremos, barras y amortiguadores\n"
    "3. Luces y Señalización: Faros y conexiones seguras\n\n"
    "Cierre (12-15s):\n"
    "Placa institucional con logo oficial:\n"
    "'Acompañando a los camioneros en cada kilómetro de ruta - RAPA SACIF'\n"
    "Botón de consulta y cotización por WhatsApp."
)

hook_text = "🛣️ 05 de Octubre: Día del Camino. 3 componentes de seguridad que no pueden fallar en tu camión."

copy_text = (
    "En el Día del Camino y de la Educación Vial, reconocemos el esfuerzo de cada chofer y transportista que recorre las rutas argentinas todos los días. 🚛🇦🇷\n\n"
    "La seguridad en viaje depende de un mantenimiento preventivo riguroso. Antes de salir a la ruta, revisá estos 3 sistemas críticos:\n\n"
    "1️⃣ Sistema de frenos: estado de cintas, campanas y circuito de aire presurizado.\n"
    "2️⃣ Tren delantero y dirección: extremos, barras y alineación para un control total bajo carga.\n"
    "3️⃣ Suspensión y amortiguadores: estabilidad y absorción en asfalto y caminos difíciles.\n\n"
    "En RAPA te acompañamos con repuestos garantizados y stock permanente para que viajes seguro. ⚙️📦"
)

# Preservar links preexistentes de N3 y O3 si existían
existing_n3 = ws10.acell('N3').value or '-'
existing_o3 = ws10.acell('O3').value or '-'

new_row_02 = [
    '02',
    '05/10/2026',
    'Instagram, Facebook',
    'Video Reel',
    'Institucional / Seguridad',
    'Efeméride / Catálogo',
    desc_arte,
    hook_text,
    copy_text,
    'Hacé clic en el link de nuestra bio y consultá por los repuestos para tu camión.',
    '#DiaDelCamino #SeguridadVial #CamionerosArgentinos #RepuestosCamiones #MantenimientoPreventivo #RAPASACIF',
    'Pendiente',
    'Pendiente',
    existing_n3,
    existing_o3,
    'Pieza actualizada: Efeméride 05/10 Día del Camino y Seguridad Vial en reemplazo del Reel de refrigeración (movido al Backlog).'
]

# Actualización quirúrgica de la fila 3 (Pieza 02)
ws10.update(range_name='A3:P3', values=[new_row_02])
ws10.format('G3:I3', {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'})
print("✅ [OK] Fila 3 (Pieza 02) actualizada quirúrgicamente en 'Cal 10-26'.")

# 2. Agregar la pieza reemplazada al Backlog
ws_b = sh.worksheet('Backlog')
backlog_rows = ws_b.get_all_values()

# Verificar si ya existe en Backlog
exists_in_backlog = any('levanta temperatura' in r[1].lower() for r in backlog_rows if len(r) > 1)

if not exists_in_backlog:
    new_id = f"B{len(backlog_rows):02d}"
    backlog_item = [
        new_id,
        '¿El camión levanta temperatura en ruta? 5 componentes a revisar',
        'Técnico / Diagnóstico',
        'Video Reel (15s)',
        'Diagnóstico rápido en 5 puntos: radiador, termostato, bomba de agua, tapa presurizada y mangueras. Ideal para temporada previa al verano.',
        'Rotación Técnica (Reemplazo Oct 2026)',
        'Media',
        'En Banco'
    ]
    ws_b.append_row(backlog_item)
    print(f"✅ [OK] Pieza anterior de refrigeración guardada en Backlog como '{new_id}'.")
else:
    print("ℹ️ La pieza ya existía en el Backlog.")
