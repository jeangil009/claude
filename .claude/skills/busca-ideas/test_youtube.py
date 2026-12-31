import contextlib
import io
import json
import os
import tempfile
import unittest
from datetime import datetime, timezone

from outliers import load_corpus
from youtube import QuotaError, YouTube, api_error, buscar, main, parse_duration

NOW = datetime(2026, 12, 31, tzinfo=timezone.utc)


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

    def test_guardar_and_mostrar_si(self):
        self.run_cli("guardar", "--url", "https://youtu.be/x?si=1", "--razon", "r")
        code, out = self.run_cli("mostrar-si")
        self.assertEqual((code, [e["id"] for e in json.loads(out)]), (0, ["x"]))
        self.run_cli("guardar", "--url", "https://www.youtube.com/shorts/x", "--razon", "r2")
        self.assertEqual([e["razon"] for e in json.loads(self.run_cli("mostrar-si")[1])], ["r2"])


if __name__ == "__main__":
    unittest.main()
