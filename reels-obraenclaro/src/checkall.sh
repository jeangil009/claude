#!/bin/bash
# Corre check --safe-zone reels en todos los proyectos y resume fallas
cd "$(dirname "$0")/../build"
for d in */; do d=${d%/}
  out=$(cd $d && npx hyperframes check --safe-zone reels 2>&1)
  if echo "$out" | grep -q "Check passed"; then
    w=$(echo "$out" | grep -c "outside_safe_zone\|content_overlap\|line_unread\|tween_tail\|✗")
    echo "$d OK warn=$w"
  else
    echo "$d FAIL"; echo "$out" | grep -E "✗|⚠" | grep -v overflowed | head -5
  fi
done
