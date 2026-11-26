---
name: cuenta-corriente
description: Procedimiento operativo para gestionar la cuenta corriente de clientes/agencias, cobranzas, saldos adeudados y pagos a tercerizados/staff en Google Sheets (hojas anuales como 2026).
---

# Skill: Cuenta Corriente y Cobranzas (Agente: comercial)

## Objetivo
Gestionar de forma precisa y quirúrgica los movimientos de cuenta corriente en pesos de **GamaDigital** (ex `GTStudio`), incluyendo trabajos presupuestados/aprobados, cobranzas de clientes/agencias y liquidación de pagos a integrantes del staff/tercerizados.

---

## Fuente Oficial (Google Sheets)
- **URL:** `https://docs.google.com/spreadsheets/d/152rKPxcXRo-Z1W1th6yMygnQ_OpQ_qJ_SC7ttlsDY7I/edit`
- **Spreadsheet ID:** `152rKPxcXRo-Z1W1th6yMygnQ_OpQ_qJ_SC7ttlsDY7I`
- **Pestaña activa del año en curso:** `2026` (esquema anual; las hojas históricas como `Cuenta Corriente Pesos` se conservan intactas).
- **Pestaña de Referencias:** `Referencias` (Columna A: `Agencias / Clientes`, Columna B: `Staff` — `Mauri`, `Guille`, `Maxi`, `Lea`, `Gil`, `Gabi`, `Vane`).

---

## Estructura de la Hoja Anual (`2026`)

| Columna | Campo | Regla / Fórmula |
| :--- | :--- | :--- |
| **A** | `Fecha` | Formato `DD/MM/AAAA`. |
| **B** | `Agencia` | Dueño del cliente. `GamaDigital` (ex `GTStudio`), `Roig Digital` (ex `Aristei Digital`), `Borson`, `Nubix`, `Twist Online`, etc. |
| **C** | `Cliente` | Nombre del cliente final (o `Transporte` en las líneas iniciales de saldo al `31/12/2025`). |
| **D** | `Concepto` | Descripción del trabajo o movimiento. |
| **E** | `Presupuesto` | Referencia o monto presupuestado. |
| **F** | `Importe` | Monto facturado / a cobrar al cliente. |
| **G** | `Abonado` | Monto cobrado al cliente. |
| **H** | `Pendiente` | Fórmula `=F{fila}-G{fila}`. |
| **J / N** | `Staff 1` / `Staff 2` | Selector (`Data Validation`) vinculado a `Referencias!B2:B`. |
| **K / O** | `Importe 1` / `Importe 2` | Monto total a pagar al integrante del staff. |
| **L / P** | `Pagado 1` / `Pagado 2` | Monto ya abonado al integrante del staff. |
| **M / Q** | `Saldo 1` / `Saldo 2` | Fórmula `=K{fila}-L{fila}` / `=O{fila}-P{fila}`. |

Al pie de la lista (luego de 2 filas vacías) se encuentran:
- **Resumen por Agencia** (`SUMIF` sobre `B:B` y `H:H`).
- **Resumen por Staff** (`SUMIF` sobre `J:J`/`M:M` + `N:N`/`Q:Q`).

---

## Reglas Operativas

1. **Modificaciones Quirúrgicas e Inserción de Filas:**
   - Usar `gsheets` CLI (`gsheets readonly read`, `gsheets mutate write`, `gsheets mutate insert-rows`, `gsheets mutate notes`).
   - **Nunca** sobrescribir la hoja completa ni borrar pestañas existentes.
   - **Sin renglones vacíos intermedios:** cuidar siempre que no queden filas vacías entre medio de filas con contenido; los únicos renglones de espacio permitidos son los que están antes de los resúmenes del pie.
   - Al agregar un nuevo trabajo o movimiento, **insertar la fila antes de los resúmenes del pie**, copiando formato y bordes de la fila anterior, manteniendo fórmulas (`Pendiente`, `Saldo 1`, `Saldo 2`), selectores (`Data Validation`), y verificando que las fórmulas `SUMIF` del resumen al pie sigan abarcando hasta la última fila de datos.
   - **Código de colores por operación:** todo lo que se agregue **nuevo** se pinta con fondo suave **amarillo** (`#fff2cc`), y todo lo que se **modifique** se pinta con fondo suave **celeste** (`#cfe2f3`).

2. **Clientes Propios:**
   - Si el cliente es propio de GamaDigital, en la columna `B` (`Agencia`) va **`GamaDigital`**.

3. **Modelo de Cobranzas y Bitácora en Notas (`Abonado`):**
   - **Todas las agencias/clientes (excepto `Roig Digital`):** el cobro se registra **en la misma línea del trabajo** acumulando el total pagado en la columna `G` (`Abonado`).
   - **Bitácora cronológica en Nota de celda (`G`):** cuando haya pagos parciales, cuotas o detalles relevantes del cobro, registrar cada evento en la **nota** de la celda `Abonado` con el formato:
     `DD/MM/AAAA - Evento sucedido (ej: Pago de $XXXX - detalle adicional relevante)`
   - **`Roig Digital` (ex `Aristei Digital`):** funciona como **cuenta corriente pura**. Los cobros que no corresponden a un trabajo puntual se registran como **líneas nuevas** con `Importe = 0` y el monto cobrado en `Abonado` (`G`), descontando así la deuda global.

3. **Pagos a Tercerizados / Staff:**
   - Cada trabajo admite hasta **2 integrantes** (`Staff 1` en `J:M` y `Staff 2` en `N:Q`).
   - Si no se aclara `Staff 1` ni `Staff 2`, no se carga nada en esas columnas (`0`).
   - Registrar el monto acordado en `Importe 1/2` y los pagos parciales o totales en `Pagado 1/2`.

4. **Consultas de Saldos:**
   - Para informar cuánto debe una Agencia/Cliente o cuánto se le debe a un integrante del Staff, leer directamente las tablas de resumen al pie de la hoja del año vigente (o filtrar las filas con `Pendiente != 0` / `Saldo != 0`).

6. **Sincronización Bilateral con `Roig Digital`:**
   - **Planilla externa de Roig Digital:** `https://docs.google.com/spreadsheets/d/1_4KcdlOuEmuim81xuDCU2lgCv1UerbdV/edit` (ID: `1_4KcdlOuEmuim81xuDCU2lgCv1UerbdV`). *(Nota: si está en formato `.xlsx` en Drive, requiere convertirse a Google Sheet nativo para edición vía API).*
   - **Restricción estricta:** está **prohibido modificar** filas o datos ya cargados por el equipo de Roig Digital.
   - **Trabajos nuestros faltantes:** agregar en la hoja del año en curso de la planilla de Roig Digital los trabajos de GamaDigital que no estén registrados allí, y **pintar con fondo amarillo** todo lo nuevo agregado por nosotros.
   - **Pagos de Roig Digital:** revisar si el equipo administrativo de Roig Digital cargó pagos que aún no figuren en nuestra planilla, e incorporarlos en nuestra hoja del año en curso como líneas nuevas de cobro (`Importe = 0`, `Abonado = monto`).
   - **Conciliación de saldos:** verificar que el saldo total coincida entre ambas planillas. Si no coincide, intentar empatarlo respetando estrictamente las limitaciones anteriores; si no es posible, informar el análisis de diferencias y la causa probable para su corrección manual.

7. **Integración con `Trabajos` (`pm`):**
   - Mantener sincronizadas las listas de `Referencias` (Agencias/Clientes) y `Staff` entre esta planilla y la de `Trabajos` (`1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58`).
   - Cuando se apruebe un trabajo principal, crear su registro en `Trabajos` y en `2026` de Cuenta Corriente, tomando el monto presupuestado si está disponible o pidiendo los datos faltantes. **Excepción:** no es obligatorio registrar en CC un trabajo agregado en `Trabajos` si es un sub-trabajo o etapa separada (ej. `Migración de sitio` asignada a otra persona) que forma parte de un presupuesto ya registrado en CC.

8. **Abonos Fijos Mensuales:**
   - **Fuente de conocimiento:** pestaña `Abonos vigentes` de la planilla de Cuenta Corriente.
   - **Disparador:** cuando el usuario solicite *"Registra los abonos del mes"* (o similar) a principio de mes, generar todos los registros listados en `Abonos vigentes` con fecha `01/MM/AAAA` dentro de la hoja del año en curso (insertando las filas antes del resumen al pie y conservando formato y bordes).
   - **Cálculo en USD:** para los abonos expresados en dólares (`Columna D` de `Abonos vigentes`), calcular el importe en ARS multiplicando por el **valor promedio del dólar blue Argentina del mes anterior** (consultar `https://dolarhoy.com/historico-dolar-blue` o fuente equivalente), y actualizar ese valor promedio en `Abonos vigentes!K1`.
   - **Cálculo en ARS:** para los abonos fijos en pesos, tomar directamente el importe de `Columna E` de `Abonos vigentes`.
