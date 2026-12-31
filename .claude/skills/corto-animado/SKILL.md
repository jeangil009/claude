---
name: corto-animado
description: Usar cuando se pida un corto animado vertical (9:16, unos 30 s) sin créditos de IA, con ilustración dibujada por código, narración y subtítulos.
---

# Corto animado sin créditos

Base de trabajo: `motion/la-grieta/` (ejemplo completo de 30 s). Copiar la carpeta y adaptar.

| Archivo | Qué se cambia |
|---|---|
| `voz.py` | Texto e instrucción de voz (Qwen3-TTS, local y gratis) |
| `escenas.js` | Personajes, fondos y la lista `SC` (una función por escena) |
| `cfg.json` | Duración, cortes y subtítulos `[inicio, fin, texto]` |
| `render.js` | Retraso de la narración (`adelay`) y codificación |

## Pasos
1. Confirmar a nombre de quién va; por defecto, sin marca.
2. **Aprobar una muestra de voz antes de generar la narración completa.**
3. Instalar `torch qwen-tts soundfile` en un entorno virtual y ejecutar `python voz.py voz.wav`.
4. Medir pausas con `ffmpeg -af silencedetect` y ajustar `cfg.json`.
5. `node render.js prev` genera un cuadro por escena (`prev*.jpg`); revisarlos.
6. `node render.js` genera `la_grieta.mp4` (requiere Playwright y ffmpeg).
7. Transcribir el audio para comprobar que dice el guion completo.

## Límites
- El estilo es caricatura plana, no anime generado; decirlo antes de empezar.
- Voz: en "La grieta" (31-dic-2026) el usuario rechazó la narración y tres muestras de
  Qwen3 VoiceDesign directo. No reutilizar esas; ofrecer que grabe su voz u otra fuente.
