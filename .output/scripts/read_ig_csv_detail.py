import csv
import sys

sys.stdout.reconfigure(encoding='utf-8')

path = 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Oct-01-2026_Oct-31-2026_1095106403391549.csv'

with open(path, 'r', encoding='utf-8-sig', errors='ignore') as f:
    reader = csv.reader(f)
    headers = next(reader)
    print("Columnas disponibles:")
    for idx, h in enumerate(headers):
        print(f"  {idx}: {h}")
    
    print("\nPublicaciones encontradas:")
    for row in reader:
        desc = row[4].replace('\n', ' ')[:40] if len(row) > 4 else ''
        tipo = row[6] if len(row) > 6 else ''
        fecha = row[7] if len(row) > 7 else ''
        print(f"ID: {row[0]} | Fecha: {fecha} | Tipo: {tipo} | Desc: {desc}...")

