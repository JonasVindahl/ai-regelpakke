#!/usr/bin/env python3
"""Lav en palet i OKLCH ud fra grundnuance og harmoniregel (ingen afhængigheder).

Modeller vælger de samme "smagfulde" farver hver gang. Dette script flytter
valget fra smag til regler: grundnuance fra en kilde (brand, foto, reference)
eller tilfældigt, accent fra en navngiven harmoniregel, faste lyshedstrin og
kontrastkrav. Metoden er den, der virkede i et rigtigt app-projekt.

Brug:
  python3 palette_make.py --hue 145 --rule split
  python3 palette_make.py --random --rule triad --seed 7
  python3 palette_make.py --hue 30 --rule mono --accent-chroma 0.12 --name "Varm ler"

Regler: complementary (+180), split (+150), analog (+35), triad (+120), mono (samme hue).
Output: tokens i lys og mørk, kontrast mod WCAG, og en linje til palette_check.py.
"""
from __future__ import annotations

import math
import random
import sys

RULES = {"complementary": 180, "split": 150, "analog": 35, "triad": 120, "mono": 0}


def oklch_to_rgb(L: float, C: float, h: float) -> tuple[float, float, float]:
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, bb


def in_gamut(rgb) -> bool:
    return all(-0.0005 <= c <= 1.0005 for c in rgb)


def to_hex(L: float, C: float, h: float) -> str:
    c = C
    rgb = oklch_to_rgb(L, c, h)
    while not in_gamut(rgb) and c > 0:
        c = max(0.0, c - 0.005)
        rgb = oklch_to_rgb(L, c, h)

    def enc(x: float) -> int:
        x = min(1.0, max(0.0, x))
        x = 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
        return round(x * 255)

    return "#" + "".join(f"{enc(x):02x}" for x in rgb)


def luminance(hexc: str) -> float:
    vals = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in vals]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def build(hue: float, acc_hue: float, nc: float, ac: float) -> dict[str, dict[str, str]]:
    dark = {
        "bg": to_hex(0.22, nc, hue), "raised": to_hex(0.27, nc, hue), "surf": to_hex(0.32, nc, hue),
        "text": to_hex(0.95, nc * 0.5, hue), "text2": to_hex(0.76, nc, hue),
        "acc": to_hex(0.74, ac, acc_hue),
    }
    light = {
        "bg": to_hex(0.975, nc * 0.6, hue), "raised": to_hex(0.995, nc * 0.3, hue), "surf": to_hex(0.93, nc, hue),
        "text": to_hex(0.22, nc, hue), "text2": to_hex(0.46, nc, hue),
        "acc": to_hex(0.55, ac, acc_hue),
    }
    for t in (dark, light):
        t["onacc"] = "#111111" if contrast(t["acc"], "#111111") >= contrast(t["acc"], "#ffffff") else "#ffffff"
    return {"mørk": dark, "lys": light}


def main(argv: list[str]) -> int:
    opts = {"--rule": "split", "--accent-chroma": "0.15", "--neutral-chroma": "0.018", "--name": ""}
    hue = None
    seed = None
    rnd = False
    i = 0
    while i < len(argv):
        k = argv[i]
        if k == "--random":
            rnd = True
            i += 1
        elif k == "--hue":
            hue = float(argv[i + 1]) % 360
            i += 2
        elif k == "--seed":
            seed = int(argv[i + 1])
            i += 2
        elif k in opts:
            opts[k] = argv[i + 1]
            i += 2
        else:
            print(__doc__)
            return 2
    if opts["--rule"] not in RULES:
        print(f"Ukendt regel. Vælg en af: {', '.join(RULES)}")
        return 2
    if hue is None:
        if not rnd:
            print(__doc__)
            return 2
        hue = random.Random(seed).uniform(0, 360)
    acc_hue = (hue + RULES[opts["--rule"]]) % 360
    nc, ac = float(opts["--neutral-chroma"]), float(opts["--accent-chroma"])
    name = opts["--name"] or f"h{hue:.0f} {opts['--rule']}"
    pal = build(hue, acc_hue, nc, ac)
    print(f"{name}: grundnuance {hue:.0f}, accent {acc_hue:.0f} ({opts['--rule']}), neutral C {nc}, accent C {ac}")
    bad = 0
    for mode, t in pal.items():
        print(f"\n{mode}")
        for k, v in t.items():
            print(f"  {k:7} {v}")
        checks = [("text/bg", t["text"], t["bg"], 7.0), ("text2/bg", t["text2"], t["bg"], 4.5),
                  ("acc/bg", t["acc"], t["bg"], 3.0), ("onacc/acc", t["onacc"], t["acc"], 4.5)]
        for label, a, b, need in checks:
            c = contrast(a, b)
            ok = c >= need
            bad += not ok
            print(f"  kontrast {label:9} {c:5.2f} (krav {need}) {'ok' if ok else 'FOR LAV'}")
        print(f'  til palette_check: "{name} {mode}: {t["bg"]} {t["surf"]} {t["text"]} {t["acc"]}"')
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
