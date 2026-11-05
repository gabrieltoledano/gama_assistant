import os
import sys
import gspread
from auth_google import get_gspread_client

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gc = get_gspread_client()
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')

# Indicación Visual con saltos de línea claros por Slide
desc_arte_multiline = (
    "Slide 1:\n"
    "Carátula de alto impacto 'SISTEMA DE REFRIGERACIÓN: 3 CONTROLES CLAVE ANTES DEL CALOR EN RUTA' con foto de camión pesado en ruta.\n\n"
    "Slide 2:\n"
    "Puntos críticos de revisión técnica:\n"
    "1. Radiador y refrigerante (flujo y limpieza de aletas)\n"
    "2. Bomba de agua y termostato (presión de circuito y apertura)\n"
    "3. Mangueras y abrazaderas (estanqueidad y sin fisuras)\n\n"
    "Slide 3:\n"
    "Cierre institucional 'Evitá recalentamientos en viaje: Repuestos de refrigeración garantizados con stock permanente - RAPA SACIF' + botón de cotización por WhatsApp."
)

# Copy persuasivo estructurado con saltos de línea por párrafo y viñeta
copy_multiline = (
    "Con la llegada de los días calurosos de primavera y verano, el sistema de refrigeración trabaja al límite de su capacidad térmica. ☀️\n\n"
    "Realizar un mantenimiento preventivo en taller te evita recalentamientos en plena ruta y paradas de emergencia.\n\n"
    "🔍 3 puntos clave a revisar en Octubre:\n"
    "1️⃣ Limpieza y flujo del radiador.\n"
    "2️⃣ Bomba de agua y apertura del termostato.\n"
    "3️⃣ Estado de mangueras y abrazaderas.\n\n"
    "Anticipate a la temporada y asegurá tus repuestos de refrigeración en RAPA. 🚛📦"
)

# Actualización quirúrgica directa en G8 e I8
ws10.update_acell('G8', desc_arte_multiline)
ws10.update_acell('I8', copy_multiline)

# Asegurar wrap text (ajuste de línea) en el rango G8:I8
ws10.format('G8:I8', {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'})

print("✅ [OK] Celda G8 (Arte) e I8 (Copy) actualizadas con saltos de línea estructurados.")
