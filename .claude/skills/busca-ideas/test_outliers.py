import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

from outliers import Video, append_decision, load_corpus, outlier_ratio, select

NOW = datetime(2026, 12, 31, tzinfo=timezone.utc)


def v(id, views, channel="c", seconds=60, days=10, query="q"):
    return Video(id, "t " + id, channel, "n " + channel, views,
                 NOW - timedelta(days=days), seconds, query)


def base(channel="c", n=8, views=10000, days=20):
    return [v(f"{channel}h{i}", views, channel, days=days + i) for i in range(n)]


class Ratio(unittest.TestCase):
    def test_ratio(self):
        self.assertEqual(outlier_ratio(v("x", 40000), base()), 4.0)

    def test_ratio_excludes_itself_and_other_format(self):
        x = v("x", 40000)
        history = base() + [x] + [v(f"l{i}", 1, seconds=600) for i in range(20)]
        self.assertEqual(outlier_ratio(x, history), 4.0)

    def test_ratio_uses_30_most_recent(self):
        history = [v(f"n{i}", 10000, days=20 + i) for i in range(30)]
        history += [v(f"o{i}", 1000, days=300 + i) for i in range(20)]
        self.assertEqual(outlier_ratio(v("x", 40000), history), 4.0)

    def test_ratio_none(self):
        self.assertIsNone(outlier_ratio(v("x", 40000), base(n=7)))
        self.assertIsNone(outlier_ratio(v("x", 40000), base(views=0)))


class Select(unittest.TestCase):
    def pick(self, candidates, judged=frozenset(), channels=("c",)):
        histories = {c: base(c) for c in channels}
        return [x.id for x, _ in select(candidates, histories, set(judged), NOW)]

    def test_select_thresholds(self):
        own = "UCAi8tWJFsQw8d5e1w0BI54A"
        candidates = [v("low", 29999), v("old", 40000, days=366),
                      v("seen", 40000), v("own", 40000, own),
                      v("live", 40000, seconds=0), v("ok", 40000)]
        self.assertEqual(self.pick(candidates, {"seen"}, ("c", own)), ["ok"])

    def test_select_minimum_views(self):
        histories = {"c": base(views=1000)}
        self.assertEqual(select([v("s", 9999)], histories, set(), NOW), [])

    def test_select_caps_and_order(self):
        same_channel = [v(f"a{i}", 40000 + i * 1000, "a", query=f"q{i}") for i in range(3)]
        same_query = [v(f"q{c}", views, c, query="z")
                      for c, views in (("b", 90000), ("d", 80000), ("e", 70000))]
        got = self.pick(same_channel + same_query, channels=("a", "b", "d", "e"))
        self.assertEqual(got, ["qb", "qd", "a2", "a1"])

    def test_select_dedup(self):
        self.assertEqual(self.pick([v("x", 40000), v("x", 40000, query="r")]), ["x"])

    def test_select_no_padding(self):
        self.assertEqual(self.pick([v("x", 40000), v("y", 100)]), ["x"])


class Corpus(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "corpus.jsonl")

    def test_corpus_roundtrip(self):
        self.assertEqual(load_corpus(self.path), [])
        append_decision(self.path, {"id": "a", "razon": "sí, ñ"})
        with open(self.path, "a", encoding="utf-8") as f:
            f.write("\n")
        append_decision(self.path, {"id": "b"})
        self.assertEqual([e["id"] for e in load_corpus(self.path)], ["a", "b"])

    def test_corpus_bad_line(self):
        content = '{"id": "a"}\n{roto\n'
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(content)
        with self.assertRaisesRegex(ValueError, "línea 2"):
            load_corpus(self.path)
        with self.assertRaisesRegex(ValueError, "línea 2"):
            append_decision(self.path, {"id": "b"})
        with open(self.path, encoding="utf-8") as f:
            self.assertEqual(f.read(), content)


if __name__ == "__main__":
    unittest.main()
