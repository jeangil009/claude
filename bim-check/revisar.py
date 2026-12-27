"""Revisión de modelos IFC: colisiones estructura vs. MEP y datos faltantes."""
import argparse
import csv
import sys

import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ESTRUCTURA = ("IfcBeam", "IfcColumn", "IfcSlab", "IfcWall", "IfcFooting")
MEP = ("IfcDistributionElement",)
CRITICOS = ("IfcBeam", "IfcColumn", "IfcFooting")


def abrir(ruta):
    try:
        modelo = ifcopenshell.open(ruta)
        if not modelo.by_type("IfcProject"):
            raise ValueError("sin IfcProject")
        return modelo
    except Exception as error:
        raise ValueError(f"No se pudo leer el IFC '{ruta}': {error}") from error


def _nivel(elemento):
    padre = elemento
    while padre is not None:
        if padre.is_a("IfcBuildingStorey"):
            return padre.Name or "(sin nombre)"
        padre = (ifcopenshell.util.element.get_container(padre)
                 or ifcopenshell.util.element.get_aggregate(padre))
    return "(sin nivel)"


def _cargar(arbol, modelo, clases):
    """Agrega al árbol los elementos con geometría y devuelve {GlobalId: elemento}."""
    elementos = [e for clase in clases for e in modelo.by_type(clase)]
    cargados = {}
    if not elementos:
        return cargados
    iterador = ifcopenshell.geom.iterator(ifcopenshell.geom.settings(), modelo, 1, include=elementos)
    if iterador.initialize():
        while True:
            forma = iterador.get()
            arbol.add_element(forma)
            cargados[forma.guid] = modelo.by_guid(forma.guid)
            if not iterador.next():
                break
    return cargados


def colisiones(rutas, tolerancia=0.01):
    """Intersecciones estructura vs. MEP con penetración mayor que `tolerancia` (m)."""
    arbol = ifcopenshell.geom.tree(backend="opencascade.trianglebvh")
    estructura, mep = {}, {}
    modelos = [abrir(r) for r in rutas]  # deben seguir vivos mientras se usa el árbol
    for modelo in modelos:
        estructura.update(_cargar(arbol, modelo, ESTRUCTURA))
        mep.update(_cargar(arbol, modelo, MEP))
    info = {"estructura": len(estructura), "mep": len(mep)}
    if not estructura or not mep:
        return [], info

    def instancias(grupo):
        return list(grupo.values())

    resultados = arbol.clash_intersection_many(
        instancias(estructura), instancias(mep), tolerance=tolerancia, check_all=True)
    filas = []
    for r in resultados:
        ids = (r.a.get_argument(0), r.b.get_argument(0))
        id_est, id_mep = ids if ids[0] in estructura else ids[::-1]
        e, m = estructura[id_est], mep[id_mep]
        punto = [(a + b) / 2 for a, b in zip(r.p1, r.p2)]
        filas.append({
            "severidad": "Alta" if any(e.is_a(c) for c in CRITICOS) else "Media",
            "nivel": _nivel(e),
            "clase_estructura": e.is_a(), "estructura": e.Name or "(sin nombre)", "id_estructura": id_est,
            "clase_mep": m.is_a(), "mep": m.Name or "(sin nombre)", "id_mep": id_mep,
            "penetracion_m": round(r.distance, 3),
            "x": round(punto[0], 2), "y": round(punto[1], 2), "z": round(punto[2], 2),
        })
    filas.sort(key=lambda f: (f["severidad"] != "Alta", f["nivel"], -f["penetracion_m"]))
    return filas, info


def _valor(elemento, propiedad):
    if "." not in propiedad:
        return getattr(elemento, propiedad, None)
    conjunto, nombre = propiedad.split(".", 1)
    return ifcopenshell.util.element.get_pset(elemento, conjunto, nombre)


def requisitos(rutas, csv_path):
    """Devuelve (datos faltantes, clases del CSV sin elementos en ningún modelo)."""
    with open(csv_path, newline="", encoding="utf-8-sig") as archivo:
        muestra = archivo.read()
    separador = ";" if ";" in muestra.partition("\n")[0] else ","
    lector = csv.DictReader(muestra.splitlines(), delimiter=separador)
    if not {"clase", "propiedad"} <= set(lector.fieldnames or []):
        raise ValueError(f"'{csv_path}' debe tener las columnas clase y propiedad")
    reglas = [(f["clase"].strip(), f["propiedad"].strip()) for f in lector if f["clase"]]
    modelos = [abrir(r) for r in rutas]
    faltas, encontradas = [], set()
    for clase, propiedad in reglas:
        for modelo in modelos:
            try:
                elementos = modelo.by_type(clase)
            except RuntimeError:  # clase inexistente en este esquema
                continue
            for e in elementos:
                encontradas.add(clase)
                if _valor(e, propiedad) in (None, ""):
                    faltas.append({"nivel": _nivel(e), "clase": e.is_a(),
                                   "elemento": e.Name or "(sin nombre)",
                                   "id": e.GlobalId, "propiedad": propiedad})
    no_evaluadas = sorted({c for c, _ in reglas} - encontradas)
    return faltas, no_evaluadas


def _hoja(libro, titulo, encabezados, filas):
    hoja = libro.create_sheet(titulo)
    for fila in [encabezados, *filas]:
        hoja.append(fila)
    for celdas in hoja.iter_rows():
        for celda in celdas:
            if isinstance(celda.value, str):
                celda.data_type = "s"  # un nombre del modelo nunca se evalúa como fórmula
            celda.alignment = Alignment(vertical="top", wrap_text=True)
    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="1F3864")
    for columna in hoja.columns:
        ancho = max(len(str(c.value or "")) for c in columna)
        hoja.column_dimensions[columna[0].column_letter].width = min(max(ancho + 2, 10), 70)
    hoja.freeze_panes = "A2"


def escribir(salida, rutas, filas, info, faltas, no_evaluadas, con_requisitos, tolerancia):
    libro = openpyxl.Workbook()
    libro.remove(libro.active)
    evaluado = info["estructura"] and info["mep"]
    resumen = [
        ["Modelos", ", ".join(rutas)],
        ["Elementos estructurales con geometría", info["estructura"]],
        ["Elementos MEP con geometría", info["mep"]],
        ["Tolerancia de penetración (m)", tolerancia],
        ["Colisiones", len(filas) if evaluado else "NO EVALUADO: falta estructura o MEP en los modelos"],
        ["Severidad Alta", sum(f["severidad"] == "Alta" for f in filas) if evaluado else "NO EVALUADO"],
        ["Datos faltantes", len(faltas) if con_requisitos else "NO EVALUADO: sin archivo de requisitos"],
        ["Clases sin elementos", ", ".join(no_evaluadas) or "-"],
        ["Criterio de severidad", "Propuesta: Alta si el MEP cruza viga, columna o zapata; Media en otro caso. "
                                  "Requiere aprobación del especialista."],
    ]
    _hoja(libro, "Resumen", ["Concepto", "Valor"], resumen)
    columnas = ["severidad", "nivel", "clase_estructura", "estructura", "id_estructura",
                "clase_mep", "mep", "id_mep", "penetracion_m", "x", "y", "z"]
    _hoja(libro, "Colisiones", columnas, [[f[c] for c in columnas] for f in filas])
    columnas = ["nivel", "clase", "elemento", "id", "propiedad"]
    _hoja(libro, "Datos faltantes", columnas, [[f[c] for c in columnas] for f in faltas])
    libro.save(salida)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modelos", nargs="+", help="uno o más archivos IFC (mismas coordenadas)")
    p.add_argument("--requisitos", help="CSV con columnas clase,propiedad")
    p.add_argument("--salida", default="reporte.xlsx")
    p.add_argument("--tolerancia", type=float, default=0.01, help="metros")
    a = p.parse_args(argv)
    try:
        filas, info = colisiones(a.modelos, a.tolerancia)
        faltas, no_evaluadas = requisitos(a.modelos, a.requisitos) if a.requisitos else ([], [])
        escribir(a.salida, a.modelos, filas, info, faltas, no_evaluadas,
                 bool(a.requisitos), a.tolerancia)
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 2
    print(f"{a.salida}: {len(filas)} colisiones, {len(faltas)} datos faltantes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
