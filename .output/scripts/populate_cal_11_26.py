import os
import sys
import json
from auth_google import get_gspread_client
from sync_to_sheets import FIELDS_16, apply_premium_formatting

SPREADSHEET_ID = "1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4"
TARGET_SHEET = "Cal 11-26"

ROWS_DATA = [
    # Header
    FIELDS_16,
    
    # 01 - 04/11/2026
    [
        "01",
        "04/11/2026",
        "Instagram, Facebook",
        "Story (Secuencia Interactiva)",
        "Interacción / Audiencia",
        "Requerimiento Cliente",
        (
            "Secuencia de 3 Stories interactivas (9:16) con branding RAPA:\n\n"
            "Story 1: Encuesta / Votación\n"
            "- Titular superior: \"¿QUÉ CAMIÓN MANEJÁS?\"\n"
            "- Sticker de votación 1: [ Ford 🚛 ] vs [ Volkswagen 🚚 ]\n"
            "- Sticker de votación 2 (al pie): \"¿Tu rol en ruta?\" [ Chofer / Transportista ] vs [ Mecánico / Taller ]\n\n"
            "Story 2: Caja de Preguntas Abierta\n"
            "- Titular: \"Queremos escucharte\"\n"
            "- Sticker de caja de preguntas: \"¿Qué repuesto te cuesta conseguir?\"\n"
            "- Subtexto: \"Tu respuesta nos sirve para armar el stock y los contenidos que se vienen.\"\n\n"
            "Story 3: Cierre con Derivación\n"
            "- Titular: \"¿Lo necesitás ahora mismo?\"\n"
            "- Frase central: \"Seguro lo tenemos: más de 22.000 artículos en stock permanente.\"\n"
            "- Sticker enlace / botón: \"Pedilo acá por WhatsApp\" (link directo a chat de atención comercial)."
        ),
        "¿Qué camión manejás? Queremos conocer tu flota para darte la solución exacta.",
        "-",
        "Respondé en la historia o hacé clic en el enlace para consultar tu repuesto por WhatsApp.",
        "#RAPA #CamionesPesados #FordCargo #VWConstellation #TransporteDeCarga #RepuestosPesados",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Pieza solicitada por el cliente para abrir el mes conociendo a la audiencia (alimenta contenido de diciembre). En Stories el copy es '-' según estándar oficial."
    ],

    # 02 - 09/11/2026
    [
        "02",
        "09/11/2026",
        "Instagram, Facebook",
        "Video Reel (Institucional)",
        "Institucional / Calidad",
        "Requerimiento Cliente",
        (
            "Video Reel institucional dinámico (15-20s) conmemorativo por el Día Mundial de la Calidad (12 de Noviembre):\n\n"
            "Toma 1 (0-4s):\n"
            "Detalle en macro de repuestos pesados impecables en estanterías/mostrador (engranajes, radiadores, embragues). Luz de estudio cuidada.\n"
            "Texto en pantalla: \"En el transporte de carga pesada, la calidad no se negocia.\"\n\n"
            "Toma 2 (5-9s):\n"
            "Personal de expedición inspeccionando etiqueta OEM y embalaje de una pieza antes de guardarla en caja de despacho.\n"
            "Texto en pantalla: \"Más de 70 años cuidando cada pieza que sube a tu camión.\"\n\n"
            "Toma 3 (10-15s):\n"
            "Camión en marcha en ruta al atardecer + remate institucional con logo RAPA y sello de garantía:\n"
            "Texto en pantalla: \"Día Mundial de la Calidad. RAPA SACIF · Respaldo en cada kilómetro.\""
        ),
        "Más de 70 años cuidando cada pieza. Día Mundial de la Calidad en RAPA.",
        (
            "En el transporte de carga pesada, la calidad no es un detalle: es la diferencia entre cumplir con el flete o quedar varado en la banquina. 🚛⚙️\n\n"
            "En el marco del Día Mundial de la Calidad, reafirmamos el compromiso que asumimos hace más de 70 años:\n\n"
            "🔹 Piezas seleccionadas y controladas para trabajo intensivo.\n"
            "🔹 Respaldo en repuestos para camiones Ford y Volkswagen.\n"
            "🔹 Asesoramiento técnico honesto para que lleves exactamente lo que tu unidad necesita.\n\n"
            "Tu camión merece componentes confiables. Nosotros te aseguramos el respaldo en cada viaje. 📦"
        ),
        "Hacé clic en el link de nuestra bio y consultá por el repuesto para tu camión.",
        "#DiaMundialDeLaCalidad #RAPA #RepuestosPesados #CamionerosArgentinos #CalidadGarantizada #Camiones #Ford #Volkswagen",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Reel institucional solicitado por el cliente con motivo del Día Mundial de la Calidad (12/11)."
    ],

    # 03 - 12/11/2026
    [
        "03",
        "12/11/2026",
        "Instagram, Facebook",
        "Carrusel Técnico (3 Slides)",
        "Producto / Venta",
        "Requerimiento Cliente",
        (
            "Carrusel técnico de producto (3 Slides) con fotografía cuidada de kit de service:\n\n"
            "Slide 1 (Portada):\n"
            "Composición cenital (flat lay) o perspectiva de taller con todos los elementos del service agrupados sobre mesa de trabajo limpia: filtros (aceite, combustible, aire, separador de agua), bidón de lubricante, tensores/correa y arandelas.\n"
            "Titular destacado: \"EL KIT DEL SERVICE PARA TU CAMIÓN FORD\"\n"
            "Bajada: \"Todo lo que lleva tu unidad en una sola foto\"\n\n"
            "Slide 2 (Detalle del Kit):\n"
            "Despiece fotográfico con flechas y etiquetas técnicas numeradas:\n"
            "1. Filtros primarios y secundarios de combustible.\n"
            "2. Filtro de aceite y separador de trampa.\n"
            "3. Filtro de aire de alta retención.\n"
            "4. Kit de correas y tensores auxiliares.\n"
            "Etiqueta destacada: \"Armado a medida según tu modelo y motorización\"\n\n"
            "Slide 3 (Cierre comercial):\n"
            "Caja lista para despacho con logo RAPA y etiqueta de destino.\n"
            "Texto de alto impacto: \"¿Te toca el service? Te armamos el kit para tu Ford y sale en el día.\"\n"
            "Llamado a guardar el posteo: \"💾 Guardá esta publicación para tu próximo mantenimiento.\""
        ),
        "¿Te toca el service? No salgas a buscar pieza por pieza: te armamos el kit para tu camión Ford y sale en el día.",
        (
            "¿Te toca el service? No salgas a buscar pieza por pieza: te armamos el kit para tu camión Ford y sale en el día. 🚛📦\n\n"
            "En RAPA simplificamos el mantenimiento preventivo de tu flota o tu unidad particular. Pasanos los datos de tu camión y te despachamos en un solo paquete todo lo necesario:\n\n"
            "✔️ Filtros de combustible, aceite y aire de máxima eficiencia.\n"
            "✔️ Correas y componentes de recambio periódico.\n"
            "✔️ Aplicación exacta para Ford Cargo y utilitarios pesados.\n\n"
            "Menos tiempo con el camión parado en el taller, más kilómetros facturando en la ruta. ⚙️\n\n"
            "Guardá este posteo para tenerlo a mano en tu próximo service. 📌"
        ),
        "Hacé clic en el link de nuestra bio y pedí la cotización del kit para tu modelo.",
        "#KitDeService #FordCargo #RepuestosFord #MantenimientoPreventivo #RAPASACIF #FiltrosPesados #Camioneros",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Pieza solicitada por el cliente. Se utiliza el texto y concepto exacto del cliente: '¿Te toca el service? No salgas a buscar pieza por pieza: te armamos el kit para tu camión Ford y sale en el día. Guardá este posteo para el próximo service.'"
    ],

    # 04 - 16/11/2026
    [
        "04",
        "16/11/2026",
        "Instagram, Facebook",
        "Story (Trivia / Dinámica)",
        "Interacción / Producto",
        "Requerimiento Cliente",
        (
            "Secuencia de 2 Stories dinámicas (9:16) con juego visual de stock:\n\n"
            "Story 1: Trivia visual (Zoom extremo)\n"
            "- Fotografía en macro extremo (primerísimo plano cerrado) de la textura, estrías o engranaje de un repuesto pesado (ej: bendix, tensor de correa o válvula).\n"
            "- Titular superior: \"ADIVINÁ LA PIEZA 🔍\"\n"
            "- Subtítulo: \"A ver qué tan buen ojo tenés en repuestos pesados.\"\n"
            "- Sticker interactivo de encuesta / opciones:\n"
            "  Opción A: Tensor de distribución\n"
            "  Opción B: Piñón de arranque\n"
            "  Opción C: Válvula de freno\n"
            "- Texto al pie: \"Mañana revelamos la respuesta...\"\n\n"
            "Story 2: Revelación de la pieza\n"
            "- Plano general de la pieza completa sobre fondo oscuro institucional.\n"
            "- Sello gráfico diagonal de alto impacto: \"¡RESPUESTA CORRECTA!\" + Sello oficial \"EN STOCK INMEDIATO\".\n"
            "- Ficha rápida de aplicación (para qué camión aplica).\n"
            "- Sticker de enlace a WhatsApp: \"Consultar disponibilidad y precio\"."
        ),
        "Trivia RAPA: ¿Reconocés este repuesto con sólo ver un detalle en zoom?",
        "-",
        "Tocá en el sticker de la historia para votar y consultanos por WhatsApp.",
        "#TriviaCamionera #AdivinaLaPieza #RepuestosPesados #RAPASACIF #StockCamiones #MecanicosArgentinos",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Trivia solicitada por el cliente. En Stories el copy es '-' según estándar oficial."
    ],

    # 05 - 18/11/2026
    [
        "05",
        "18/11/2026",
        "Instagram, Facebook",
        "Carrusel Educativo (3 Slides)",
        "Educativo / Técnico",
        "Requerimiento Cliente",
        (
            "Carrusel educativo técnico (3 Slides) orientado a detección temprana de fallas mecánicas:\n\n"
            "Slide 1 (Portada):\n"
            "Fotografía en primer plano de un tensor de correa de camión pesado con fondo de taller mecánico desenfocado.\n"
            "Titular destacado de alto impacto: \"5 SEÑALES DE QUE EL TENSOR DE CORREA PIDE RECAMBIO\"\n"
            "Subtítulo de advertencia: \"No esperes a cortar en plena ruta\"\n\n"
            "Slide 2 (Las 5 Señales Técnicas):\n"
            "Diseño estructurado con íconos técnicos y textos claros:\n"
            "1. Ruido o chirrido agudo al arrancar o acelerar.\n"
            "2. Vibración u oscilación visible en el brazo tensor con motor en marcha.\n"
            "3. Desgaste desparejo en los bordes de la correa de accesorios.\n"
            "4. Pérdida de tensión o juego excesivo en el rodamiento de la polea.\n"
            "5. Manchas de óxido o fuga de grasa sellada en el pivote del tensor.\n\n"
            "Slide 3 (Solución y Stock RAPA):\n"
            "Imagen del tensor y correa legítimos listos en caja.\n"
            "Titular de cierre: \"Tenemos tensores y correas para camiones Ford en stock permanente.\"\n"
            "Llamado a la acción: \"Consultá con el modelo de tu unidad y recibilo en el día.\""
        ),
        "5 señales de que el tensor de correa pide recambio: evitalo antes de cortar en viaje.",
        (
            "5 señales de que el tensor de correa pide recambio. ⚠️🚛\n\n"
            "El tensor mantiene la presión exacta sobre la correa de accesorios para mover la bomba de agua, el alternador y el compresor. Si falla, el riesgo de recalentamiento o corte en plena marcha es inminente.\n\n"
            "🔍 Prestá atención a estos síntomas en tu camión:\n"
            "1️⃣ Chirrido metálico o zumbido continuo al acelerar.\n"
            "2️⃣ Oscilación visible de la polea con el motor encendido.\n"
            "3️⃣ Desgaste prematuro o deshilachado en la correa.\n"
            "4️⃣ Juego axial o juego en el rulemán del tensor.\n"
            "5️⃣ Manchas de óxido o pérdida de lubricación en el mecanismo.\n\n"
            "Tenemos tensores y correas para camiones Ford en stock. Consultá con el modelo de tu unidad y viajá tranquilo con repuestos confiables. ⚙️📦"
        ),
        "Hacé clic en el link de nuestra bio y cotizá con el modelo de tu camión.",
        "#TensorDeCorrea #RepuestosFord #FordCargo #MecanicaPesada #MantenimientoDeCamiones #RAPASACIF",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Pieza solicitada por el cliente. Respeta el titular exacto sugerido por el cliente: '5 señales de que el tensor de correa pide recambio' y copy de cierre: 'Tenemos tensores y correas para camiones Ford en stock. Consultá con el modelo de tu unidad.'"
    ],

    # 06 - 20/11/2026
    [
        "06",
        "20/11/2026",
        "Instagram, Facebook",
        "Placa Estática",
        "Efeméride / Institucional",
        "Requerimiento Cliente",
        (
            "Placa institucional conmemorativa de diseño sobrio, elegante y patriótico:\n\n"
            "- Fondo: Fotografía de camión de carga pesada transitando una ruta abierta argentina al amanecer con sutil degradé celeste y blanco en la parte superior e inferior.\n"
            "- Tipografía central institucional:\n"
            "  \"20 DE NOVIEMBRE · DÍA DE LA SOBERANÍA NACIONAL\"\n"
            "  \"Homenaje a quienes recorren cada kilómetro del país 🇦🇷\"\n"
            "- Recuadro inferior destacado de atención comercial (aviso operativo):\n"
            "  \"⚠️ Información de fin de semana largo:\n"
            "  Viernes 20: Atención habitual.\n"
            "  Lunes 23 de Noviembre (Feriado Nacional): Nuestro local permanecerá cerrado. Retomamos entregas y despachos el martes 24.\"\n"
            "- Logo oficial de RAPA SACIF en la esquina inferior derecha."
        ),
        "20 de noviembre · Día de la Soberanía Nacional. Homenaje a quienes recorren cada kilómetro del país.",
        (
            "20 de noviembre · Día de la Soberanía Nacional. Homenaje a quienes recorren cada kilómetro del país. 🇦🇷🚛\n\n"
            "Hoy recordamos la Vuelta de Obligado y a quienes defendieron lo nuestro con coraje e integridad. Y desde RAPA, saludamos con orgullo a los choferes y transportistas que todos los días mueven el país por sus rutas, uniendo pueblos, ciudades y economías.\n\n"
            "📢 Información importante sobre este fin de semana largo:\n"
            "El lunes 23 de noviembre (feriado nacional) nuestras instalaciones permanecerán cerradas por receso patrio.\n"
            "Anticipá tus pedidos y consultas para salir a la ruta con todo en orden. Retomamos la atención y los despachos habituales el martes 24 a primera hora. 📦"
        ),
        "Hacé clic en el link de nuestra bio para dejar tu consulta previa al feriado.",
        "#DiaDeLaSoberaniaNacional #SoberaniaNacional #OrgulloArgentino #CamionerosArgentinos #RutasArgentinas #RAPASACIF",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Placa de efeméride solicitada por el cliente. Utiliza el copy y aviso exacto del cliente: '20 de noviembre · Día de la Soberanía Nacional. Homenaje a quienes recorren cada kilómetro del país. Hoy recordamos la Vuelta de Obligado y a quienes defendieron lo nuestro. Y saludamos a los que todos los días mueven el país por sus rutas 🇦🇷' + aviso finde largo del feriado lunes 23/11."
    ],

    # 07 - 25/11/2026
    [
        "07",
        "25/11/2026",
        "Instagram, Facebook",
        "Video Reel (Operativo)",
        "Servicio / Logística",
        "Requerimiento Cliente",
        (
            "Video Reel ágil y dinámico (15-30s) en formato 'Un pedido en 30 segundos' con cronómetro digital visible en pantalla:\n\n"
            "Segundo 0 a 5:\n"
            "Entrada del mensaje por WhatsApp en la computadora del asesor con el pedido de repuestos. Suena un 'beep' ágil.\n"
            "Cronómetro arranca: 00:01... 00:05.\n\n"
            "Segundo 6 a 15:\n"
            "Plano secuencia rápido por los pasillos del depósito de RAPA. Operario toma la pieza de la estantería (radiador / kit embrague), escanea el código de barras y la coloca en el carro de picking.\n"
            "Texto en pantalla: \"22.000 artículos en stock permanente.\"\n\n"
            "Segundo 16 a 24:\n"
            "Mesa de embalaje: empaque seguro, precintado con cinta reforzada de RAPA y pegado de la etiqueta del expreso/transporte.\n"
            "Texto en pantalla: \"Embalado para que llegue intacto a destino.\"\n\n"
            "Segundo 25 a 30:\n"
            "Entrega de la caja en mostrador de despacho o carga al flete de salida.\n"
            "Cronómetro se frena en 00:30.\n"
            "Remate en pantalla: \"Del pedido al despacho en el día. En RAPA tu camión no espera.\""
        ),
        "Del pedido al despacho en el día: mirá cómo sale una encomienda en 30 segundos en RAPA.",
        (
            "Cuando tu camión está parado esperando un repuesto, cada hora cuenta. ⏱️🚛\n\n"
            "En RAPA organizamos nuestra logística para darte la respuesta más rápida del mercado:\n\n"
            "📦 Más de 22.000 artículos disponibles en stock real.\n"
            "⚡ Preparación inmediata y embalaje reforzado.\n"
            "🚚 Despachos en el día a terminales y expresos de todo el país.\n\n"
            "No pierdas tiempo recorriendo mostradores sin respuesta. Mandanos tu consulta por WhatsApp y tené tu repuesto en camino hoy mismo. 📲"
        ),
        "Hacé clic en el link de nuestra bio y hacé tu pedido por WhatsApp.",
        "#LogisticaPesada #DespachosEnElDia #RAPASACIF #RepuestosCamiones #StockPermanente #Camioneros #EnviosATodoElPais",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Reel solicitado por el cliente: 'Del pedido al despacho en el día' (Un pedido en 30 segundos con contador de tiempo en pantalla)."
    ],

    # 08 - 27/11/2026
    [
        "08",
        "27/11/2026",
        "Instagram, Facebook",
        "Story (Juego Interactivo)",
        "Educativo / Interacción",
        "Requerimiento Cliente",
        (
            "Secuencia de 2 Stories dinámicas (9:16) con dinámica 'Mito o Verdad en motores diésel':\n\n"
            "Story 1: La Pregunta / Votación\n"
            "- Titular superior con estética de advertencia mecánica: \"MITO O VERDAD: MOTORES DIÉSEL 🔧\"\n"
            "- Frase central en placa:\n"
            "  «El filtro de combustible es tan importante como el de aceite.»\n"
            "- Sticker interactivo de votación de Instagram:\n"
            "  [ Mito ❌ ] vs [ Verdad ✅ ]\n"
            "- Texto al pie: \"Votá arriba antes de ver la explicación en la próxima historia...\"\n\n"
            "Story 2: La Explicación Técnica y Cierre de Mes\n"
            "- Titular: \"¡ES TOTALMENTE VERDAD! ✅\"\n"
            "- Explicación clara:\n"
            "  \"Los sistemas de inyección modernos (Common Rail) trabajan a presiones altísimas. Una micropartícula o una gota de agua que pase el filtro destruye los inyectores y la bomba de alta presión en miles de kilómetros.\"\n"
            "- Consejo RAPA: \"Cambiá siempre los filtros primario y separador con repuestos de calidad garantizada.\"\n"
            "- Sticker de derivación a WhatsApp: \"Cotizá tus filtros para Ford o Volkswagen\"."
        ),
        "Mito o Verdad en motores diésel: ¿el filtro de combustible importa tanto como el de aceite?",
        "-",
        "Tocá en el sticker para votar y consultanos por tus filtros en el enlace de la bio.",
        "#MitoOVerdad #MotoresDiesel #InyeccionDiesel #FiltrosDeCombustible #MantenimientoCamiones #RAPASACIF",
        "Pendiente",
        "Pendiente",
        "-",
        "-",
        "Juego de historias sugerido por el cliente: 'Mito o verdad: motores diésel' con el ejemplo exacto: 'El filtro de combustible es tan importante como el de aceite'. En Stories el copy es '-' según estándar oficial."
    ]
]

def main():
    gc = get_gspread_client()
    print(f"Abriendo Google Sheet: {SPREADSHEET_ID}...")
    ss = gc.open_by_key(SPREADSHEET_ID)

    try:
        ws = ss.worksheet(TARGET_SHEET)
        print(f"La pestaña '{TARGET_SHEET}' ya existe.")
    except Exception:
        print(f"Creando la pestaña '{TARGET_SHEET}'...")
        ws = ss.add_worksheet(title=TARGET_SHEET, rows="100", cols="20")

    print(f"Cargando {len(ROWS_DATA)} filas (1 encabezado + 8 piezas)...")
    ws.clear()
    ws.update(values=ROWS_DATA, range_name='A1')

    print("Aplicando formato estético oficial y validaciones...")
    apply_premium_formatting(ws, len(ROWS_DATA), len(FIELDS_16), ss)

    print(f"✅ Calendario de RAPA para Noviembre 2026 creado con éxito en '{TARGET_SHEET}'.")

if __name__ == "__main__":
    main()
