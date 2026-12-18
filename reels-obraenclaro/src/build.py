#!/usr/bin/env python3
"""Arma build/<id>/ (proyecto HyperFrames por reel) a partir de specs.json.

uso: build.py [id ...]   (sin ids = todos)
"""
import json, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from musica import make_music, KEYS

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
BUILD = ROOT / "build"
specs = json.loads((ROOT / "specs.json").read_text(encoding="utf-8"))
FMT = specs["fmt"]
KEYLIST = list(KEYS)  # Am, Em, Dm, Bm, F#m, Cm
BPMS = [115, 116, 118, 119, 120, 122]

ids = set(sys.argv[1:])
tpl = (SRC / "template.html").read_text(encoding="utf-8")
for r in specs["reels"]:
    if ids and r["id"] not in ids:
        continue
    d = BUILD / r["id"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "fonts").mkdir(exist_ok=True)
    for f in (ROOT / "fonts").glob("*.woff2"):
        shutil.copy(f, d / "fonts" / f.name)
    shutil.copy(SRC / "gsap.min.js", d / "gsap.min.js")
    shutil.copy(ROOT / "project" / "hyperframes.json", d / "hyperframes.json")
    shutil.copy(ROOT / "project" / "meta.json", d / "meta.json")
    html = (tpl.replace("__DUR__", str(r["dur"]))
               .replace("__ID__", r["id"])
               .replace("__SPEC__", json.dumps(r["spec"], ensure_ascii=False)))
    (d / "index.html").write_text(html, encoding="utf-8")
    f = FMT[r["fmt"]]
    n = r["order"]
    make_music(str(d / "music.wav"), r["dur"], cuts=f["cuts"], dings=f["dings"], end=f["end"],
               key=KEYLIST[n % len(KEYLIST)], bpm=BPMS[n % len(BPMS)], seed=n)
    print("build", r["id"], r["fmt"], r["dur"], "s")
