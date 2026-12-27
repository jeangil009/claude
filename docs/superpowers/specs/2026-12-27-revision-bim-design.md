# Piloto: revisión de modelos IFC (colisiones y datos faltantes)

## Intención
Revisar el diseño antes o durante la obra y detectar interferencias y datos faltantes, con un reporte que ahorre trabajo de revisión.

## Objetivo
Entrada: uno o más archivos IFC y una lista de datos exigidos por tipo de elemento.
Salida: un Excel con resumen, colisiones (elementos, nivel, ubicación, severidad propuesta) e incumplimientos de datos.

## Fuera de alcance
Visor 3D, cálculo hidráulico, simulación energética. La severidad es una propuesta para aprobación del especialista, no un dictamen.

## Restricciones
Aún no hay modelo de un proyecto real: se prueba con IFC público de muestra y con un modelo sintético con colisiones conocidas. Sin marca de empresa. Reporte en español.

## Enfoques
1. Script de línea de comandos con IfcOpenShell (ifcclash + ifctester) que genera Excel. Simple, repetible. **Elegido** (aprobado el 2026-12-27).
2. Aplicación web con visor That Open. Más vistosa, mucho más trabajo antes de saber si el reporte sirve.
3. Revisión en software comercial (p. ej. Navisworks). Requiere licencia y no se automatiza desde aquí.

## Decisiones del constructor
Estructura del código, formato del archivo de requisitos, tolerancias (configurables) y regla de severidad (documentada en el reporte).
