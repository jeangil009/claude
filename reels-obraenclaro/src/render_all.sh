#!/bin/bash
# Renderiza todos los proyectos build/<id> a out/<id>.mp4 (calidad delivery)
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/out"
for d in "$ROOT"/build/*/; do id=$(basename "$d")
  [ -f "$ROOT/out/$id.mp4" ] && continue
  (cd "$d" && npx hyperframes render --quality "${Q:-delivery}" --output "$ROOT/out/$id.mp4" >/tmp/render_$id.log 2>&1) && echo "$id ok" || echo "$id FAIL"
done
