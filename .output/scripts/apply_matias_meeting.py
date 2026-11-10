import sys
from datetime import datetime
sys.path.append(r'.output\Scripts')
from trabajos_manager import (
    get_trabajos_sheet,
    update_field,
    update_estado,
    update_prioridad,
    update_bitacora,
    add_trabajo
)

today = datetime.now().strftime("%d/%m/%Y")
sh, ws, _ = get_trabajos_sheet()

print("--- APLICANDO MODIFICACIONES DE REUNIÓN CON MATÍAS ---")

# 1 & 2. Fila 11: Era 'Collins | Gabi | Desarrollo Chery y Lynk&Co'
# Lo convertimos quirúrgicamente en:
# Fila 11: Link&Co | Gabi | Desarrollo web | En curso | Normal | (sin DL) | Hay material para arrancar
# Y creamos fila para Chery:
# Chery | Gabi | Desarrollo web | Pausado | Baja | (sin DL) | Aún no se puede empezar, falta material
print("1. Actualizando Fila 11 a Link&Co...")
update_field(11, 'A', 'Link&Co')
update_field(11, 'C', 'Desarrollo web')
update_field(11, 'D', 'En curso')
update_field(11, 'E', 'Normal')
update_field(11, 'G', 'Desarrollo web Link&Co.')
update_bitacora(11, f"Reunión con Matías: Ya se puede arrancar, hay material disponible.")

print("2. Agregando trabajo para Chery...")
add_trabajo(
    cliente="Chery",
    dev="Gabi",
    titulo="Desarrollo web",
    estado="Pausado",
    prioridad="Baja",
    deadline="",
    descripcion="Desarrollo web Chery.",
    initial_note=f"Reunión con Matías: Aún no se puede empezar, falta el material."
)

# 3. Auting (Fila 13): ya está en 'Normal', sin cambios necesarios.
print("3. Auting: Ya está en prioridad Normal y En curso. Queda intacto.")

# 4. Baic (Fila 6): Baic | Maxi | Fin de proyecto y entrega. Cambiar a Urgente.
print("4. Baic: Cambiando a Urgente...")
update_prioridad(6, 'Urgente', 'Reunión con Matías: Urgente finalizar el fin de proyecto.')

# 5. RaceMate web (Fila 3): Actualizar bitácora con cronograma acordado (90% fin de semana, prox semana correcciones, online 22/11).
print("5. RaceMate web: Actualizando bitácora...")
update_bitacora(3, f"Reunión con Matías: Fin de esta semana proyecto armado en 90%. Siguiente semana ajustes y correcciones. 22/11 debe estar online por la carrera.")

# 6. RaceMate App (Nuevo trabajo): Urgente, deadline 22/11/2026, dev Gabi
print("6. Agregando RaceMate App...")
add_trabajo(
    cliente="RaceMate",
    dev="Gabi",
    titulo="RaceMate App - Licencias",
    estado="En curso",
    prioridad="Urgente",
    deadline="22/11/2026",
    descripcion="Adaptar la app para soportar el sistema de licencias.",
    initial_note=f"Reunión con Matías: Urgente. Mismas fechas que la web (online el 22/11 por la carrera)."
)

# 7. IEA (Fila 8): Urgente, deadline 15/11/2026, nuevos cambios finales recibidos
print("7. IEA Ingeniería: Actualizando a Urgente, deadline 15/11/2026 y bitácora...")
update_field(8, 'F', '15/11/2026')
update_prioridad(8, 'Urgente', 'Reunión con Matías: Enviaron nuevos cambios finales. Urgente por evento del 15/11/26.')

# 8. Henko (Fila 28): Estaba Pausado/Baja. Cambiar a En curso, Prioridad Normal
print("8. Henko: Cambiando a En curso y prioridad Normal...")
update_estado(28, 'En curso', 'Reunión con Matías: Ya hay material disponible, se arranca.')
update_prioridad(28, 'Normal')

# 9. Dhermaestetica: Ya está en Pausado con esa exacta aclaración.
print("9. Dhermaestetica: Ya está en Pausado con la nota de falta de fotos de cambio de etiquetas. Queda intacto.")

# 10. Collins (Fila 10: 'Desarrollo web en proceso'): Cambiar a Alta
print("10. Collins: Cambiando a prioridad Alta...")
update_prioridad(10, 'Alta', 'Reunión con Matías: Terminar páginas del sitio.')

# 11. Granotec (Fila 33: 'Avanzar proyecto web'): Cambiar a En curso, Alta, avance php8 y envios masivos
print("11. Granotec: Cambiando a En curso y prioridad Alta...")
update_estado(33, 'En curso', 'Reunión con Matías: Avanzar con sistema de migración a PHP 8 y envíos masivos.')
update_prioridad(33, 'Alta')
update_field(33, 'C', 'Migración PHP 8 y envíos masivos')

print("--- TODOS LOS CAMBIOS APLICADOS CON ÉXITO ---")

