# Revisión BIM (piloto)

Detecta cruces de instalaciones (MEP) con estructura, muros y losas, y datos faltantes en modelos IFC.

```bash
pip install -r requirements.txt
python revisar.py estructura.ifc mep.ifc --requisitos requisitos_ejemplo.csv --salida reporte.xlsx
python -m pytest tests
```

Los modelos deben compartir coordenadas. `requisitos_ejemplo.csv` es solo un ejemplo: cada proyecto define el suyo según su pliego.

Límites: un paso de tubería previsto, pero sin vano modelado, aparece como colisión. Los muros divisorios cuentan junto con los estructurales. No mide holguras, solo intersecciones mayores que `--tolerancia` (0.01 m). La severidad es una propuesta.
