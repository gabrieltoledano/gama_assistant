import csv
import urllib.request
import io
import math

try:
    from .config import GOOGLE_SHEET_PRECIOS_ID
except (ImportError, ValueError):
    from config import GOOGLE_SHEET_PRECIOS_ID

url = f'https://docs.google.com/spreadsheets/d/{GOOGLE_SHEET_PRECIOS_ID}/gviz/tq?tqx=out:csv&sheet=Precios'
data = urllib.request.urlopen(url).read().decode('utf-8')
reader = csv.reader(io.StringIO(data))

rows = list(reader)

valor_unidad = 1500
unidades_hora = 9
valor_hora = valor_unidad * unidades_hora # 13500

print(f"Valor Unidad: ${valor_unidad} | Unidades x Hora: {unidades_hora} | Valor Hora: ${valor_hora}")

# Estructura del sitio:
# 1. Home
# 2. Empresa / Cómo trabajamos
# 3. Financieras
# 4. Mutuales
# 5. Trabajá con nosotros
# 6. Notas / Blog
# 7. Salud (Página principal)
# 8. Empresas (Página principal)
# + 8 Módulos independientes de Salud
# + 6 Módulos independientes de Empresas
# Total: 22 páginas / pantallas

# OPCIÓN 1: WORDPRESS
# - Base Sitio Web Institucional Profesional (Home + 5 páginas + Setup CMS + Seguridad + SEO básico + GTM/GA4 + SMTP): 34 hs ($459.000)
# - 2 Páginas institucionales adicionales (para completar las 8 principales): 2 x 2 hs = 4 hs ($54.000)
# - 14 Páginas de Módulos (8 Salud + 6 Empresas) maquetadas e integradas: 14 x 2 hs = 28 hs ($378.000)
# Total Horas WP = 34 + 4 + 28 = 66 hs
# Monto bruto WP = 66 * 13500 = $891.000
# Redondeo en decenas de miles = $890.000

# OPCIÓN 2: DESARROLLO A MEDIDA EN PHP
# - Arquitectura y Desarrollo Core a Medida (Estructura base, Routing MVC, Home + 5 páginas + SEO on-page + GTM/GA4 + Motor de correo transaccional + Seguridad nativa): 44 hs ($594.000)
# - 2 Páginas institucionales adicionales: 2 x 2.5 hs = 5 hs ($67.500)
# - 14 Páginas de Módulos (8 Salud + 6 Empresas) maquetadas a medida: 14 x 2.2 hs = 31 hs ($418.500)
# Total Horas Medida = 44 + 5 + 31 = 80 hs
# Monto bruto Medida = 80 * 13500 = $1.080.000
# Redondeo en decenas de miles = $1.080.000

print("\n--- RESUMEN DE CÁLCULOS ---")
print(f"Opción 1 (WordPress): 66 hs -> ${66*13500:,.0f} -> Redondeo: $890.000.-")
print(f"Opción 2 (A Medida en PHP): 80 hs -> ${80*13500:,.0f} -> Redondeo: $1.080.000.-")
