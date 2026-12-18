#!/usr/bin/env python3
"""QA de un reel: check de HyperFrames (zona segura de Reels) + fotogramas + hoja de contacto."""
import json, re, subprocess, sys, glob, shutil
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
specs = json.loads((ROOT / "specs.json").read_text(encoding="utf-8"))
TIMES = {"chat": "0.2,2.2,4.0,5.6,6.6,8.0", "costo": "0.2,2.2,4.6,5.4,6.0,7.6", "error": "0.2,1.8,3.0,4.6,6.2,8.0",
         "prompt": "0.2,3.2,5.6,7.0,8.6,10.2,11.2", "lista": "0.2,2.4,4.0,5.6,7.0,8.4"}
def run(rid, do_check=True, snap=True):
    r = next(x for x in specs["reels"] if x["id"] == rid)
    d = ROOT / "build" / rid
    out = []
    if do_check:
        p = subprocess.run(["npx", "hyperframes", "check", "--safe-zone", "reels"], cwd=d, capture_output=True, text=True, timeout=170)
        txt = p.stdout + p.stderr
        for ln in txt.splitlines():
            if ln.startswith("[hyperframes]") or "nested_structure" in ln or "Fix:" in ln: continue
            if re.search(r"✗|⚠|issues across|text checks|Check (passed|failed)|StaticGuard", ln): out.append(ln.strip()[:260])
    if snap:
        o = Path("/tmp/snaps") / rid
        shutil.rmtree(o, ignore_errors=True)
        subprocess.run(["npx", "hyperframes", "snapshot", "--at", TIMES[r["fmt"]], "--no-end", "--out", str(o), "--keep"], cwd=d, capture_output=True, text=True, timeout=170)
        fs = sorted(glob.glob(str(o / "at-*.png")), key=lambda f: float(re.search(r"at-([\d.]+)s", f).group(1)))
        ims = [Image.open(f).convert("RGB") for f in fs]
        w = 330; h = int(ims[0].height * w / ims[0].width)
        # recorte vertical a la banda útil 250..1300 para ver mejor
        c0, c1 = 250, 1300
        ims = [im.crop((0, c0, im.width, c1)).resize((w, int((c1 - c0) * w / im.width))) for im in ims]
        h = ims[0].height
        sheet = Image.new("RGB", (w * len(ims) + 4 * (len(ims) - 1), h), (0, 0, 0))
        for i, im in enumerate(ims): sheet.paste(im, (i * (w + 4), 0))
        sheet.save(f"/tmp/snaps/sheet_{rid}.png")
    return out
if __name__ == "__main__":
    for rid in sys.argv[1:]:
        print("==", rid)
        for l in run(rid): print(" ", l)
