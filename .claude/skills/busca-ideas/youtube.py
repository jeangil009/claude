"""Cliente de la YouTube Data API y órdenes de «busca ideas».

No envía ninguna clave: el proxy del entorno añade el encabezado X-goog-api-key.
"""
import argparse
import http.client
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

from outliers import (CANAL_PROPIO, MAX_DIAS, MIN_VISTAS, Video, append_decision,
                      load_corpus, outlier_ratio, select)

BASE = "https://www.googleapis.com/youtube/v3/"
MAX_BUSQUEDAS = 8
AVISO_CUPO = "Se agotó el cupo de la API: se muestran solo los videos ya medidos."


class QuotaError(Exception):
    pass


class NotFoundError(RuntimeError):
    pass


def api_error(status: int, body: str) -> Exception:
    try:
        error = json.loads(body)["error"]
        message = error.get("message", "")
        reasons = {e.get("reason") for e in error.get("errors", [])}
    except (ValueError, KeyError, AttributeError):
        message, reasons = body[:200], set()
    text = f"YouTube respondió {status}: {message}"
    if status == 429 or (status == 403 and reasons & {"quotaExceeded", "rateLimitExceeded"}):
        return QuotaError(text)
    if status == 404:
        return NotFoundError(text)
    return RuntimeError(text)


def fetch(endpoint: str, params: dict) -> dict:
    url = BASE + endpoint + "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise api_error(error.code, error.read().decode("utf-8", "replace")) from None
    except urllib.error.URLError as error:
        raise RuntimeError(f"No se pudo llegar a YouTube: {error.reason}") from None
    except (OSError, http.client.HTTPException, ValueError) as error:
        raise RuntimeError(f"Se cortó la respuesta de YouTube: {error}") from None


def parse_duration(iso: str) -> int:
    match = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", iso)
    if not match:
        return 0
    days, hours, minutes, seconds = (int(x or 0) for x in match.groups())
    return days * 86400 + hours * 3600 + minutes * 60 + seconds


class YouTube:
    def __init__(self, fetch=fetch):
        self.fetch = fetch
        self._histories = {}

    def search(self, query: str, published_after: str) -> list[str]:
        data = self.fetch("search", {
            "part": "snippet", "type": "video", "order": "viewCount", "maxResults": 25,
            "q": query, "publishedAfter": published_after})
        return [i["id"]["videoId"] for i in data.get("items", []) if "videoId" in i.get("id", {})]

    def videos(self, ids: list[str], query: str = "") -> list[Video]:
        found = []
        for start in range(0, len(ids), 50):
            data = self.fetch("videos", {"part": "snippet,statistics,contentDetails",
                                         "id": ",".join(ids[start:start + 50])})
            for item in data.get("items", []):
                views = item.get("statistics", {}).get("viewCount")
                if views is None:
                    continue
                snippet = item["snippet"]
                found.append(Video(
                    item["id"], snippet["title"], snippet["channelId"], snippet["channelTitle"],
                    int(views),
                    datetime.fromisoformat(snippet["publishedAt"].replace("Z", "+00:00")),
                    parse_duration(item.get("contentDetails", {}).get("duration", "")), query))
        return found

    def history(self, channel_id: str) -> list[Video]:
        if channel_id not in self._histories:
            data = self.fetch("channels", {"part": "contentDetails", "id": channel_id})
            ids = []
            if data.get("items"):
                uploads = data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
                try:
                    page = self.fetch("playlistItems", {"part": "contentDetails",
                                                        "maxResults": 50, "playlistId": uploads})
                except NotFoundError:
                    page = {}
                ids = [i["contentDetails"]["videoId"] for i in page.get("items", [])]
            self._histories[channel_id] = self.videos(ids)
        return self._histories[channel_id]


def buscar(yt: YouTube, queries: list[str], corpus: list[dict],
           now: datetime) -> tuple[list[tuple[Video, float]], str | None]:
    if len(queries) > MAX_BUSQUEDAS:
        raise ValueError(f"Máximo {MAX_BUSQUEDAS} búsquedas por ejecución.")
    judged = {e["id"] for e in corpus}
    after = (now - timedelta(days=MAX_DIAS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    candidates, histories, aviso = [], {}, None
    try:
        for query in queries:
            found = yt.videos(yt.search(query, after), query)
            candidates += found
            for video in found:
                # solo se gasta cupo en canales con un candidato posible
                if (video.views >= MIN_VISTAS and video.id not in judged
                        and video.channel_id != CANAL_PROPIO):
                    histories[video.channel_id] = yt.history(video.channel_id)
    except QuotaError:
        aviso = AVISO_CUPO
    except RuntimeError as error:
        if not histories:  # nada medido: es un fallo, no «sin resultados»
            raise
        aviso = f"La búsqueda se interrumpió ({error}): se muestran los videos ya medidos."
    return select(candidates, histories, judged, now), aviso


def entry(video: Video, ratio: float | None) -> dict:
    return {"id": video.id, "enlace": f"https://www.youtube.com/watch?v={video.id}",
            "titulo": video.title, "canal": video.channel_title, "vistas": video.views,
            "multiplo": None if ratio is None else round(ratio, 1)}


def video_id(url: str) -> str:
    match = re.search(r"(?:[?&]v=|youtu\.be/|/shorts/)([\w-]+)", url)
    if not match:
        raise ValueError(f"No reconozco un video de YouTube en: {url}")
    return match.group(1)


def run(args, yt: YouTube, now: datetime):
    corpus_path = os.path.join(args.dir, "corpus.jsonl")
    last_path = os.path.join(args.dir, "ultimos.json")
    decided = {"fecha": now.date().isoformat()}
    if args.orden == "buscar":
        results, aviso = buscar(yt, args.q, load_corpus(corpus_path), now)
        rows = [{**entry(v, r), "publicado": v.published.date().isoformat()} for v, r in results]
        with open(last_path, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False)
        return {"resultados": rows, "aviso": aviso}
    if args.orden == "responder":
        rows = []
        if os.path.exists(last_path):
            with open(last_path, encoding="utf-8") as f:
                rows = json.load(f)
        row = next((r for r in rows if r["id"] == args.id), None)
        if row is None:
            raise ValueError(f"El video {args.id} no está en la última búsqueda.")
        row.pop("publicado", None)
        record = {**row, "decision": args.decision, "razon": args.razon, **decided}
        append_decision(corpus_path, record)
        return record
    if args.orden == "fusionar":
        if not os.path.exists(args.archivo):
            raise ValueError(f"No existe el archivo {args.archivo}")
        local = load_corpus(corpus_path)
        merged = load_corpus(args.archivo)
        merged += [e for e in local if e not in merged]
        merged.sort(key=lambda e: e.get("fecha", ""))
        with open(corpus_path + ".tmp", "w", encoding="utf-8") as f:
            f.writelines(json.dumps(e, ensure_ascii=False) + "\n" for e in merged)
        os.replace(corpus_path + ".tmp", corpus_path)
        return {"respuestas": len(merged)}
    if args.orden == "guardar":
        found = yt.videos([video_id(args.url)])
        if not found:
            raise ValueError("El video no existe o no muestra sus vistas.")
        ratio = outlier_ratio(found[0], yt.history(found[0].channel_id))
        record = {**entry(found[0], ratio), "decision": "si", "razon": args.razon, **decided}
        append_decision(corpus_path, record)
        return record
    latest = {e["id"]: e for e in load_corpus(corpus_path)}
    return [e for e in latest.values() if e.get("decision") == "si"]


def main(argv=None, yt: YouTube | None = None, now: datetime | None = None) -> int:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--dir", default=os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(description="Busca ideas")
    orders = parser.add_subparsers(dest="orden", required=True)
    orders.add_parser("buscar", parents=[common]).add_argument(
        "--q", nargs="+", action="extend", required=True)
    answer = orders.add_parser("responder", parents=[common])
    answer.add_argument("--id", required=True)
    answer.add_argument("--decision", choices=["si", "no"], required=True)
    answer.add_argument("--razon", required=True)
    save = orders.add_parser("guardar", parents=[common])
    save.add_argument("--url", required=True)
    save.add_argument("--razon", required=True)
    orders.add_parser("mostrar-si", parents=[common])
    orders.add_parser("fusionar", parents=[common]).add_argument("--archivo", required=True)
    args = parser.parse_args(argv)
    try:
        result = run(args, yt or YouTube(), now or datetime.now(timezone.utc))
    except (ValueError, RuntimeError, QuotaError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
