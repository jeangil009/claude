#!/usr/bin/env python3
"""Música v2 de @obraenclaro (reimplementación local, estilo lo-fi/house suave).

Piano eléctrico cálido en estéreo con eco corto, bajo redondo, bombo suave en cada
tiempo, hi-hat filtrado bajito, whoosh suave en los cortes y un «ding» armónico
corto en el remate. Sin onda cuadrada, sin bajo con compuerta, sin ruido blanco sin
filtrar, sin campana inarmónica (parcial 2.76) ni impacto grave largo de 55 Hz.
"""
import wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
KEYS = {"Am": 9, "Em": 4, "Dm": 2, "Bm": 11, "F#m": 6, "Cm": 0}
# i - VI - III - VII (menor natural): (raíz relativa, calidad)
PROG = [(0, "m"), (8, "M"), (3, "M"), (10, "M")]


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def _env(n, a, d, floor=0.0):
    """Ataque lineal corto + caída exponencial."""
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e * (1 - floor) + floor * 0


def epiano(freq, dur, vel=1.0):
    """Piano eléctrico tipo Rhodes: FM suave (seno modulando seno), cálido."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t / 0.35) + 0.25
    car = np.sin(2 * np.pi * freq * t + idx * np.sin(2 * np.pi * freq * t))
    bell = 0.18 * np.sin(2 * np.pi * freq * 4 * t) * np.exp(-t / 0.08)  # armónico exacto (x4)
    tone = (car + bell) * _env(n, 0.006, 0.55)
    return vel * tone


def bass(freq, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * freq * 2 * t)
    return s * _env(n, 0.012, 0.45)


def kick(vel=1.0):
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    f = 46 + 90 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return vel * np.sin(ph) * np.exp(-t / 0.09) * np.minimum(1, t / 0.002)


def hat(rng, vel=1.0):
    n = int(0.06 * SR)
    noise = rng.standard_normal(n)
    sos = butter(4, [6500, 11000], btype="bandpass", fs=SR, output="sos")
    x = sosfilt(sos, noise)
    return vel * x * np.exp(-np.arange(n) / SR / 0.016)


def whoosh(rng, dur=0.5):
    n = int(dur * SR)
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    # barrido: filtro paso banda que sube de 500 a 3200 Hz, por bloques
    blocks = 24
    bl = n // blocks
    for i in range(blocks):
        c = 500 * (3200 / 500) ** (i / (blocks - 1))
        sos = butter(2, [c * 0.7, c * 1.4], btype="bandpass", fs=SR, output="sos")
        seg = sosfilt(sos, noise[i * bl:(i + 1) * bl if i < blocks - 1 else n])
        out[i * bl:i * bl + len(seg)] = seg
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return out * env


def ding(freq, dur=1.1):
    """Campanita armónica: parciales 1, 2, 3 y 4 exactos con caída corta."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * freq * t) + 0.45 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t / 0.35)
         + 0.2 * np.sin(2 * np.pi * freq * 3 * t) * np.exp(-t / 0.2) + 0.1 * np.sin(2 * np.pi * freq * 4 * t) * np.exp(-t / 0.12))
    return x * _env(n, 0.003, 0.32)


def _place(buf, x, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= buf.shape[1]:
        return
    j = min(buf.shape[1], i + len(x))
    x = x[: j - i] * gain
    buf[0, i:j] += x * (1 - max(0, pan))
    buf[1, i:j] += x * (1 + min(0, pan))


def make_music(path, dur, cuts=(), dings=(), end=None, key="Am", bpm=118, seed=0):
    rng = np.random.default_rng(seed)
    N = int(dur * SR)
    buf = np.zeros((2, N))
    beat = 60.0 / bpm
    root_pc = KEYS[key]
    nbeats = int(dur / beat) + 1
    for b in range(nbeats):
        t = b * beat
        bar = b // 4
        deg, q = PROG[bar % 4]
        root = 48 + (root_pc + deg) % 12
        if root < 47:
            root += 12
        third = 3 if q == "m" else 4
        chord = [root + 12, root + 12 + third, root + 12 + 7, root + 12 + 12 + 2 if q == "M" else root + 12 + 10]
        pos = b % 4
        # piano: acorde en 1 y 3, notas sueltas a contratiempo
        if pos in (0, 2):
            for k, m in enumerate(chord):
                _place(buf, epiano(mtof(m), beat * 1.8, 0.32), t + 0.012 * k, 1.0, pan=(-0.25 if k % 2 else 0.25))
        if pos in (1, 3):
            m = chord[(b + bar) % 3]
            _place(buf, epiano(mtof(m + 12), beat * 0.9, 0.25), t + beat * 0.5, 1.0, pan=0.35 if pos == 1 else -0.35)
        # bajo en 1 y 3
        if pos in (0, 2):
            _place(buf, bass(mtof(root - 12), beat * 1.5), t, 0.55, 0)
        # bombo suave en cada tiempo, hat a contratiempo
        _place(buf, kick(), t, 0.42 if pos == 0 else 0.34, 0)
        _place(buf, hat(rng), t + beat * 0.5, 0.07, pan=0.2)
    # eco corto (≈ 3/8 de tiempo) filtrado, sólo piano+bajo
    d = int(beat * 0.75 * SR)
    sos = butter(2, 2400, btype="lowpass", fs=SR, output="sos")
    echo = sosfilt(sos, buf[::-1].copy(), axis=1)
    out = buf.copy()
    out[:, d:] += 0.28 * buf[::-1, :-d]
    # whoosh en los cortes
    for c in cuts:
        w = whoosh(rng, 0.5)
        _place(out, w, max(0, c - 0.32), 0.16, 0)
    # ding en el remate: quinta de la tónica
    fd = mtof(72 + root_pc % 12 + 7 - 12 if root_pc < 6 else 60 + root_pc + 7)
    for dg in dings:
        _place(out, ding(fd), dg, 0.30, 0)
        _place(out, ding(fd * 1.5, 0.9), dg + 0.07, 0.14, 0.3)
    # fundidos
    fi = int(0.05 * SR)
    out[:, :fi] *= np.linspace(0, 1, fi)
    fo = int(0.7 * SR)
    out[:, -fo:] *= np.linspace(1, 0, fo)
    peak = np.max(np.abs(out)) + 1e-9
    out = out / peak * 0.891  # ≈ -1 dBFS
    pcm = (out.T * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return path


if __name__ == "__main__":
    make_music("/tmp/test_music.wav", 9, cuts=[1.3, 3.0], dings=[6.3], key="Am", bpm=118)
    print("ok")
