import csv
import sys

sys.stdout.reconfigure(encoding='utf-8')

path = 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Oct-01-2026_Oct-31-2026_1095106403391549.csv'

posts = []
with open(path, 'r', encoding='utf-8-sig', errors='ignore') as f:
    reader = csv.reader(f)
    headers = next(reader)
    for row in reader:
        # row[11]: Visualizaciones, row[12]: Alcance, row[13]: Me gusta, row[14]: Compartidos, row[16]: Comentarios, row[17]: Guardados
        desc = row[4].replace('\n', ' ')
        views = int(row[11]) if row[11].isdigit() else 0
        reach = int(row[12]) if row[12].isdigit() else 0
        likes = int(row[13]) if row[13].isdigit() else 0
        shares = int(row[14]) if row[14].isdigit() else 0
        comments = int(row[16]) if row[16].isdigit() else 0
        saves = int(row[17]) if row[17].isdigit() else 0
        posts.append({
            'id': row[0],
            'desc': desc[:50],
            'views': views,
            'reach': reach,
            'likes': likes,
            'shares': shares,
            'comments': comments,
            'saves': saves,
            'type': row[8],
            'url': row[7]
        })

posts.sort(key=lambda x: x['views'], reverse=True)

print("=== RANKING POSTS INSTAGRAM OCTUBRE 2026 ===")
for i, p in enumerate(posts):
    print(f"Top {i+1}: {p['views']} views | {p['reach']} reach | {p['likes']} likes | {p['comments']} comm | {p['shares']} share | {p['saves']} save")
    print(f"   Desc: {p['desc']}")
    print(f"   URL: {p['url']}")

