# Busca ideas (fábrica, capa 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Proponer hasta 10 videos de YouTube que superan la mediana de su canal y aprender de las respuestas sí/no.

**Architecture:** Lógica pura (`outliers.py`), cliente de la API con transporte inyectable (`youtube.py`) y un `SKILL.md` que conduce la conversación y la copia en Drive.

**Tech Stack:** Python 3 (solo biblioteca estándar, `unittest`), YouTube Data API v3, conector de Google Drive.

**Spec:** `docs/superpowers/specs/2026-12-31-fabrica-descubrimiento-design.md`

## Global Constraints
- Carpeta: `.claude/skills/busca-ideas/`. Sin dependencias externas.
- Al menos 3 veces la mediana de los últimos 30 videos del canal en el mismo formato (Short: 180 s o menos).
- Al menos 10,000 vistas y publicado en los últimos 12 meses (365 días).
- Menos de 8 videos comparables: se descarta.
- Máximo 2 candidatos por canal y 2 por consulta; máximo 10 resultados; máximo 8 búsquedas por ejecución.
- Sin relleno: si hay menos de 10, se muestran los que haya.
- Canal propio excluido: `UCAi8tWJFsQw8d5e1w0BI54A`.
- `corpus.jsonl` y `ultimos.json` no se versionan. La clave nunca se escribe en archivos.

## Review Focus
1. Cupo agotado a mitad de la búsqueda: se entregan los ya medidos, con aviso.
2. Video sin contador de vistas visible, o transmisión en vivo (duración 0): se omite.
3. Mediana 0 en un canal: se descarta, sin error de división.
4. Línea dañada en `corpus.jsonl`: error con el número de línea; el archivo no se toca.
5. El mismo video hallado por dos consultas: aparece una vez.

---

### Task 1: Selección y archivo de criterio

**Files:**
- Create: `.claude/skills/busca-ideas/outliers.py`
- Test: `.claude/skills/busca-ideas/test_outliers.py`
- Modify: `.gitignore` (añadir `ultimos.json`)

**Interfaces — Produces:**
- `Video(id: str, title: str, channel_id: str, channel_title: str, views: int, published: datetime, seconds: int, query: str = "")` (dataclass)
- `outlier_ratio(video: Video, history: list[Video]) -> float | None`
- `select(candidates: list[Video], histories: dict[str, list[Video]], judged_ids: set[str], now: datetime, limit: int = 10) -> list[tuple[Video, float]]` (mayor múltiplo primero)
- `load_corpus(path: str) -> list[dict]`, `append_decision(path: str, entry: dict) -> None`; claves: `id, enlace, titulo, canal, vistas, multiplo, decision ("si"|"no"), razon, fecha`

- [ ] **Step 1: Escribir las pruebas.** Ayudante `v(id, views, channel="c", seconds=60, days=10, query="q")`; historial base: 8 Shorts de 10,000 vistas.
  - `test_ratio`: `v("x", 40000)` → `4.0`
  - `test_ratio_excludes_itself_and_other_format`: el propio id y videos de 600 s en el historial no cambian `4.0`
  - `test_ratio_uses_30_most_recent`: 30 recientes de 10,000 más 20 antiguos de 1,000 → `4.0`
  - `test_ratio_none`: 7 comparables → `None`; mediana 0 → `None`
  - `test_select_thresholds`: 29,999 vistas (múltiplo < 3), 9,999 vistas, 366 días, id ya juzgado, canal propio y `seconds=0` quedan fuera
  - `test_select_caps_and_order`: 3 del mismo canal → 2; 3 de la misma consulta → 2; orden descendente
  - `test_select_dedup`: mismo id dos veces → uno
  - `test_select_no_padding`: un candidato válido → lista de 1
  - `test_corpus_roundtrip`: archivo inexistente → `[]`; dos `append_decision` → 2 entradas; líneas en blanco ignoradas
  - `test_corpus_bad_line`: línea 2 dañada → `ValueError` cuyo mensaje contiene `línea 2`; `append_decision` lanza lo mismo y el contenido queda igual
- [ ] **Step 2:** `python3 -m unittest discover -s .claude/skills/busca-ideas` → FAIL (`No module named 'outliers'`).
- [ ] **Step 3:** Implementar las firmas anteriores.
- [ ] **Step 4:** Mismo comando → OK.
- [ ] **Step 5:** `git commit -m "busca-ideas: selección y archivo de criterio"`.

### Task 2: Cliente de YouTube y línea de comandos

**Files:**
- Create: `.claude/skills/busca-ideas/youtube.py`
- Test: `.claude/skills/busca-ideas/test_youtube.py`

**Interfaces — Consumes:** todo lo de Task 1. **Produces:**
- `parse_duration(iso: str) -> int`
- `class QuotaError(Exception)` (HTTP 429, o 403 con razón `quotaExceeded`)
- `YouTube(fetch: Callable[[str, dict], dict])` con `search(query, published_after) -> list[str]`, `videos(ids, query="") -> list[Video]`, `history(channel_id) -> list[Video]` (50 subidas más recientes, con caché por canal)
- `buscar(yt, queries, corpus, now) -> tuple[list[tuple[Video, float]], str | None]` (resultados, aviso)
- Órdenes: `buscar --q TEXTO...`, `responder --id ID --decision si|no --razon TEXTO`, `guardar --url URL --razon TEXTO`, `mostrar-si`; todas con `--dir` (por defecto, la carpeta del script)

Extremos de `https://www.googleapis.com/youtube/v3/`: `search` (`part=snippet, type=video, order=viewCount, maxResults=25`), `videos` (`part=snippet,statistics,contentDetails`, 50 ids por llamada), `channels` (`part=contentDetails` → `relatedPlaylists.uploads`), `playlistItems` (`part=contentDetails, maxResults=50`). El `fetch` real usa `urllib` sin clave: el proxy del entorno añade el encabezado `X-goog-api-key`.

- [ ] **Step 1: Escribir las pruebas** con un `fetch` falso que devuelve diccionarios con la forma de la API.
  - `test_duration`: `PT59S`→59, `PT3M`→180, `PT1H2M3S`→3723, `P0D`→0
  - `test_videos_skips_hidden_views`: sin `statistics.viewCount` → omitido
  - `test_buscar_flags_outlier`: un canal con historial → un resultado con múltiplo `4.0`
  - `test_buscar_quota_midway`: la 2.ª búsqueda lanza `QuotaError` → resultados de la 1.ª y aviso que contiene `cupo`
  - `test_buscar_limit`: 9 consultas → `ValueError`
  - `test_responder_uses_last_results`: id presente en `ultimos.json` → entrada completa en el corpus; id ausente → error
- [ ] **Step 2:** `python3 -m unittest discover -s .claude/skills/busca-ideas` → FAIL.
- [ ] **Step 3:** Implementar. `buscar` mide cada canal antes de pasar a la siguiente consulta, para que el corte por cupo conserve resultados; guarda `ultimos.json`.
- [ ] **Step 4:** Mismo comando → OK.
- [ ] **Step 5:** `git commit -m "busca-ideas: cliente de YouTube y órdenes"`.

### Task 3: Habilidad, clave y primera búsqueda real

**Files:**
- Create: `.claude/skills/busca-ideas/SKILL.md`

**Interfaces — Consumes:** las órdenes de Task 2.

- [ ] **Step 1:** Escribir `SKILL.md`: se activa con "busca ideas", "guarda este enlace", "muéstrame los sí"; baja de la carpeta privada de Drive "Falla Estructural - respaldo de videos" el `corpus-*.jsonl` más reciente; consultas base en español e inglés (derrumbe de puente, colapso de edificio, falla de presa, error de construcción, bridge collapse explained, building collapse engineering) más temas de los "sí", máximo 8; descarta temas que el canal ya publicó; muestra título, enlace, vistas, múltiplo, fecha y ángulo; tras las respuestas sube `corpus-AAAA-MM-DD-HHMM.jsonl`.
- [ ] **Step 2 (dueño):** Crear en Google Cloud una clave restringida a "YouTube Data API v3" y guardarla en el formulario seguro del entorno (`request_credential`, host `www.googleapis.com`, encabezado `X-goog-api-key`, sin prefijo). Nunca pegarla en el chat.
- [ ] **Step 3:** `python3 .claude/skills/busca-ideas/youtube.py buscar --q "derrumbe de puente"` → JSON con 0 a 10 resultados y sin error.
- [ ] **Step 4:** Abrir dos resultados en la API y confirmar que vistas y enlace coinciden.
- [ ] **Step 5:** `git status --short` no muestra `corpus.jsonl` ni `ultimos.json`; `git commit -m "busca-ideas: habilidad"` y `git push`.
