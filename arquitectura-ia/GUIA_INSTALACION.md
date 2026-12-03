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
