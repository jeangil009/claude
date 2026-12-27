import sys
from pathlib import Path

import ifcopenshell
import ifcopenshell.api as api
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture
def modelo(tmp_path):
    """Crea un IFC con cajas: (clase, nombre, (x, y, z), (dx, dy, dz)) en metros."""
    def crear(cajas, unidad="METERS", archivo="m.ifc"):
        f = ifcopenshell.file(schema="IFC4")
        proyecto = api.run("root.create_entity", f, ifc_class="IfcProject", name="P")
        longitud = {"is_metric": True, "raw": unidad}
        api.run("unit.assign_unit", f, length=longitud)
        ctx = api.run("context.add_context", f, context_type="Model")
        body = api.run("context.add_context", f, context_type="Model",
                       context_identifier="Body", target_view="MODEL_VIEW", parent=ctx)
        nivel = api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="N1")
        api.run("aggregate.assign_object", f, products=[nivel], relating_object=proyecto)
        for clase, nombre, origen, (dx, dy, dz) in cajas:
            e = api.run("root.create_entity", f, ifc_class=clase, name=nombre)
            rep = api.run("geometry.add_wall_representation", f, context=body,
                          length=dx, thickness=dy, height=dz)
            api.run("geometry.assign_representation", f, product=e, representation=rep)
            m = np.eye(4)
            m[:3, 3] = origen
            api.run("geometry.edit_object_placement", f, product=e, matrix=m, is_si=True)
            api.run("spatial.assign_container", f, products=[e], relating_structure=nivel)
        ruta = str(tmp_path / archivo)
        f.write(ruta)
        return ruta
    return crear
