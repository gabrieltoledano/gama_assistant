---
name: cliente-onboarding
description: Procedimiento para inicializar perfiles de clientes centralizados en .output/Clientes/[Cliente].md basándose en la plantilla limpia de pares clave-valor con asterisco (*) para campos obligatorios.
---

# Skill: Alta de Clientes (`cliente-onboarding`)

Este skill inicializa perfiles limpios y estandarizados en `.output/Clientes/[Cliente].md`.

## Estructura del Perfil

- **Formato:** Pares clave-valor (`Etiqueta: Valor`).
- **Campos obligatorios:** Marcados con `*` al inicio de la etiqueta.
- **Campos opcionales:** Sin asterisco. Si no aplican, se dejan vacíos.
- **Sin prosa introductoria:** Únicamente títulos de sección (`##`) y etiquetas limpias.

## Procedimiento de Alta

1. Al solicitar el alta de un cliente `[Cliente]`, clonar la plantilla `.output/Clientes/_TEMPLATE_profile.md` en `.output/Clientes/[Cliente].md`.
2. Presentar al usuario el archivo creado para que complete las etiquetas deseadas.
3. Si el cliente incluye Mantenimiento Web WordPress, inicializar su bitácora en `.output/Mantenimientos/[Cliente]_mantenimientos.md`.
