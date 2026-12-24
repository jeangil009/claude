# Bouncy Jax 3D

Modelo 3D de Bouncy y su pueblo de juguete, hecho por código con Blender (`pip install bpy`). Bouncy va siempre erguido, en dos patas.

- `bj.py`: personaje, escenario, luz y cámara.
- `an.py`: animación de "Contamos hasta 3". Poses sueltas: `python an.py t 0.45 1.9`. Video completo, en dos procesos: `mkdir -p f; python an.py 0 2 & python an.py 1 2 & wait`.
- `fin.py`: música, efectos, voz y subtítulos: `python fin.py salida.mp4` (requiere numpy, Pillow y ffmpeg).

Se ejecuta desde esta carpeta. Las voces de `voz/` se generaron con Piper (es_MX-claude-high). Tipografía: Archivo Black (licencia OFL).
