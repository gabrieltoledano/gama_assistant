"""
Mapeo exhaustivo y preciso de todos los trabajos del Google Doc.
Devs: Maxi, Gabi
Estados: Pendiente, En curso, Finalizado, Pausado, Cancelado
"""

ITEMS = [
    # --- SECCIÓN MAXI ---
    # En curso:
    {
        "dev": "Maxi",
        "cliente": "Collins",
        "titulo": "Desarrollo 3 sitios web",
        "estado": "En curso",
        "deadline": "30/10/2026",
        "descripcion": "Desarrollo de 3 sitios web presupuestados.",
        "bitacora": "[06/11/2026] Aprobaron presupuesto 3 sitios. Deadline teórico 30/10/26. ESPERANDO MOCKUP."
    },
    {
        "dev": "Maxi",
        "cliente": "Goar Publicidad",
        "titulo": "Cambios en sitio web",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Cambios y ajustes en el sitio web.",
        "bitacora": "[06/11/2026] Cambios en el sitio web. RESPONDIERON."
    },

    # Stand by (Pausado):
    {
        "dev": "Maxi",
        "cliente": "Destin",
        "titulo": "Catálogo web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Catálogo de productos.",
        "bitacora": "[06/11/2026] Esperando feedback."
    },
    {
        "dev": "Maxi",
        "cliente": "ARD",
        "titulo": "Ajustes y modificaciones web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Correcciones del sitio actual y carpeta de modificaciones con cosas nuevas.",
        "bitacora": "[06/11/2026] Drive: https://drive.google.com/drive/folders/1sVwxJzO6pOxwXjLJKiEWo5Ro7_agrZwx - Instrucciones Parte2.pdf son correcciones del sitio actual. Carpeta MODIFICACIONES son cosas nuevas para aplicarle al sitio."
    },
    {
        "dev": "Maxi",
        "cliente": "Henko",
        "titulo": "Desarrollo web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Desarrollo web presentado.",
        "bitacora": "[06/11/2026] Se presentó, esperando feedback."
    },
    {
        "dev": "Maxi",
        "cliente": "Terapia Ocupacional",
        "titulo": "Desarrollo web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Desarrollo web.",
        "bitacora": "[06/11/2026] Esperando feedback de Salva."
    },
    {
        "dev": "Maxi",
        "cliente": "Alpros",
        "titulo": "Desarrollo WEB Wordpress",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Desarrollo WEB Wordpress.",
        "bitacora": "[06/11/2026] Esperando feedback."
    },
    {
        "dev": "Maxi",
        "cliente": "Amor Amarillo",
        "titulo": "Reunión y promociones web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Planificación y ajustes de promociones en sitio.",
        "bitacora": "[06/11/2026] Se viene meet con las clientas - tema promos."
    },
    {
        "dev": "Maxi",
        "cliente": "Multiperchas",
        "titulo": "Finalizar landings y migración",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Finalizar landings y migración (60k).",
        "bitacora": "[06/11/2026] Falta reunión de Mati con el cliente. 60k migración ESPERANDO CONFIRMACIÓN."
    },

    # Finalizados:
    {
        "dev": "Maxi",
        "cliente": "Dhermaestetica",
        "titulo": "SEO técnico Search Console",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Configuración Search Console, sitemap, robots, llms.txt y desindexación.",
        "bitacora": "[06/11/2026] Falta Search Console: sitemap.xml, robots.txt y LLMS.txt. Ver 'problemas' redirecciones, no indexación, error 404, etc. Desindexar páginas inexistentes. URL canónica."
    },
    {
        "dev": "Maxi",
        "cliente": "Elgirode180",
        "titulo": "Migración y fin de proyecto",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Migración y cierre de proyecto.",
        "bitacora": "[06/11/2026] Migración y fin de proyecto."
    },
    {
        "dev": "Maxi",
        "cliente": "Zanellato",
        "titulo": "Fin de proyecto",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Fin de proyecto.",
        "bitacora": "[06/11/2026] Fin de proyecto ?????????"
    },
    {
        "dev": "Maxi",
        "cliente": "SummitAgro AR",
        "titulo": "Publicación slide y menú IWAI 25 Años",
        "estado": "Finalizado",
        "deadline": "25/09/2026",
        "descripcion": "Publicar slide IWAI en Smart Slider y crear item de menú.",
        "bitacora": "[06/11/2026] Nuevo drone ver email. Se publica miércoles 25/09 8 AM. Link en menú después de home 'IWAI: 25 Años'. Publicar slide en Smart Slider - Crear slide de IWAI - Crear item de menú."
    },
    {
        "dev": "Maxi",
        "cliente": "GTStudio",
        "titulo": "Checklist fin de proyecto y mantenimiento",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Confección de checklists internos.",
        "bitacora": "[06/11/2026] Confeccionar checklist de fin de proyecto y de mantenimiento mensual."
    },

    # --- SECCIÓN GABI ---
    # En curso:
    {
        "dev": "Gabi",
        "cliente": "Shimano",
        "titulo": "Desarrollo web presupuestado",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Proyecto aprobado.",
        "bitacora": "[06/11/2026] Aprobaron presupuesto."
    },
    {
        "dev": "Gabi",
        "cliente": "Baic",
        "titulo": "Fin de proyecto y entrega",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Cierre y entrega de proyecto.",
        "bitacora": "[06/11/2026] Se viene fin de proyecto y ver fin de proyecto."
    },
    {
        "dev": "Gabi",
        "cliente": "RaceMate",
        "titulo": "Finalizar proyecto",
        "estado": "En curso",
        "deadline": "22/11/2026",
        "descripcion": "Finalizar proyecto RaceMate.",
        "bitacora": "[06/11/2026] Finalizar proyecto. Deadline 22, tenerlo una semana antes mínimo."
    },
    {
        "dev": "Gabi",
        "cliente": "IEA Ingeniería",
        "titulo": "Finalización y migración",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Finalización y migración del sitio.",
        "bitacora": "[06/11/2026] Del lado del cliente esperando para finalizar y migrar."
    },
    {
        "dev": "Gabi",
        "cliente": "Dhermaestetica",
        "titulo": "Desarrollo Fase 2",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Desarrollo Fase 2 según documento.",
        "bitacora": "[06/11/2026] Se aprobó fase 2 (documento)."
    },
    {
        "dev": "Gabi",
        "cliente": "From Patagonia",
        "titulo": "Maquetado HTML y SMTP Maquiphenol",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Transformar a HTML el de from patagonia y configurar SMTP.",
        "bitacora": "[06/11/2026] Transformar a HTML el de from patagonia y configurar el SMTP."
    },
    {
        "dev": "Gabi",
        "cliente": "Rapa",
        "titulo": "Aviso actualización Sheet Marketing",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Aviso y sincronización de marketing.",
        "bitacora": "[06/11/2026] Marketing avisar a Cande que actualizamos el sheet."
    },
    {
        "dev": "Gabi",
        "cliente": "DPK",
        "titulo": "Ajustes y pruebas de sitio",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Ajustes de pruebas y revisión de email.",
        "bitacora": "[06/11/2026] Para fin de semana lograr tener todo para hacer pruebas y ver email 'Comentarios DPK'."
    },
    {
        "dev": "Gabi",
        "cliente": "Collins",
        "titulo": "Desarrollo web en proceso",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Desarrollo en proceso.",
        "bitacora": "[06/11/2026] En proceso."
    },
    {
        "dev": "Gabi",
        "cliente": "Luxcar",
        "titulo": "Desarrollo Chery y Lynk&Co",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Desarrollo sitios Chery y Link&Co.",
        "bitacora": "[06/11/2026] Chery y Link&Co esperando para arrancar."
    },
    {
        "dev": "Gabi",
        "cliente": "Hogar Obrero",
        "titulo": "Desarrollo sitio web",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Desarrollo sitio web aprobado.",
        "bitacora": "[06/11/2026] APROBADO. Comenzar semana que viene."
    },
    {
        "dev": "Gabi",
        "cliente": "Auting",
        "titulo": "Desarrollo web confirmado",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Desarrollo web.",
        "bitacora": "[06/11/2026] Confirmado."
    },
    {
        "dev": "Gabi",
        "cliente": "Pm70",
        "titulo": "Migración de servidor y renovación",
        "estado": "En curso",
        "deadline": "20/11/2026",
        "descripcion": "Migración de servidor por renovación del 20 nov.",
        "bitacora": "[06/11/2026] 20 nov se renueva - migración de servidor."
    },

    # Pendientes / Para empezar:
    {
        "dev": "Gabi",
        "cliente": "Faen",
        "titulo": "Cotizar posicionamiento WEB",
        "estado": "Pendiente",
        "deadline": "",
        "descripcion": "Presupuestar SEO / Posicionamiento web.",
        "bitacora": "[06/11/2026] Cotizar posicionamiento WEB."
    },
    {
        "dev": "Gabi",
        "cliente": "GTStudio",
        "titulo": "Boilerplate Pocket",
        "estado": "Pendiente",
        "deadline": "",
        "descripcion": "Terminar boilerplate para aplicar en Henko y Terapia.",
        "bitacora": "[06/11/2026] Terminar para aplicar en Henko y Terapia."
    },
    {
        "dev": "Gabi",
        "cliente": "GTStudio",
        "titulo": "Boilerplate Gama Code",
        "estado": "Pendiente",
        "deadline": "",
        "descripcion": "Terminar plataforma definitiva Gama Code.",
        "bitacora": "[06/11/2026] Terminar para comenzar la plataforma definitiva."
    },
    {
        "dev": "Gabi",
        "cliente": "GTStudio",
        "titulo": "Migraciones Gama DNSs",
        "estado": "Pendiente",
        "deadline": "",
        "descripcion": "Depuración de DNSs y dominios deprecados.",
        "bitacora": "[06/11/2026] Tema DNSs dominios que quedan deprecados."
    },

    # Stand by (Pausado):
    {
        "dev": "Gabi",
        "cliente": "Granotec",
        "titulo": "Avanzar proyecto web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Avanzar proyecto web Granotec.",
        "bitacora": "[06/11/2026] Avanzar proyecto."
    },
    {
        "dev": "Gabi",
        "cliente": "Baic",
        "titulo": "Migración de servidor",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Preparar y enviar migración a Fabián.",
        "bitacora": "[06/11/2026] Migración preparar y enviar a Fabián. Esperando Feedback."
    },
    {
        "dev": "Gabi",
        "cliente": "Dhermaestetica",
        "titulo": "Cotizar requerimientos Discord",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Cotización según documento en Discord.",
        "bitacora": "[06/11/2026] Cotizar doc en discord."
    },
    {
        "dev": "Gabi",
        "cliente": "Entertek Solutions",
        "titulo": "Actualizar lista de precios Officetrack",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Actualizar lista de precios y enviar.",
        "bitacora": "[06/11/2026] Actualizar lista de precios y enviar."
    },
    {
        "dev": "Gabi",
        "cliente": "Ori-tec",
        "titulo": "Definir presupuesto aprobado",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Aprobaron presupuesto. Definir cuál aceptaron entre varios.",
        "bitacora": "[06/11/2026] Aprobaron presupuesto. REGISTRAR DEFINIR QUÉ ACEPTARON YA QUE ERAN VARIOS PRESUPUESTOS."
    },
    {
        "dev": "Gabi",
        "cliente": "CEM Argentina",
        "titulo": "Ajustes web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Ajustes del sitio web.",
        "bitacora": "[06/11/2026] Ajustes - Falta material."
    },
    {
        "dev": "Gabi",
        "cliente": "KM0",
        "titulo": "Registro de proyecto aprobado",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Proyecto aprobado KM0.",
        "bitacora": "[06/11/2026] APROBADO REGISTRAR."
    },
    {
        "dev": "Gabi",
        "cliente": "GTStudio",
        "titulo": "Plataforma Agentes IA",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Avanzar plataforma base de agentes.",
        "bitacora": "[06/11/2026] Avanzar plataforma base."
    },
    {
        "dev": "Gabi",
        "cliente": "Multiperchas",
        "titulo": "Landings pendientes",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Landings pendientes de desarrollo.",
        "bitacora": "[06/11/2026] Landings pendientes."
    },
    {
        "dev": "Gabi",
        "cliente": "Electroshop",
        "titulo": "Ecommerce",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Desarrollo y ajustes tienda online.",
        "bitacora": "[06/11/2026] Dando vuelta ecommerce."
    },
    {
        "dev": "Gabi",
        "cliente": "Karaoke producciones",
        "titulo": "Backups FTP y almacenamiento Contabo",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Cuenta FTP para bajar backups y ticket a Contabo para extender Storage.",
        "bitacora": "[06/11/2026] Cuenta FTP para bajar backups + ticket a Contabo para extender Storage."
    },
    {
        "dev": "Gabi",
        "cliente": "Tandil Maraton",
        "titulo": "Cotización web",
        "estado": "Pausado",
        "deadline": "",
        "descripcion": "Cotización de sitio web para Salvador.",
        "bitacora": "[06/11/2026] Cotizar a Salvador."
    },

    # Finalizados:
    {
        "dev": "Gabi",
        "cliente": "Ospical",
        "titulo": "Configuración SMTP formularios",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Pruebas de SMTP en producción para formularios.",
        "bitacora": "[06/11/2026] Form no anda - Probar ambos SMTP en producción y ver cuál anda y cuál no. Si anda uno solo enviar todo desde esa cuenta."
    },
    {
        "dev": "Gabi",
        "cliente": "From Patagonia",
        "titulo": "Dominio y SMTP Maquiphenol",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Delegación de dominio maqui-antioxidante.com a Hostinger y configuración SMTP.",
        "bitacora": "[06/11/2026] Pendiente que deleguen maqui-antioxidante.com a Hostinger. El de Tiendanube enviar forms a info@maquiphenol.com. Los otros enviar y recibir desde info@maquiphenol.com chequear asunto con sitio ESPERANDO SMTP."
    },
    {
        "dev": "Gabi",
        "cliente": "From Patagonia",
        "titulo": "Presupuesto pack horas Tiendanube",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Presupuesto pack horas ajustes web Tiendanube Maquiphenol.",
        "bitacora": "[06/11/2026] Presupuesto pack horas ajustes WEB tiendanube."
    },
    {
        "dev": "Gabi",
        "cliente": "Mazfren",
        "titulo": "Correcciones web",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Correcciones según email de Mazfren.",
        "bitacora": "[06/11/2026] Correcciones email 'Fwd: correcciones web mazfren'."
    },
    {
        "dev": "Gabi",
        "cliente": "Ospical",
        "titulo": "Publicación de cambios y cotización",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Subir sitio y cotizar últimos 3 mails.",
        "bitacora": "[06/11/2026] Subir sitio. Publicar cambios. COTIZAR ÚLTIMOS 3 MAILS."
    },
    {
        "dev": "Gabi",
        "cliente": "Ori-tec",
        "titulo": "Cotización restyling y catálogo",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotización restyling general, optimización de imágenes, nombres de catálogo y SEO.",
        "bitacora": "[06/11/2026] Cotizar tareas: Restyling general, upgrade de estilo, optimizar imágenes de catálogo y nombres, plantear imágenes distintas para productos que repiten foto, nombres más entendibles, SEO aparte."
    },
    {
        "dev": "Gabi",
        "cliente": "Auting",
        "titulo": "Cotización restyling 3 sitios",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotización restyling basado en Discord (Básico, Básico + 4hs, Básico + 8hs) y SEO aparte.",
        "bitacora": "[06/11/2026] Cotizar restyling basado en Discord: Básico + Básico más 4hs + Básico más 8hs son 3 sitios. Cotizar aparte update de SEO."
    },
    {
        "dev": "Gabi",
        "cliente": "Transmej",
        "titulo": "Migración a producción",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Migración del sitio a producción.",
        "bitacora": "[06/11/2026] Migrar a prod."
    },
    {
        "dev": "Gabi",
        "cliente": "Cocchiola",
        "titulo": "Revisión faltantes con Mati",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Coordinación de pendientes con Mati.",
        "bitacora": "[06/11/2026] Hablar con Mati por faltantes."
    },
    {
        "dev": "Gabi",
        "cliente": "GTStudio",
        "titulo": "Prompt arquitectura proyecto IA",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Preparar prompt de arquitectura para integración de proyecto.",
        "bitacora": "[06/11/2026] Preparar el prompt para que Mati pueda armar el proyecto con coherencia para integrar con la nuestra."
    },
    {
        "dev": "Gabi",
        "cliente": "From Patagonia",
        "titulo": "Backup y migración Maquiphenol (Etapa 1)",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Backup de maquiphenol.com y migración de tienda fuera del subdominio.",
        "bitacora": "[06/11/2026] Etapa 1 backup de maquiphenol.com y migración de tienda afuera del subdominio. CONFIRMADO MIGRACIONES."
    },
    {
        "dev": "Gabi",
        "cliente": "IQC",
        "titulo": "Subir cambios web",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Publicación de cambios y ajustes en web.",
        "bitacora": "[06/11/2026] Subir cambios, ver ajustes."
    },
    {
        "dev": "Gabi",
        "cliente": "Cordon Andino",
        "titulo": "Diseño de nueva pieza",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Creación de pieza gráfica.",
        "bitacora": "[06/11/2026] Nueva pieza."
    },
    {
        "dev": "Gabi",
        "cliente": "From Patagonia",
        "titulo": "Restyling Tiendanube Maquiphenol",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Restyling tienda.maquiphenol.com (primero Retina).",
        "bitacora": "[06/11/2026] Primero retina. Aprobado restyling Tiendanube tienda.maquiphenol.com esperando material."
    },
    {
        "dev": "Gabi",
        "cliente": "Nexa",
        "titulo": "Presupuesto desarrollo web",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Presupuesto rehacer sitio a medida y WordPress.",
        "bitacora": "[06/11/2026] Presupuesto rehacer https://nexa.com.ar/ a medida y wordpress."
    },
    {
        "dev": "Gabi",
        "cliente": "Microplast",
        "titulo": "Presupuesto web",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Elaboración de presupuesto web urgente.",
        "bitacora": "[06/11/2026] Presupuesto lo antes posible."
    },
    {
        "dev": "Gabi",
        "cliente": "Ospical",
        "titulo": "Revisión lista proveedores y PDF",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Email lista de proveedores + PDF preventivo.",
        "bitacora": "[06/11/2026] Ver email de lista de proveedores + PDF preventivo."
    },
    {
        "dev": "Gabi",
        "cliente": "Libreria Bahia",
        "titulo": "Cotización contenidos y mantenimiento web",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotizar piezas (4, 6 y 8) + historia FB/IG + mantenimiento web 2 sitios (SEO y web).",
        "bitacora": "[06/11/2026] Cotizar contenidos x 4,6 y 8 piezas + 1 historia (FB + IG) + mantenimiento web de 2 sitios (SEO y separado mantenimiento WEB)."
    },
    {
        "dev": "Gabi",
        "cliente": "Faen",
        "titulo": "Botón WhatsApp flotante",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Implementación de botón flotante de WhatsApp ($40k).",
        "bitacora": "[06/11/2026] $40k aprobado - whatsapp flotante REGISTRAR FACTURAR."
    },
    {
        "dev": "Gabi",
        "cliente": "Coop. Ascensión",
        "titulo": "Reparación error CMS y envío de correos",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Corrección de error en CMS y servicio SMTP.",
        "bitacora": "[06/11/2026] Error en CMS y envío de mails."
    },
    {
        "dev": "Gabi",
        "cliente": "IQC",
        "titulo": "Modificaciones web achicamiento",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Ajustes de estructura web según email.",
        "bitacora": "[06/11/2026] Modificaciones web por achicamiento - ver email."
    },
    {
        "dev": "Gabi",
        "cliente": "IEA Ingeniería",
        "titulo": "Cotización One page y secciones",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotizar One page + 3 o 4 páginas separadas.",
        "bitacora": "[06/11/2026] One page + 3 o 4 páginas separadas COTIZAR."
    },
    {
        "dev": "Gabi",
        "cliente": "Cordon Andino",
        "titulo": "Diseño piezas primavera",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Campaña piezas primavera.",
        "bitacora": "[06/11/2026] Piezas primavera."
    },
    {
        "dev": "Gabi",
        "cliente": "Collins",
        "titulo": "Presupuesto consolidado sitios",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Presupuesto de 2 sitios más Collins.",
        "bitacora": "[06/11/2026] Los dos sitios ya presupuestados + Collins."
    },
    {
        "dev": "Gabi",
        "cliente": "Cocchiola",
        "titulo": "Ajustes web slider y sobre nosotros",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Slider ancho completo, imágenes en Sobre Nosotros y carga de productos.",
        "bitacora": "[06/11/2026] Slider más lindo y ancho completo. Meter varias imágenes en sobre nosotros. Se espera que envíen pedido de cambios y carga de productos."
    },
    {
        "dev": "Gabi",
        "cliente": "Global Humanitaria",
        "titulo": "Revisión Search Console",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Control de indexación y métricas en Google Search Console.",
        "bitacora": "[06/11/2026] Revisar cómo quedó Global y ver el otro dominio para ver data en Search Console."
    },
    {
        "dev": "Gabi",
        "cliente": "ATE Capital",
        "titulo": "Nuevo módulo de viviendas",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Desarrollo módulo de viviendas urgente.",
        "bitacora": "[06/11/2026] Nuevo módulo de viviendas URGENTE."
    },
    {
        "dev": "Gabi",
        "cliente": "Pm70",
        "titulo": "Actualización tema y PHP 8",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Compra de tema y migración a PHP 8.",
        "bitacora": "[06/11/2026] Se va a comprar el tema para actualizarlo y pasar a PHP8."
    },
    {
        "dev": "Gabi",
        "cliente": "Ventry",
        "titulo": "Edición de video",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Edición de video de Matías.",
        "bitacora": "[06/11/2026] Hacer edición del video de Matías."
    },
    {
        "dev": "Gabi",
        "cliente": "Roig Academy",
        "titulo": "Tareas web Clickup",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Resolución de tareas pendientes en ClickUp.",
        "bitacora": "[06/11/2026] Tareas pendientes ClickUp."
    },
    {
        "dev": "Gabi",
        "cliente": "Pm70",
        "titulo": "Mantenimiento web aprobado",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Confirmación y aviso de mantenimiento web.",
        "bitacora": "[06/11/2026] MANDAR MAIL - aprobado mantenimiento web."
    },
    {
        "dev": "Gabi",
        "cliente": "Meta Solutions",
        "titulo": "Cotizar web e imagen corporativa",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotización de pack web más branding institucional.",
        "bitacora": "[06/11/2026] Cotizar pack web + imagen corporativa."
    },
    {
        "dev": "Gabi",
        "cliente": "Faen",
        "titulo": "Cotización pedido por email",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Presupuestar requerimiento recibido por email.",
        "bitacora": "[06/11/2026] Cotizar pedido por email."
    },
    {
        "dev": "Gabi",
        "cliente": "Offgrid",
        "titulo": "Cotización sitio 4 secciones y simulador",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotización web: 4 secciones, catálogo y simulador.",
        "bitacora": "[06/11/2026] Cotización ver hilo - 4 secciones - catálogo - simulador."
    },
    {
        "dev": "Gabi",
        "cliente": "GTStudio",
        "titulo": "Reconfiguración backups ATE y GamaDigital",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Reconfiguración de copias de seguridad de servidores.",
        "bitacora": "[06/11/2026] Reconfigurar backups ATE, GamaDigital."
    },
    {
        "dev": "Gabi",
        "cliente": "Dhermaestetica",
        "titulo": "Cotización urgente",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Cotización de tareas.",
        "bitacora": "[06/11/2026] Cotizar hoy."
    },
    {
        "dev": "Gabi",
        "cliente": "Aeration",
        "titulo": "Entrega de folletos",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Aviso y entrega de folletos digitales en Drive.",
        "bitacora": "[06/11/2026] Avisar que ya están los folletos https://drive.google.com/open?id=1zJ7iPqWz8P7L-ciook-lneKfvvzd3u_3&usp=drive_fs"
    },
    {
        "dev": "Gabi",
        "cliente": "Puro Equilibrio",
        "titulo": "Configuración Cloudflare",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Ajuste de DNS con cuenta Cloudflare del cliente.",
        "bitacora": "[06/11/2026] Ver si sale con un cloudflare del cliente."
    },
    {
        "dev": "Gabi",
        "cliente": "Borson",
        "titulo": "Migración servidor y hosting ARD",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Migración a nuevo servidor y coordinación hosting.",
        "bitacora": "[06/11/2026] Migración nuevo server + Mesi ARD."
    },
    {
        "dev": "Gabi",
        "cliente": "Twist Online",
        "titulo": "Diseño nueva pieza",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Diseño de pieza gráfica.",
        "bitacora": "[06/11/2026] Pieza nueva."
    },
    {
        "dev": "Gabi",
        "cliente": "ATE Capital",
        "titulo": "Eliminación de módulo hoteles",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Retiro de sección y referencias a hoteles en plataforma.",
        "bitacora": "[06/11/2026] Eliminar hoteles."
    },
    {
        "dev": "Gabi",
        "cliente": "Easyliving",
        "titulo": "Mantenimiento web puntual",
        "estado": "Finalizado",
        "deadline": "",
        "descripcion": "Mantenimiento web aprobado por única vez.",
        "bitacora": "[06/11/2026] Aprobado mantenimiento web única vez."
    },

    # --- FEES MENSUALES (Mantenimientos) ---
    {
        "dev": "Maxi",
        "cliente": "Granotec",
        "titulo": "Mantenimiento Granotec regional",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual mantenimiento Granotec regional.",
        "bitacora": "[06/11/2026] Fee mensual activo."
    },
    {
        "dev": "Maxi",
        "cliente": "SummitAgro AR",
        "titulo": "Mantenimiento Summit AR ES",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual mantenimiento Summit Agro AR (Español).",
        "bitacora": "[06/11/2026] Fee mensual activo."
    },
    {
        "dev": "Maxi",
        "cliente": "SummitAgro AR",
        "titulo": "Mantenimiento Summit AR EN",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual mantenimiento Summit Agro AR (Inglés).",
        "bitacora": "[06/11/2026] Fee mensual activo."
    },
    {
        "dev": "Maxi",
        "cliente": "SummitAgro PY",
        "titulo": "Mantenimiento Summit PY",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual mantenimiento Summit Agro Paraguay.",
        "bitacora": "[06/11/2026] Fee mensual activo."
    },
    {
        "dev": "Maxi",
        "cliente": "ARD",
        "titulo": "Fee mensual Marketing ARD",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual servicios de Marketing ARD.",
        "bitacora": "[06/11/2026] Fee mensual activo."
    },
    {
        "dev": "Maxi",
        "cliente": "Buceo",
        "titulo": "Mantenimiento Buceo",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual mantenimiento web Buceo.",
        "bitacora": "[06/11/2026] Fee mensual activo."
    },
    {
        "dev": "Gabi",
        "cliente": "Pista karaoke",
        "titulo": "Mantenimiento Pistas Karaoke",
        "estado": "En curso",
        "deadline": "",
        "descripcion": "Fee mensual mantenimiento Pistas Karaoke.",
        "bitacora": "[06/11/2026] Fee mensual activo."
    }
]

