import contextlib
import http.client
import io
import json
import os
import tempfile
import unittest
from unittest import mock
from datetime import datetime, timezone

from outliers import load_corpus
from youtube import (NotFoundError, QuotaError, YouTube, api_error, buscar, fetch,
                     main, parse_duration)

NOW = datetime(2026, 12, 31, tzinfo=timezone.utc)
SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SKILL.md")


def item(id, views, channel="c", duration="PT50S", published="2026-12-01T00:00:00Z"):
    stats = {} if views is None else {"viewCount": str(views)}
    return {"id": id, "statistics": stats, "contentDetails": {"duration": duration},
            "snippet": {"title": "t " + id, "channelId": channel,
                        "channelTitle": "n " + channel, "publishedAt": published}}


class Fake:
    """Responde con la forma de la YouTube Data API."""

    def __init__(self, searches, quota_on=None):
        self.searches, self.quota_on = searches, quota_on
        self.items = {f"h{i}": item(f"h{i}", 10000) for i in range(8)}
        self.items["x"] = item("x", 40000)

    def __call__(self, endpoint, params):
        if endpoint == "search":
            if params["q"] == self.quota_on:
                raise QuotaError("sin cupo")
            return {"items": [{"id": {"videoId": i}} for i in self.searches[params["q"]]]}
        if endpoint == "videos":
            return {"items": [self.items[i] for i in params["id"].split(",")]}
        if endpoint == "channels":
            return {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "U"}}}]}
        return {"items": [{"contentDetails": {"videoId": f"h{i}"}} for i in range(8)]}


class Api(unittest.TestCase):
    def test_duration(self):
        got = [parse_duration(d) for d in ("PT59S", "PT3M", "PT1H2M3S", "P0D")]
        self.assertEqual(got, [59, 180, 3723, 0])

    def test_videos_skips_hidden_views(self):
        fake = Fake({})
        fake.items["n"] = item("n", None)
        self.assertEqual([v.id for v in YouTube(fake).videos(["n", "x"])], ["x"])

    def test_quota_errors_are_recognised(self):
        for status, reason in ((429, "rateLimitExceeded"), (403, "quotaExceeded")):
            body = json.dumps({"error": {"message": "m", "errors": [{"reason": reason}]}})
            self.assertIsInstance(api_error(status, body), QuotaError)
        other = api_error(403, '{"error": {"message": "API key not valid"}}')
        self.assertNotIsInstance(other, QuotaError)
        self.assertIn("API key not valid", str(other))
        self.assertIn("502", str(api_error(502, "<html>")))


class Buscar(unittest.TestCase):
    def test_buscar_flags_outlier(self):
        results, aviso = buscar(YouTube(Fake({"a": ["x"]})), ["a"], [], NOW)
        self.assertEqual([(v.id, r) for v, r in results], [("x", 4.0)])
        self.assertIsNone(aviso)

    def test_buscar_quota_midway(self):
        yt = YouTube(Fake({"a": ["x"]}, quota_on="b"))
        results, aviso = buscar(yt, ["a", "b"], [], NOW)
        self.assertEqual([v.id for v, _ in results], ["x"])
        self.assertIn("cupo", aviso)

    def test_buscar_limit(self):
        with self.assertRaises(ValueError):
            buscar(YouTube(Fake({})), [str(i) for i in range(9)], [], NOW)


class Fallos(unittest.TestCase):
    def failing(self, endpoint_to_fail, error, searches, when=lambda params: True):
        fake = Fake(searches)

        def call(endpoint, params):
            if endpoint == endpoint_to_fail and when(params):
                raise error
            return fake(endpoint, params)
        return YouTube(call)

    def test_network_errors_become_runtime_errors(self):
        for error in (TimeoutError("lento"), http.client.RemoteDisconnected("cortó")):
            with mock.patch("urllib.request.urlopen", side_effect=error):
                with self.assertRaises(RuntimeError):
                    fetch("videos", {})

    def test_channel_without_uploads_list_is_skipped(self):
        self.assertIsInstance(api_error(404, "{}"), NotFoundError)
        yt = self.failing("playlistItems", NotFoundError("404"), {"a": ["x"]})
        self.assertEqual(buscar(yt, ["a"], [], NOW), ([], None))

    def test_failure_midway_keeps_measured_results(self):
        yt = self.failing("search", RuntimeError("500"), {"a": ["x"]},
                          when=lambda params: params["q"] == "b")
        results, aviso = buscar(yt, ["a", "b"], [], NOW)
        self.assertEqual([v.id for v, _ in results], ["x"])
        self.assertIn("500", aviso)

    def test_failure_before_measuring_is_an_error(self):
        yt = self.failing("search", RuntimeError("clave"), {})
        with self.assertRaises(RuntimeError):
            buscar(yt, ["a"], [], NOW)


class Cli(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = folder.name
        self.corpus = os.path.join(self.dir, "corpus.jsonl")

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = main([*args, "--dir", self.dir], YouTube(Fake({"a": ["x"]})), NOW)
        return code, out.getvalue()

    def test_responder_uses_last_results(self):
        code, out = self.run_cli("buscar", "--q", "a")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["resultados"][0]["multiplo"], 4.0)
        code, _ = self.run_cli("responder", "--id", "x", "--decision", "si",
                               "--razon", "buen gancho")
        self.assertEqual(code, 0)
        self.assertEqual(load_corpus(self.corpus), [{
            "id": "x", "enlace": "https://www.youtube.com/watch?v=x", "titulo": "t x",
            "canal": "n c", "vistas": 40000, "multiplo": 4.0,
            "decision": "si", "razon": "buen gancho", "fecha": "2026-12-31"}])
        code, _ = self.run_cli("responder", "--id", "zz", "--decision", "no", "--razon", "r")
        self.assertEqual(code, 1)

    def test_id_starting_with_dash(self):
        with open(os.path.join(self.dir, "ultimos.json"), "w") as f:
            json.dump([{"id": "-ab", "titulo": "t"}], f)
        code, _ = self.run_cli("responder", "--id=-ab", "--decision", "no", "--razon=-no")
        self.assertEqual((code, load_corpus(self.corpus)[0]["id"]), (0, "-ab"))
        with open(SKILL, encoding="utf-8") as f:
            self.assertIn("responder --id=<id>", f.read())

    def test_fusionar_keeps_answers_from_both_sides(self):
        def write(path, *rows):
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(r) + "\n" for r in rows)
        a = {"id": "a", "decision": "si", "fecha": "2026-12-30"}
        b = {"id": "b", "decision": "si", "fecha": "2026-12-31"}
        c = {"id": "c", "decision": "no", "fecha": "2026-12-29"}
        other = os.path.join(self.dir, "drive.jsonl")
        write(self.corpus, a, b)
        write(other, a, c)
        code, _ = self.run_cli("fusionar", "--archivo", other)
        self.assertEqual(code, 0)
        self.assertEqual(load_corpus(self.corpus), [c, a, b])
        code, _ = self.run_cli("fusionar", "--archivo", os.path.join(self.dir, "no-existe"))
        self.assertEqual(code, 1)

    def test_guardar_and_mostrar_si(self):
        self.run_cli("guardar", "--url", "https://youtu.be/x?si=1", "--razon", "r")
        code, out = self.run_cli("mostrar-si")
        self.assertEqual((code, [e["id"] for e in json.loads(out)]), (0, ["x"]))
        self.run_cli("guardar", "--url", "https://www.youtube.com/shorts/x", "--razon", "r2")
        self.assertEqual([e["razon"] for e in json.loads(self.run_cli("mostrar-si")[1])], ["r2"])


if __name__ == "__main__":
    unittest.main()
