---
name: presupuestos
description: Procedimiento para crear presupuestos comerciales estandarizados con consulta de precios en tiempo real desde Google Sheets, nomenclatura normalizada y persistencia en Markdown dentro de Presupuestos/.
---

# Skill: Presupuestos (Propuestas Comerciales)

## Objetivo
Generar presupuestos comerciales profesionales, estandarizados y listos para enviar al cliente. **Queda estrictamente prohibido persistir valores de precios hardcodeados en esta skill; las tarifas deben ser consultadas en tiempo real desde la planilla oficial de Google Sheets** en cada ejecución.

---

## Fuente de Precios en Tiempo Real

- **URL de la Planilla:** `https://docs.google.com/spreadsheets/d/1mJhbFBTfvyLC5PAjvZxf8FR1m1Hj1PBxPOfVSQMlH8s/edit?gid=0#gid=0`
- **Pestaña oficial:** `Precios`
- **Endpoint de lectura directa (CSV):**
  ```python
  url = 'https://docs.google.com/spreadsheets/d/1mJhbFBTfvyLC5PAjvZxf8FR1m1Hj1PBxPOfVSQMlH8s/gviz/tq?tqx=out:csv&sheet=Precios'
  ```

### Estructura de la Hoja `Precios`
- **Columna B:** Concepto / Servicio / Entregable.
- **Columna C:** Alcance / Descripción técnica.
- **Columna D:** Cantidad de Horas estimadas.
- **Columna E:** Precio final calculado para el concepto.
- **Celda H2:** Valor Unidad base (ej: `$1.500.- ARS`).
- **Celda H4:** Multiplicador **Unidades por Hora (H4)** según perfil de cliente:
  - `9` $\rightarrow$ **Valor por defecto** (Proveedores / Trabajo continuo / Estándar general)
  - `10` $\rightarrow$ Clientes puntuales / Particulares
  - `11+` $\rightarrow$ Clientes corporativos / Internacionales
- **Celda H6:** Valor Hora calculado ($\text{Valor Unidad} \times \text{H4}$).

---

## Convenciones de Archivo

### Ubicación
Todos los presupuestos se almacenan en:
```
.output/Presupuestos/
```
> Si la carpeta no existe, crearla antes de guardar el archivo.

### Nomenclatura
```
{yyyy-mm-dd}_{Cliente}-{concepto_a_presupuestar}.md
```
- **Fecha:** Fecha de emisión del presupuesto en formato ISO (`yyyy-mm-dd`).
- **Cliente:** Nombre del cliente en PascalCase sin espacios (ej: `TiendaNube`, `MuniLaRioja`, `Etex`).
- **Concepto:** Breve descripción del objeto presupuestado en snake_case (ej: `rediseno_web`, `redes_sociales_4_6_8_contenidos`).

---

## Instrucciones de Procedimiento Paso a Paso

### Paso 1: Recopilar Requerimientos del Presupuesto
1. **Cliente:** Nombre comercial de la empresa.
2. **Tipo de Cliente / Multiplicador (H4):** Si no se especifica explícitamente en la consulta, **asumir siempre H4 = `9` por defecto**. (Usar `10` o `11+` solo si se solicita puntualmente).
3. **Tipo de Servicio:**
   - Desarrollo Web / Landing / Tienda / Elearning / Mantenimiento / Branding.
   - Community Manager / Redes Sociales.
4. **Tareas Estándar en Desarrollos Web y Actualizaciones:**
   - **Proyectos Nuevos ("Fin de Proyecto"):** Aplica cuando se desarrolla un sitio completo o plataforma de cero. Incluyen de manera estandarizada:
     - *SEO Básico:* Configuración de títulos, meta-descripciones, jerarquía H1-H3, sitemap.xml y robots.txt.
     - *Plugins de seguridad, operativos y performance:* (En WordPress) Firewalls/seguridad básica, compresión de caché, optimización de assets.
     - *Configuraciones básicas:* Backups automáticos, envío SMTP/correo transaccional, Google Tag Manager (GTM) para instrumentación y medición de eventos/acciones clave (conversiones, compras, clics en WhatsApp/contacto), Google Analytics 4, botón de WhatsApp flotante si aplica.
     - *Actualizaciones:* Motor CMS, plugins y temas actualizados a versiones estables.
   - **Páginas Nuevas en Sitios Existentes (WordPress u otro CMS):** Aplica cuando se incorpora una nueva página, landing interna o sección dentro de una web ya instalada y operativa:
     - **No aplica** setup inicial del CMS, instalación de entorno, configuración de servidor ni el paquete integral de "Fin de Proyecto" global (backups completos de servidor, SMTP general, seguridad global).
     - El alcance se focaliza estrictamente en la maquetación, desarrollo de los componentes/módulos específicos solicitados (sliders, carruseles, bloques de texto) y su correcta visualización responsive dentro del tema y estructura existente, ahorrando tiempos y costos de setup.
   - **Proyectos de Actualización / Optimización:** Se aplican tareas de mantenimiento y relevamiento:
     - Auditoría y puesta a punto de lo existente; si falta alguna configuración base esencial del "Fin de Proyecto" y aplica al caso, se releva y se subsana.
   - **Criterios según Plataforma Tecnológica:**
     - *WordPress / Custom:* Permite control total (plugins, SMTP, seguridad de servidor, performance profunda, backups).
     - *Tiendanube / Plataformas SaaS:* Se aplican únicamente las optimizaciones que la plataforma técnica permite (SEO on-page en campos nativos, integración de GTM / píxeles en panel o plantillas con eventos disponibles, ajustes HTML/CSS sobre plantillas, compresión previa de assets).
5. **Criterios por defecto para Redes Sociales:**
   - **Mix Variado:** Mayoría **Estáticas**, luego **Carruseles**, y menor medida **Videos/Reels**:
     - *4 contenidos/mes:* 2 Estáticas + 1 Carrusel + 1 Reel
     - *6 contenidos/mes:* 3 Estáticas + 2 Carruseles + 1 Reel
     - *8 contenidos/mes:* 4 Estáticas + 2 Carruseles + 2 Reels
     - *12 contenidos/mes:* 6 Estáticas + 4 Carruseles + 2 Reels
   - **Resolución estándar:** Publicaciones estáticas y carruseles en **1080x1350 px (4:5)**. Reels/Videos en **1080x1920 px (9:16)**.
   - **Plataformas base:** Instagram + Facebook (Meta Suite).
   - **Redes adicionales:** Si se solicita LinkedIn, TikTok, X, etc., agregar **0.25 hs** por pieza/red al área de CM.
6. **Forma de pago por defecto:** `50% adelanto y saldo contra producto entregado`.
7. **Packs de horas:** Todo presupuesto que incluya packs de horas debe agregar en la tabla de **Propuesta Comercial** una opción adicional llamada **`Horas por demanda`** cuyo valor se toma del concepto `Hora Extra` de la planilla `Precios`.

### Paso 2: Lectura en Tiempo Real de la Planilla
Ejecutar la lectura del CSV de la pestaña `Precios` para obtener el valor vigente de la unidad (H2), valor hora (H6) y los precios de la Columna E para los conceptos requeridos.

### Paso 3: Cálculo y Redondeo Comercial
1. Calcular el valor de cada ítem con el multiplicador H4 correspondiente.
2. Sumar subtotales de **Planificación/CM** y **Diseño/Video**.
3. **Redondear los importes unificados en decenas de miles de pesos** (ej: `$140.000.-`, `$210.000.-`, `$280.000.-`).
4. Sincronizar los valores y subtotales desglosados para que su suma sea matemáticamente idéntica al total.
5. Formatear en ARS con separador de miles con punto y `.-` al final.

### Paso 4: Persistencia en Markdown
Crear el archivo en `.output/Presupuestos/{yyyy-mm-dd}_{Cliente}_{concepto}.md` utilizando la plantilla correspondiente.

---

## Plantilla General

Para presupuestos de desarrollo web, apps, branding o proyectos por entregable.

```markdown
# Presupuesto — {NombreCliente} — {Concepto del Presupuesto}

{Descripción general del objeto del presupuesto. Explicar brevemente el alcance, contexto y objetivo del proyecto.}

---

## Propuesta Comercial

| Concepto | Total (ARS) |
| :--- | :---: |
| **{Nombre Servicio}** *(Tiempo estimado: {n} días hábiles)* | **${monto_formateado}.-** |

> *Nota: Especificar siempre el tiempo estimado de desarrollo para cada concepto en la tabla de Propuesta Comercial, calculando los días hábiles sobre una dedicación realista de ~1 a 1,5 hs diarias por proyecto (nunca 8 hs/día).*

---

## Alcance del Proyecto / Incluye

- {Concepto o módulo 1}
- {Concepto o módulo 2}
- {Concepto o módulo N}

---

## Estructura Contemplada

- {Sección / Pantalla / Módulo 1}
  - {Subsección o detalle}
- {Sección / Pantalla / Módulo 2}
  - {Subsección o detalle}
- {Sección / Pantalla / Módulo N}

---

## Condiciones Comerciales

> - **Moneda:** Pesos Argentinos (ARS).  
> - **Tiempo estimado de entrega:** {n} días hábiles.  
> - **Forma de pago:** 50% de anticipo al inicio y 50% contra entrega final y publicación.  
> - **Vigencia:** 15 días corridos desde la fecha de emisión ({yyyy-mm-dd}).

---

## 🔒 Uso Interno (Desglose de Horas y Costos de Producción)

> *Apartado confidencial para control interno y asignación por área/rol (Tarifa base: ${tarifa_hora}/hora).*

| Área / Tarea | Detalle de Tareas | Horas | Subtotal (ARS) |
|:---|:---|:---:|:---:|
| **1. {Área 1}** | {Detalle de tareas área 1} | {h1} hs | **${subtotal_1}.-** |
| **2. {Área 2}** | {Detalle de tareas área 2} | {h2} hs | **${subtotal_2}.-** |
| **Total General del Proyecto** | **{Nombre consolidado}** | **{h_totales} hs** | **${monto_total_formateado}.-** |
```

---

## Plantilla: Community Manager

Para presupuestos mensuales de gestión de redes sociales. Muestra la propuesta formal unificada al cliente y el desglose de uso interno al pie.

```markdown
# Presupuesto — {NombreCliente} — Community Manager

{Descripción general: alcance del servicio de gestión de redes sociales, plataformas contempladas y objetivo comunicacional.}

---

## Propuesta Comercial

| Plan / Frecuencia | Mix de Contenidos Mensual | Total Mensual (ARS) |
| :--- | :--- | :---: |
| **{Nombre del Plan}** | {x} Estáticas + {y} Carruseles + {z} Reels | **${total_unificado}.-** |

---

## Incluye

### A. Estrategia, Copywriting & Gestión (CM)
- Creación y estructuración del calendario editorial mensual con ideas de contenido y ejes temáticos.
- Redacción estratégica de textos: Hooks (ganchos de atención), Copys estructurados y CTAs (llamados a la acción).
- Programación y publicación directa en las plataformas oficiales acordadas (Instagram + Facebook).

### B. Producción & Diseño Visual (Diseño Gráfico y Edición)
- **Publicaciones estáticas:** Diseño gráfico en formato estándar vertical 1080x1350 px.
- **Publicaciones carrusel:** Diseño secuencial multislide de hasta 5 imágenes (1080x1350 px).
- **Videos / Reels:** Edición dinámica de hasta 15s (1080x1920 px) con placa inicial, títulos y música.
- Aplicación de manual de identidad y normas gráficas de {NombreCliente}.

---

## Condiciones Comerciales

> - **Moneda:** Pesos Argentinos (ARS).  
> - **Plataformas incluidas:** Publicación simultánea en Instagram y Facebook.  
> - **Forma de pago:** 50% de anticipo al inicio del ciclo y 50% restante contra entrega y cierre del cronograma mensual.  
> - **Vigencia:** 15 días corridos desde la fecha de emisión ({yyyy-mm-dd}).

---

## 🔒 Uso Interno (Desglose de Costos por Rol)

> *Este apartado es confidencial para control de equipo y asignación de presupuesto por rol.*

| Área / Responsable | Detalle de Tareas | Horas | Subtotal (ARS) |
| :--- | :--- | :---: | :---: |
| **1. Planificación, Copy & Publicación (CM)** | Calendarización: idea, copy, hook, CTA y publicación ({n} piezas) | {h_cm} hs | **${subtotal_cm}.-** |
| **2. Creación y Diseño de Piezas (Diseño/Video)** | Diseño de {x} estáticas + {y} carruseles + {z} reels | {h_diseno} hs | **${subtotal_diseno}.-** |
| **Total General del Servicio** | **{n} piezas integrales mensuales** | **{h_totales} hs** | **${monto_total_formateado}.-** |
```

---

## Reglas Adicionales

- **Prohibido el uso de íconos y emojis:** Los presupuestos deben mantener un estilo formal, sobrio y limpio. No utilizar emojis ni íconos decorativos en títulos, subtítulos, ítems ni tablas.
- **Cero persistencia de precios fijos en la skill:** Las tarifas y valores se consultan en tiempo real de la planilla de Google Sheets al presupuestar.
- **Unidades x hora por defecto (H4 = 9):** Salvo que se indique otro valor en la solicitud, siempre asumir 9 unidades por hora como multiplicador base.
- **Estructura limpia de Propuesta Comercial (solo Concepto y Total):** La tabla de propuesta comercial no debe incluir columna de detalle del servicio para evitar recargar visualmente la tabla o exigir demasiado espacio. Solo debe contener las columnas `Concepto` y `Total (ARS)`. Todo el detalle y la explicación exhaustiva de los conceptos se despliega estructuradamente en la sección siguiente de `Alcance del Proyecto / Incluye`, asegurando desplegar todos los conceptos cotizados.
- **Diferenciación estricta entre "Alcance del Proyecto" y "Estructura Contemplada":**
  - **Alcance del Proyecto / Incluye:** Debe abordar generalidades, cantidades totales de pantallas/módulos, componentes técnicos, funcionalidades, integraciones y especificaciones generales de tecnología. **No debe duplicar ni listar el nombre de cada página individual**.
  - **Estructura Contemplada:** Es la sección exclusiva donde se despliega de forma exhaustiva la arquitectura y árbol detallado de páginas del sitio (listado numerado o jerárquico de páginas principales, secundarias y módulos independientes).
- **Alcance Sintético y Directo:** Las descripciones del alcance deben ser concisas y directas. No sobreexplicar ni redactar párrafos extensos de justificación; limitarse al título y viñetas breves que enuncien objetivamente los módulos, componentes y funcionalidades incluidas.
- **Alcances basados en conceptos funcionales y técnicos (sin invenciones creativas ni copys tentativos):** Las descripciones del alcance deben regirse por especificaciones funcionales, técnicas, módulos y requerimientos estructurales objetivos (ej: "Módulo de introducción institucional", "Carrusel interactivo de proyectos", etc.). Se prohíbe incluir textos literales específicos, claims publicitarios o invenciones creativas no validadas.
- **Páginas Nuevas en Sitios Existentes (WordPress u otros CMS):** Si el proyecto consiste en crear una o más páginas dentro de un sitio web ya operativo, no cotizar setup de CMS, configuración de servidor ni el paquete integral de "Fin de Proyecto" global (backups completos, SMTP general, seguridad global). Se cotiza puntualmente la maquetación, integración de módulos y componentes requeridos en la página, ahorrando procesos y costos innecesarios.
- **Resolución estándar de piezas (CM):** 1080x1350 px (4:5) para estáticas y carruseles; 1080x1920 px (9:16) para reels e historias.
- **Redes base y adicionales:** Base Meta (Instagram + Facebook). Redes adicionales agregan 0.25 hs por pieza/red al área de CM.
- **Precio unificado al cliente:** La propuesta comercial muestra montos finales integrados.
- **Apartado Uso Interno obligatorio:** Refleja la división exacta de horas y costos de producción.
- **Redondeo en decenas de miles:** Importes comerciales y subtotales internos redondeados coherentemente a decenas de miles.
- **Moneda:** Siempre Pesos Argentinos (ARS) formateados con punto de miles y `.-`.
- **Vigencia:** 15 días corridos desde la emisión.
- **No sobrescribir:** Presupuestos anteriores se conservan como historial.
- **Tiempo estimado por importe informado:** Siempre que se informe el importe de una tarea o grupo de tareas, se debe aclarar el tiempo estimado que llevará realizarla.


