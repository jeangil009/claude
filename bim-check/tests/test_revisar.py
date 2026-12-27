import openpyxl
import pytest

import revisar

VIGA = ("IfcBeam", "V1", (0, 0, 0), (4, .3, .5))
CRUZA = ("IfcPipeSegment", "T1", (1, -1, .2), (.1, 2, .1))
TOCA = ("IfcPipeSegment", "T2", (2, 0, .5), (.1, .3, .1))


@pytest.mark.parametrize("unidad", ["METERS", "MILLIMETERS"])
def test_cruce_detectado_y_contacto_ignorado(modelo, unidad):
    filas, info = revisar.colisiones([modelo([VIGA, CRUZA, TOCA], unidad)])
    assert [f["mep"] for f in filas] == ["T1"]
    assert filas[0]["severidad"] == "Alta"
    assert filas[0]["nivel"] == "N1"
    assert filas[0]["penetracion_m"] == pytest.approx(0.1, abs=0.21)
    assert filas[0]["penetracion_m"] > 0
    assert info == {"estructura": 1, "mep": 2}


def test_grupo_vacio_se_reporta(modelo):
    filas, info = revisar.colisiones([modelo([VIGA])])
    assert filas == [] and info["mep"] == 0


def test_modelos_por_especialidad(modelo):
    a = modelo([VIGA], archivo="est.ifc")
    b = modelo([CRUZA], archivo="mep.ifc")
    filas, _ = revisar.colisiones([a, b])
    assert len(filas) == 1


def test_requisitos(modelo, tmp_path):
    csv = tmp_path / "r.csv"
    csv.write_text("clase,propiedad\nIfcBeam,Name\nIfcBeam,Pset_BeamCommon.FireRating\nIfcDoor,Name\n")
    faltas, no_evaluadas = revisar.requisitos([modelo([VIGA])], str(csv))
    assert [(f["elemento"], f["propiedad"]) for f in faltas] == [("V1", "Pset_BeamCommon.FireRating")]
    assert no_evaluadas == ["IfcDoor"]


def test_excel(modelo, tmp_path):
    salida = tmp_path / "r.xlsx"
    assert revisar.main([modelo([VIGA, CRUZA]), "--salida", str(salida)]) == 0
    libro = openpyxl.load_workbook(salida)
    assert libro.sheetnames == ["Resumen", "Colisiones", "Datos faltantes"]
    assert libro["Colisiones"].max_row == 2


def test_aviso_sin_mep(modelo, tmp_path):
    salida = tmp_path / "r.xlsx"
    revisar.main([modelo([VIGA]), "--salida", str(salida)])
    texto = " ".join(str(c.value) for fila in openpyxl.load_workbook(salida)["Resumen"] for c in fila)
    assert "NO EVALUADO" in texto


def test_archivo_invalido(tmp_path, capsys):
    malo = tmp_path / "x.ifc"
    malo.write_text("no soy un ifc")
    assert revisar.main([str(malo), "--salida", str(tmp_path / "r.xlsx")]) == 2
    assert "No se pudo leer" in capsys.readouterr().err
