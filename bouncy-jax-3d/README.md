# Bouncy Jax 3D

Modelo 3D de Bouncy y su pueblo de juguete, hecho por código con Blender (`pip install bpy`). Bouncy va siempre erguido, en dos patas.

- `bj.py`: personaje, escenario, luz y cámara.
- `an.py`: animación de "Contamos hasta 3". Poses sueltas: `python an.py t 0.45 1.9`. Video completo, en dos procesos: `mkdir -p f; python an.py 0 2 & python an.py 1 2 & wait`.
- `fin.py`: música, efectos, voz y subtítulos: `python fin.py salida.mp4` (requiere numpy, Pillow y ffmpeg).

Se ejecuta desde esta carpeta. Las voces de `voz/` se generaron con Piper (es_MX-claude-high). Tipografía: Archivo Black (licencia OFL).

## Historia: ¡El globo se escapa! (19.5 s)

1. `voz_nino.py`: voz infantil con Kokoro (ef_dora, licencia Apache 2.0), subida de tono y timbre con WORLD. Requiere `kok.onnx` y `ef_dora.bin` de `onnx-community/Kokoro-82M-v1.0-ONNX` en Hugging Face. Las voces ya generadas están en `nino/`.
2. `musica.py`: música original en MIDI, tocada con fluidsynth y FluidR3_GM; crea `m.wav`.
3. `globo.py`: escenas y animación: `mkdir -p g; python globo.py 0 2 & python globo.py 1 2 & wait`.
4. `globo_montaje.py salida.mp4`: efectos, mezcla y subtítulos (requiere scipy).

`tiempos.py` tiene las frases y su momento.

### Voz infantil, versión 2

`voz_nino_v2.py` genera la voz con Qwen3-TTS VoiceDesign (1.7B) a partir de una descripción, en una sola toma, sin modificar el tono. El modelo va en `mod/`. `voz_cortar.py` separa las frases y `tiempos2.py` (variable `VOZ=B` o `VOZ=C`) las coloca. Sustituye a `voz_nino.py`, que sonaba robótica. El usuario eligió la voz B: `globo.py` y `globo_montaje.py` se ejecutan con `VOZ=B`.

## Bouncy v3 (en revisión)

Personaje rehecho para parecerse al original: `v3/base.py` (modelo), `v3/luz.py` (luz y pueblo), `v3/mira.py` (vistas f, p, l). Se ejecuta dentro de `v3/`. Falta la aprobación del usuario antes de animar.
