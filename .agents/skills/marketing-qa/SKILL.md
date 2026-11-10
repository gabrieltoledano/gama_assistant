---
name: marketing-qa
description: Procedimiento de auditoría, control de calidad (QA) y validación de coherencia editorial para calendarios de contenidos de marketing y social media.
---

# Skill: Marketing QA (Auditoría & Control de Calidad de Calendarios)

## Objetivo
Auditar exhaustivamente los calendarios editoriales antes de su entrega o aprobación final, verificando consistencia de marcas, servicios reales, límites de placas, textos sintéticos en imágenes, canales de contacto y tono de voz, entregando el reporte de QA directamente por chat sin generar archivos innecesarios.

---

## 👑 Jerarquía Estricta de Prioridades (Orden de Prevalencia)

Al auditar o corregir cualquier pieza, aplicar siempre esta cadena de mando:

1. **Usuario / Director del Estudio (Máxima Prioridad):** Cualquier indicación, formato o estilo solicitado en el prompt prevalece sobre todo lo demás.
2. **Sugerencias / Pedidos Explícitos del Cliente:** Requerimientos puntuales enviados por el cliente para el período.
3. **Perfil del Cliente (`.output/Clientes/[Cliente].md`):** Reglas base de marca, marcas comercializadas, tono y formatos acordados (ubicado centralizadamente en `.output/Clientes/`).
4. **Criterio Profesional del Agente (Mínima Prioridad):** Buenas prácticas de social media y copywriting.

*(Ejemplo: Si `profile.md` estipula voseo argentino pero el Usuario o el Cliente piden redactar de "tú", se aplica obligatoriamente el pedido superior).*

---

## 🚦 Protocolo de Corrección vs. Advertencia (Reglas Operativas)

1. **Corrección Automática:** Aplicar solo si es un **error inequívoco y muy obvio** (ej: error tipográfico evidente, link roto, formato de fecha inválido, inclusión de link web no clickeable en copy de feed cuando la regla general es link en bio).
2. **Advertencia Preventiva:** Si existe **duda, ambigüedad o sospecha** (ej: una marca mencionada no figura en la web oficial pero podría ser una nueva línea del cliente, o un tono inusual), **NO asumir ni romper contenido: advertir al usuario por chat** para que tome la decisión.
3. **Regla Antidestrucción de Excedentes:** Si se detectan más publicaciones que la cuota pautada en `profile.md`, **NUNCA eliminar piezas automáticamente**. Advertir al usuario por chat indicando cuáles son las piezas excedentes para decidir si se aprueban como extra o se mueven a la pestaña `Backlog`.

---

## 📋 Checklist de Auditoría (12 Puntos de Control)

1. **Marcas Comercializadas:** Verificar que todas las marcas mencionadas pertenezcan al catálogo oficial del cliente (contrastando con `profile.md`, sitio web oficial y redes) salvo instrucción explícita de nivel superior.
2. **Espectro de Productos / Servicios Reales:** Validar que no se atribuyan características, tiempos de entrega, beneficios o compatibilidades inexistentes o no confirmadas.
3. **Extensión y Síntesis de Carruseles:** Verificar que los carruseles apliquen máxima síntesis (idealmente 3 a 4 slides), evitando estirar conceptos en 5 o más placas salvo estricta necesidad técnica o requerimiento puntual del cliente. Cada placa debe aportar información indispensable y concisa.
4. **Textos en Imagen & Copys con Bajadas de Línea Estructuradas:** Comprobar que las indicaciones visuales identifiquen explícitamente el producto/tema principal. Validar que todo texto largo (desglose de slides en carruseles y párrafos/viñetas de copys) **utilice saltos de línea claros (`\n`)** dentro de la celda para una óptima lectura visual, sin bloques compactos.
5. **Chequeo de Canales y CTAs:** Validar que los números de WhatsApp, direcciones físicas y derivaciones al "link en bio" coincidan con la información real oficial.
6. **La Verdad Exclusiva en Google Sheets:** Asegurar que las piezas se auditen directamente desde el Google Sheet (`Cal MM-YY`), validando que no se sobreescriban publicaciones ya realizadas o aprobadas, preservando links de Drive y estados existentes.
7. **Regla de Formato para Stories:** Comprobar que las piezas tipo `Story` tengan los campos `Gancho`, `Copy`, `CTA` y `Hashtags` completados con `-`, resolviendo toda la comunicación visualmente y con stickers/enlaces nativos.
8. **Simplificación Conceptual & Factibilidad de Material:** Verificar que no se hayan complejizado innecesariamente las ideas provistas por el cliente y que las instrucciones de arte sean directas, breves (sin guiones sobreexplicados ni exceso de slides) y sin requerir fotos técnicas inexistentes cuando el cliente no suministra material gráfico.
9. **Link en Botón de WhatsApp:** Verificar que toda indicación que sugiera botón/enlace de WhatsApp incluya el link directo clickeable.
10. **Cuota y Desglose Contractual:** Comparar la cantidad de piezas y mix de formatos contra `profile.md` (o la instrucción vigente del usuario/cliente).
11. **Tono de Voz y Tratamiento:** Verificar que el tono se ajuste a la jerarquía de prioridades (voseo vs tuteo, seriedad técnica vs tono distendido).
12. **Prevención de Enlaces Huérfanos:** Verificar que no haya URLs en copys de Instagram/Facebook que no sean clickeables.
13. **Rotación Temática:** Comprobar que no se dupliquen ganchos o temáticas idénticas respecto al mes anterior.
14. **Factibilidad Audiovisual:** Si hay piezas tipo Video Reel y no existe material filmado del cliente, asegurar que la indicación técnica esté orientada a generación con IA o animación gráfica para no trabar el diseño.

---

## 💬 Formato de Salida del Reporte (Exclusivo por Chat)

El resultado de la auditoría se entrega en el mensaje de respuesta estructurado en:

```markdown
### 🛡️ Reporte de Auditoría Marketing QA: [Cliente] - [Período]

- **Estado General:** ✅ Aprobado / ⚠️ Observaciones / ❌ Requiere Ajustes
- **Cuota Auditada:** X piezas encontradas (Cuota pautada: Y piezas).

#### 🔍 Hallazgos por Punto de Control:
1. **Marcas y Productos:** [OK / Advertencia / Corrección]
2. **Textos en Imagen & Carruseles:** [OK / Advertencia]
3. **CTAs y Canales de Contacto:** [OK / Advertencia]
4. **Formato de Stories & Copys:** [OK / Advertencia]
5. **Tono y Prevalencia de Instrucciones:** [OK / Advertencia]

#### ⚠️ Advertencias para Decisión del Usuario:
- (Si las hubiera, enumerar con claridad y contexto).

#### 🛠️ Correcciones Menores Aplicadas:
- (Si se aplicó alguna corrección obvia, listarla brevemente).
```
