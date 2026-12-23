#!/usr/bin/env python3
"""Tjek farvepaletter for AI-standardfælden (ingen afhængigheder).

Brug:
  python3 palette_check.py "Retning A: #1e2128 #2c333a #2bb3a0 #f0a030" "Retning B: ..."
  python3 palette_check.py --file paletter.txt      (én retning pr. linje)
  python3 palette_check.py --register register.txt "Ny: #hex ..."
      sammenlign også med tidligere godkendte paletter (én pr. linje,
      samme format), så nye projekter ikke genbruger samme look

Hver retning er et navn, kolon og hex-farver, med baggrunden først. Scriptet viser
OKLCH (L, C, hue) for hver farve og advarer om:
  * accent i teal/petroleum-båndet sammen med rav/orange (den hyppigste AI-default)
  * mørk blågrå "skifer" som neutral flade
  * beige/havregryn + terrakotta (anden-ordens-fælden)
  * lilla-blå gradientpar
  * kobolt/blå + rav/orange (den komplementære standard)
  * aubergine-flade + terrakotta/koral
  * retninger, hvis accentnuancer ligger under 60 grader fra hinanden
Exitkode 1 ved advarsler, så det kan bruges som gate.
"""
from __future__ import annotations

import math
import re
import sys


def srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_to_oklch(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (srgb_to_linear(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (x ** (1 / 3) for x in (l, m, s))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    bb = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    C = math.hypot(a, bb)
    H = math.degrees(math.atan2(bb, a)) % 360
    return L, C, H


def in_band(h: float, lo: float, hi: float) -> bool:
    return lo <= h <= hi


def hue_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360
    return min(d, 360 - d)


def terra_any(accents) -> bool:
    return any(in_band(d[3], 20, 55) for d in accents)


def signature_of(colors: list[str]) -> tuple[float | None, tuple[float, float] | None]:
    data = [hex_to_oklch(c) for c in colors]
    acc = [d for d in data if d[1] >= 0.08]
    main_h = max(acc, key=lambda d: d[1])[2] if acc else None
    bg = data[0] if data else None  # første farve er fladen (bg)
    return main_h, ((bg[0], bg[2]) if bg else None)


def parse_spec(spec: str) -> tuple[str, list[str]]:
    name, _, rest = spec.partition(":")
    colors = re.findall(r"#?[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", rest or name)
    return (name.strip() if rest else "palet"), colors


def analyse(name: str, colors: list[str]) -> tuple[list[str], float | None]:
    warns: list[str] = []
    data = [(c, *hex_to_oklch(c)) for c in colors]
    accents = [d for d in data if d[2] >= 0.08]          # mættede farver
    neutrals = [d for d in data if d[2] < 0.04]
    print(f"\n{name}")
    for c, L, C, H in data:
        role = "accent" if C >= 0.08 else ("neutral" if C < 0.04 else "dæmpet")
        print(f"  {c:8} L={L:.2f} C={C:.3f} h={H:5.1f}  {role}")
    teal = any(in_band(H, 165, 215) for _, _, _, H in accents)
    amber = any(in_band(H, 40, 85) for _, _, _, H in accents)
    green = any(in_band(H, 130, 165) for _, _, _, H in accents)
    if teal and amber:
        warns.append("teal/petroleum + rav/orange: den hyppigste AI-standardpalet")
    if green and amber:
        warns.append("grøn + rav/orange: variant af samme standard")
    slate = [d for d in data if d[2] < 0.08 and d[1] < 0.35
             and 0.008 <= d[2] and in_band(d[3], 215, 275)]
    if slate:
        warns.append("mørk blågrå skifer-flade (hue 215-275): AI-default for mørkt tema")
    beige = [d for d in data if d[1] > 0.85 and 0.01 <= d[2] < 0.06 and in_band(d[3], 55, 100)]
    terra = [d for d in accents if in_band(d[3], 25, 55) and d[1] < 0.7]
    if beige and terra:
        warns.append("beige/havregryn + terrakotta: anden-ordens-fælden")
    blue = any(in_band(H, 240, 275) for _, _, _, H in accents)
    if blue and amber:
        warns.append("kobolt/blå + rav/orange: komplementær AI-standard")
    aub = [d for d in data if d[1] < 0.35 and 0.02 <= d[2] and in_band(d[3], 300, 350)]
    if aub and terra_any(accents):
        warns.append("aubergine-flade + terrakotta/koral: AI-standard")
    if any(in_band(d[3], 265, 310) for d in accents) and any(in_band(d[3], 240, 265) for d in accents):
        warns.append("lilla + blå accenter: klassisk AI-gradientpar")
    main = max(accents, key=lambda d: d[2])[3] if accents else None
    for w in warns:
        print(f"  ADVARSEL: {w}")
    return warns, main


def main(argv: list[str]) -> int:
    register: list[str] = []
    specs: list[str] = []
    i = 0
    while i < len(argv):
        if argv[i] == "--file" and i + 1 < len(argv):
            specs += [ln.strip() for ln in open(argv[i + 1], encoding="utf-8") if ln.strip() and not ln.startswith("#")]
            i += 2
        elif argv[i] == "--register" and i + 1 < len(argv):
            try:
                register = [ln.strip() for ln in open(argv[i + 1], encoding="utf-8") if ":" in ln and not ln.lstrip().startswith(("<!--", "|"))]
            except FileNotFoundError:
                register = []
            i += 2
        else:
            specs.append(argv[i])
            i += 1
    if not specs:
        print(__doc__)
        return 2
    total = 0
    mains: list[tuple[str, float]] = []
    sigs: list[tuple[str, tuple]] = []
    for spec in specs:
        name, colors = parse_spec(spec)
        if not colors:
            continue
        warns, main_h = analyse(name, colors)
        total += len(warns)
        if main_h is not None:
            mains.append((name, main_h))
        sigs.append((name, signature_of(colors)))
    for i in range(len(mains)):
        for j in range(i + 1, len(mains)):
            d = hue_dist(mains[i][1], mains[j][1])
            if d < 60:
                print(f"\nADVARSEL: '{mains[i][0]}' og '{mains[j][0]}' har accentnuancer kun {d:.0f} grader fra hinanden. Det er ikke reelt forskellige retninger.")
                total += 1
    for line in register:
        rname, rcolors = parse_spec(line)
        if not rcolors:
            continue
        r_main, r_bg = signature_of(rcolors)
        for name, (n_main, n_bg) in sigs:
            same_acc = r_main is not None and n_main is not None and hue_dist(r_main, n_main) < 30
            same_bg = (r_bg is not None and n_bg is not None and abs(r_bg[0] - n_bg[0]) < 0.08
                       and hue_dist(r_bg[1], n_bg[1]) < 25)
            if same_acc and same_bg:
                print(f"\nADVARSEL: '{name}' ligner tidligere palet '{rname}' (samme accent og flade). Vælg en ny retning eller begrund genbrug.")
                total += 1
    print(f"\n{total} advarsel(er).")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
