import sys
sys.path.append(r'.output\Scripts')
from trabajos_manager import list_trabajos

trabajos = list_trabajos()
print(f"Total trabajos: {len(trabajos)}")
for t in trabajos:
    print(f"Row {t['row']:2d} | [{t['estado']}] | {t['cliente']} | {t['titulo']} | DL: {t['deadline']} | Bitácora: {t['bitacora'][:70]}")

