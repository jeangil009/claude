# Estudio de arquitectura con IA en tu PC: guía de instalación

Alcance: las 7 herramientas de la lista que necesitan un programa de escritorio abierto en tu computadora (Blender, SketchUp, AutoCAD, FreeCAD, Revit). Las 10 restantes corren sin programa de escritorio y se tratan aparte.

Fuente: los pasos salen de los README de cada repo, leídos el 2026-12-03. No he ejecutado nada de esto. Si un comando falla, manda la salida del error y se corrige. Donde el README remite a otro documento que no leí, lo indico en lugar de inventar el comando.

## Orden recomendado

1. uv (prerrequisito de casi todos)
2. FreeCAD MCP (gratis y open source, buen primer test)
3. Blender MCP, Blender Skills y BlenderGIS
4. SketchUp MCP
5. AutoCAD MCP (modo headless primero, luego AutoCAD en vivo)
6. BIMwright / Revit (solo Windows; en modo solo lectura primero)

Cierra y vuelve a abrir Claude Desktop o Claude Code después de cada cambio de configuración.

## 0. Prerrequisito: uv

Instalador oficial, no `pip install uv`:

- Windows: `winget install --id=astral-sh.uv -e`
- macOS: `brew install uv`
- Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`

Abre una terminal nueva y comprueba con `uv --version`.

## 1. FreeCAD MCP (neka-nat/freecad-mcp)

Dos piezas: un addon dentro de FreeCAD y el servidor MCP que lanza el cliente.

1. `git clone https://github.com/neka-nat/freecad-mcp.git`
2. Copia la carpeta `addon/FreeCADMCP` al directorio de addons de FreeCAD. La ruta por sistema operativo está en `docs/installation.md#addon-directory` del repo.
3. Reinicia FreeCAD, elige el workbench **MCP Addon** y pulsa **Start RPC Server**.
4. Servidor MCP en Claude Code: `claude mcp add freecad uvx freecad-mcp`

Mantén FreeCAD abierto con el servidor RPC activo. El repo documenta un "restricted mode" (`docs/restricted-mode.md`) que desactiva las herramientas de Python libre; vale la pena activarlo si no necesitas ejecutar scripts.

## 2. Blender MCP (ahujasid/mcp-for-blender)

El paquete de PyPI se llama ahora `mcp-for-blender` (antes `blender-mcp`).

Vía automática, que configura tus clientes y el addon:

- `uvx mcp-for-blender setup` (si ya tienes uv)

El README también ofrece `curl ... | sh` y `irm ... | iex`. Prefiero la vía `uvx`, porque no ejecuta un script descargado a ciegas. Crea un `.bak` de cada archivo de configuración que modifica.

Vía manual para Claude Code: `claude mcp add blender uvx mcp-for-blender`, más instalar el addon en Blender (Edit > Preferences > Add-ons). Después abre Blender; el addon levanta su servidor al abrirse.

Aviso: el servidor deja que la IA escriba y ejecute Python dentro de Blender. Trabaja sobre copias de tus archivos `.blend`.

## 3. Blender Skills (arjun988/blender-skills)

No es un MCP: son 94 skills (instrucciones) que usan el Blender MCP del punto 2, así que instálalo antes.

```bash
git clone https://github.com/arjun988/blender-skills.git
cp -r blender-skills/.claude/skills /ruta/a/tu/proyecto/.claude/skills/
```

En Windows usa `Copy-Item -Recurse -Force "blender-skills\.claude\skills\*" ".claude\skills\"`. El skill director (`blender-director`) enruta las peticiones al resto. Incluye un skill `archviz`, el más relevante para arquitectura. La mayoría del pack apunta a videojuegos y arte, así que puedes copiar solo los skills que uses.

## 4. BlenderGIS (domlysz/BlenderGIS)

Es un addon de Blender, sin servidor MCP. Requiere Blender 2.83 o superior. Para el terreno usa el mapa web, los datos de elevación SRTM (NASA) y OpenStreetMap. Para descargar elevación necesitas una API key gratuita de opentopography.org.

Instalación y primeros pasos: wiki del repo (https://github.com/domlysz/BlenderGIS/wiki/Quick-start). El último commit es de diciembre de 2025, así que comprueba que funcione con tu versión de Blender.

Uso con IA: con el Blender MCP activo, puedes pedirle a Claude que ejecute los operadores de BlenderGIS (importar OSM, DEM, crear malla de terreno).

## 5. SketchUp MCP (mhyrr/sketchup-mcp)

1. Descarga o compila el `.rbz` de la extensión (el README no da enlace directo; mira la sección Releases del repo).
2. SketchUp > Window > Extension Manager > Install Extension > elige el `.rbz` > reinicia SketchUp.
3. En SketchUp: Extensions > SketchupMCP > Start Server (puerto 9876).
4. `claude mcp add sketchup uvx sketchup-mcp`

Aviso: expone `eval_ruby`, que ejecuta Ruby arbitrario en SketchUp. El último push es de abril de 2026.

## 6. AutoCAD MCP (U-C4N/Autocad-MCP)

Tiene dos motores, y conviene empezar por el que no toca AutoCAD:

- Headless (cualquier sistema, sin AutoCAD): `AUTOCAD_MCP_BACKEND=ezdxf`. Trabaja con archivos DXF. Para ver imágenes añade el extra `[pdf]`.
- En vivo (solo Windows, con AutoCAD abierto): `AUTOCAD_MCP_BACKEND=com`, con el extra `[com]` (pywin32).

Instalación como plugin de Claude Code (incluye el skill de flujo de trabajo):

```bash
claude plugin marketplace add U-C4N/Autocad-MCP
claude plugin install autocad-mcp-pro@autocad-mcp
```

O como servidor suelto, con el bloque de `mcp.arquitectura.example.json`. Elige una de las dos formas, no las dos a la vez, o tendrás el servidor duplicado.

En `ALLOWED_PATHS` pon solo la carpeta donde guardas planos de prueba, no todo tu disco. Trabaja siempre con copias de los DWG.

## 7. BIMwright para Revit (bimwright/rvt-mcp)

Requisitos: Windows y Revit 2022 a 2027 completo (el Revit Viewer no vale). Es un servidor .NET con un add-in dentro de Revit.

Opción manual, la que recomiendo:

1. Descarga `RvtMcp.Setup-<versión>-win-x64.zip` desde la página de Releases del repo y descomprímelo.
2. Cierra Revit, abre PowerShell en esa carpeta y haz primero una simulación: `powershell -ExecutionPolicy Bypass -File .\install.ps1 -WhatIf`
3. Si el resultado te convence: `powershell -ExecutionPolicy Bypass -File .\install.ps1`
4. Reinicia el cliente, abre un modelo en Revit y confirma que Add-Ins > RvtMcp está activo. Prueba pidiendo `revit_get_current_view_info`.

El README también ofrece instalación asistida por agente, pero prefiero que tú revises `install.ps1` antes de ejecutarlo.

Seguridad (del propio README):

- Empieza con `--read-only`: deja 105 herramientas de consulta y quita las de escritura, exportación y ejecución de código.
- `revit_send_code_to_revit` ejecuta C# con plena confianza dentro de Revit. Desactívalo con `--disable-send-code` si no lo necesitas.
- No aprobes comodines como `mcp__rvt-mcp__*` en los permisos de Claude Code.
- Antes de cualquier escritura pide la confirmación de documento activo (`revit_switch_target`) y trabaja sobre una copia local del modelo, no sobre el modelo central.

El cableado exacto del cliente (flags, rutas) está en `docs/mcp-client-wiring.md` del repo; el instalador lo prepara y no lo he reproducido aquí.

## Notas de seguridad generales

- Un servidor MCP corre con tus permisos y puede ejecutar código en tus programas. Instala solo lo que vayas a usar.
- Fíjate en las versiones cuando puedas (`==1.8.0` en el ejemplo de AutoCAD) para que una actualización inesperada no cambie lo que ejecutas.
- Ninguna salida de estas herramientas sustituye la revisión de un profesional con licencia. Para cantidades y presupuestos, cruza siempre contra la documentación oficial del proyecto y la base de costos que corresponda.

---

# Parte 2: los 10 repos que no necesitan programa de escritorio

Estos 10 se clonaron y revisaron en el contenedor el 2026-12-03. Tres de ellos se probaron además con una ejecución real:

| Repo | Prueba realizada | Resultado |
|---|---|---|
| mesh2cad | `pip install mesh2cad` y `mesh2cad --help` | Instala y funciona (v0.35.0) |
| Ladybug | `pip install ladybug-core` y cálculo de posición solar para Panamá (21-jun, 12:00) | Funciona (altitud 74,8°, azimut 17,7°) |
| ArchLang | `npx -y @chanmeng666/archlang --help` | Funciona (v1.70.0) |
| Roomsmith | `python bin/design --help` | El CLI arranca, sin dependencias de terceros. No probé el flujo completo con fotos |

El resto está leído pero no ejecutado.

## Licencias: leer antes de usar en trabajo de consultoría

- **SpatialLM:** el código es Apache 2.0, pero los pesos del modelo son CC-BY-NC-4.0 (uso no comercial). Para trabajo pagado de cliente no puedes usarlo sin permiso de los autores.
- **OpenConstructionDesign:** AGPL-3.0, con un archivo `COMMERCIAL.md` que indica licencia comercial aparte. Revísalo antes de integrarlo en un servicio para clientes.
- **IFC-Lite:** MPL-2.0. **Ladybug:** AGPL-3.0 según el README del repo ladybug-tools; confirma en su `LICENSE`.
- **3D New Era AI:** MIT o Apache-2.0. **Pascal Editor, mesh2cad, ArchLang, OpenHouse 3D, Roomsmith:** MIT.

## Instalación en la laptop

### ArchLang (planos con cotas desde código)
Sin instalar nada para probar: playground en https://playground.archlang.uk
CLI: `npx -y @chanmeng666/archlang <comando>` (exporta SVG, PNG, PDF y DXF).
MCP local para Claude Code: `claude mcp add archlang -- npx -y @chanmeng666/archlang-mcp`
Requiere Node.js 22.

### Ladybug (clima y análisis ambiental)
`pip install ladybug-core`
Para Panamá, descarga el archivo `.epw` de la estación más cercana desde https://www.ladybug.tools/epwmap/

### mesh2cad (malla STL/OBJ/PLY a STEP editable)
`pip install "mesh2cad[mcp]"`
Añade `[cadquery]` si quieres que ejecute y verifique los scripts generados. Servidor MCP: `mesh2cad mcp`. Está pensado para piezas mecánicas simples, no para edificios completos.

### IFC-Lite (abrir, consultar y validar IFC)
`npm install -g @ifc-lite/cli`
Servidor MCP: `ifc-lite mcp modelo.ifc`. También consulta en lenguaje natural: `ifc-lite ask modelo.ifc "cuántos muros hay"`.
Hay validación IDS y rueda Python: `pip install ifclite-geom`.

### Pascal Editor (edificios en 3D con agente de IA)
`npm install --global @pascal-app/cli` (Node 22.23.4 o superior en la rama 22.x)
Registro en Claude Code: `pascal mcp setup claude`. Los proyectos quedan en local (`~/.pascal/data/pascal.db`).

### 3D New Era AI (diseña y amuebla habitaciones)
Windows: `irm https://raw.githubusercontent.com/leandrodaf/3d-new-era-ai/main/scripts/install-windows.ps1 | iex`
Antes de ejecutarlo, descarga el script y léelo. Registra el MCP en Claude Code y Codex por ti. También hay editor web en https://3dneweraai.com/app/ sin instalar.

### OpenConstructionDesign (editor CAD/BIM con IA)
Descarga el ZIP desde la sección "Install in 60 seconds" del README, descomprímelo y ejecuta `ddc-app.exe`. No instala nada en el sistema. El servidor MCP se activa dentro del editor y escucha solo en `127.0.0.1:47621`. Para el chat integrado usas tu propia clave de proveedor de IA.

### Roomsmith (fotos de habitación a planos a escala)
Requiere Python 3.9+, Chrome o Chromium y un backend de render; el README pide elegir uno (mira `docs/SETUP.md`).
`git clone https://github.com/Rumeasiyan/roomsmith.git`, luego `python bin/design init mi-proyecto` desde Claude Code.

### OpenHouse 3D (fotos de inmueble a recorrido 3D)
Requiere Blender 5.2.x, Python 3.9+ y Git. No necesita clave de API.
```
git clone https://github.com/yunfanye/openhouse-3d.git
cd openhouse-3d
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -e '.[dev]'
```
Para Windows y selección de GPU: `docs/setup.md` del repo.

### SpatialLM (escaneo 3D a muros, puertas, ventanas)
Requiere GPU NVIDIA con CUDA 12.4, Python 3.11 y compilar `torchsparse` y `flash-attn`, que tarda. Si tu laptop no tiene GPU NVIDIA, sáltalo. Ver el aviso de licencia arriba.

## Cómo hacerlo en la laptop con Claude Code

1. En la laptop, clona el repo: `git clone https://github.com/jeangil009/claude.git` y cambia a la rama `claude/charming-rubin-s0klfq`.
2. Abre Claude Code dentro de esa carpeta y pídele: "Sigue arquitectura-ia/GUIA_INSTALACION.md, instala paso a paso y confirma cada uno antes de pasar al siguiente".
3. Allí Claude Code sí puede ejecutar los comandos en tu máquina y verificar cada instalación.
