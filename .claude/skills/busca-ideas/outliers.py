"""Selección de videos que superan lo normal de su canal, y archivo de criterio."""
import json
import os
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta
from statistics import median

CANAL_PROPIO = "UCAi8tWJFsQw8d5e1w0BI54A"
MIN_MULTIPLO = 3.0
MIN_VISTAS = 10_000
MAX_DIAS = 365
MIN_COMPARABLES = 8
VENTANA = 30
MAX_POR_GRUPO = 2
MAX_SHORT = 180


@dataclass
class Video:
    id: str
    title: str
    channel_id: str
    channel_title: str
    views: int
    published: datetime
    seconds: int
    query: str = ""


def outlier_ratio(video: Video, history: list[Video]) -> float | None:
    """Veces que las vistas superan la mediana del canal en el mismo formato."""
    short = video.seconds <= MAX_SHORT
    same = [h for h in history
            if h.id != video.id and h.seconds > 0 and (h.seconds <= MAX_SHORT) == short]
    same.sort(key=lambda h: h.published, reverse=True)
    same = same[:VENTANA]
    if len(same) < MIN_COMPARABLES:
        return None
    typical = median(h.views for h in same)
    return video.views / typical if typical > 0 else None


def select(candidates: list[Video], histories: dict[str, list[Video]],
           judged_ids: set[str], now: datetime,
           limit: int = 10) -> list[tuple[Video, float]]:
    oldest = now - timedelta(days=MAX_DIAS)
    scored, seen = [], set()
    for c in candidates:
        if (c.id in seen or c.id in judged_ids or c.channel_id == CANAL_PROPIO
                or c.seconds <= 0 or c.views < MIN_VISTAS or c.published < oldest):
            continue
        seen.add(c.id)
        ratio = outlier_ratio(c, histories.get(c.channel_id, []))
        if ratio is not None and ratio >= MIN_MULTIPLO:
            scored.append((c, ratio))
    scored.sort(key=lambda pair: pair[1], reverse=True)
    result, channels, queries = [], Counter(), Counter()
    for video, ratio in scored:
        if len(result) == limit:
            break
        if channels[video.channel_id] >= MAX_POR_GRUPO or queries[video.query] >= MAX_POR_GRUPO:
            continue
        channels[video.channel_id] += 1
        queries[video.query] += 1
        result.append((video, ratio))
    return result


def load_corpus(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    entries = []
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(f"{path}: línea {number} dañada ({error.msg})") from error
    return entries


def append_decision(path: str, entry: dict) -> None:
    load_corpus(path)  # si está dañado, no se toca
    prefix = ""
    if os.path.exists(path) and os.path.getsize(path):
        with open(path, "rb") as f:
            f.seek(-1, os.SEEK_END)
            if f.read() != b"\n":
                prefix = "\n"
    with open(path, "a", encoding="utf-8") as f:
        f.write(prefix + json.dumps(entry, ensure_ascii=False) + "\n")
