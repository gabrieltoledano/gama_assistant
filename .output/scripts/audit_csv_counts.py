import csv
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Leer CSV de posts
p_posts = 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Oct-01-2026_Oct-31-2026_1095106403391549.csv'
# Leer CSV de historias
p_stories = 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Oct-01-2026_Oct-31-2026_1096733106567444.csv'

print("=== POSTS EN CSV ===")
with open(p_posts, 'r', encoding='utf-8-sig', errors='ignore') as f:
    reader = csv.reader(f)
    next(reader)
    for r in reader:
        print(f"Post ID: {r[0]} | Fecha: {r[6]} | Tipo: {r[8]} | Desc: {r[4][:40]}...")

print("\n=== STORIES EN CSV ===")
with open(p_stories, 'r', encoding='utf-8-sig', errors='ignore') as f:
    reader = csv.reader(f)
    next(reader)
    for r in reader:
        print(f"Story ID: {r[0]} | Fecha: {r[6]} | Tipo: {r[8]}")

