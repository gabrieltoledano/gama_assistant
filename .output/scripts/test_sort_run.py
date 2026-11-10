import sys
sys.path.append(r'.output\Scripts')
from trabajos_manager import recommend_next_jobs

jobs = recommend_next_jobs()
print('Total ordered jobs:', len(jobs))
print('Top 5:')
for j in jobs[:5]:
    print(" ", j['cliente'], "-", j['titulo'], "|", j['prioridad'], "|", j['estado'], "|", j['deadline'])
print('Bottom 5:')
for j in jobs[-5:]:
    print(" ", j['cliente'], "-", j['titulo'], "|", j['prioridad'], "|", j['estado'], "|", j['deadline'])

