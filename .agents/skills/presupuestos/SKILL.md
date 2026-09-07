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
4. **Criterios por defecto para Redes Sociales:**
   - **Mix Variado:** Mayoría **Estáticas**, luego **Carruseles**, y menor medida **Videos/Reels**:
     - *4 contenidos/mes:* 2 Estáticas + 1 Carrusel + 1 Reel
     - *6 contenidos/mes:* 3 Estáticas + 2 Carruseles + 1 Reel
     - *8 contenidos/mes:* 4 Estáticas + 2 Carruseles + 2 Reels
     - *12 contenidos/mes:* 6 Estáticas + 4 Carruseles + 2 Reels
   - **Resolución estándar:** Publicaciones estáticas y carruseles en **1080x1350 px (4:5)**. Reels/Videos en **1080x1920 px (9:16)**.
   - **Plataformas base:** Instagram + Facebook (Meta Suite).
   - **Redes adicionales:** Si se solicita LinkedIn, TikTok, X, etc., agregar **0.25 hs** por pieza/red al área de CM.
5. **Forma de pago por defecto:** `50% adelanto y saldo contra producto entregado`.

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

| Concepto              | Detalle                                         | Total (ARS) |
|:----------------------|:------------------------------------------------|:-----------:|
| **{Nombre Servicio}** | {Detalle consolidado del servicio/entregable}   | **${monto_formateado}.-** |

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
- **Resolución estándar de piezas:** 1080x1350 px (4:5) para estáticas y carruseles; 1080x1920 px (9:16) para reels e historias.
- **Redes base y adicionales:** Base Meta (Instagram + Facebook). Redes adicionales agregan 0.25 hs por pieza/red al área de CM.
- **Precio unificado al cliente:** La propuesta comercial muestra montos finales integrados.
- **Apartado Uso Interno obligatorio en CM:** Refleja la división exacta entre el CM y el Diseñador/Editor.
- **Redondeo en decenas de miles:** Importes comerciales y subtotales internos redondeados coherentemente a decenas de miles.
- **Moneda:** Siempre Pesos Argentinos (ARS) formateados con punto de miles y `.-`.
- **Vigencia:** 15 días corridos desde la emisión.
- **No sobrescribir:** Presupuestos anteriores se conservan como historial.

