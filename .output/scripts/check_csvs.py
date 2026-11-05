import csv
import sys

sys.stdout.reconfigure(encoding='utf-8')

for f_name in ['Oct-01-2026_Oct-31-2026_1095106403391549.csv', 'Oct-01-2026_Oct-31-2026_1096733106567444.csv']:
    path = f'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/{f_name}'
    print(f"\n=== Archivo: {f_name} ===")
    with open(path, 'r', encoding='utf-8-sig', errors='ignore') as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i < 5:
                print(f"Row {i}: {row[:6]}")
            else:
                break

