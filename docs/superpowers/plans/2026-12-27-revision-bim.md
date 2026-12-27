# Plan: piloto de revisión BIM

> Ejecución: superpowers:executing-plans, en esta sesión (sin subagentes).

**Objetivo:** de uno o más IFC y un CSV de requisitos, generar un Excel de colisiones y datos faltantes.
**Arquitectura:** `bim-check/revisar.py` (lectura, colisiones, requisitos, Excel, CLI) y `bim-check/tests/`.
**Stack:** Python 3.10+, ifcopenshell 0.9.0.post1, openpyxl. Los requisitos se leen de CSV; se descarta ifctester porque exige escribir IDS en XML, y el CSV se edita en Excel.
**Spec:** docs/superpowers/specs/2026-12-27-revision-bim-design.md

## Restricciones
Reporte en español, sin marca. Severidad propuesta, no dictamen. Visor 3D, hidráulica y energía fuera.

## Puntos de revisión
1. Archivo inexistente o que no es IFC: mensaje claro y código de salida 2.
2. Modelo sin estructura o sin MEP: aviso en Resumen, nunca "0 colisiones" como aprobado.
3. Modelo en milímetros: mismas distancias en metros.
4. Elementos que solo se tocan: no son colisión (tolerancia 0.01 m).
5. Clase del CSV sin elementos en el modelo: "no evaluado", no "cumple".

## Tareas
- [ ] 1. Colisiones. `colisiones(rutas: list[str], tolerancia: float = 0.01) -> tuple[list[dict], dict]`. Grupos: estructura (IfcBeam, IfcColumn, IfcSlab, IfcWall, IfcFooting) contra MEP (IfcDistributionElement). Severidad: Alta si cruza viga, columna o zapata; Media en otro caso. Pruebas: cruce detectado (distancia > 0), contacto ignorado, mm igual a m, grupo vacío reportado.
- [ ] 2. Requisitos. `requisitos(rutas, csv_path) -> tuple[list[dict], list[str]]`. CSV `clase,propiedad` con `Name` o `Pset.Propiedad`. Pruebas: faltante listado, presente no listado, clase ausente como no evaluada.
- [ ] 3. Excel y CLI. `python revisar.py MODELO... --requisitos R.csv --salida reporte.xlsx`; hojas Resumen, Colisiones, Datos faltantes. Pruebas: hojas y conteos, archivo inválido da salida 2.
- [ ] 4. Corrida con un IFC público de muestra y el modelo sintético; README de uso; push.
