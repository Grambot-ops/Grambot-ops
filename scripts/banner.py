# /// script
# requires-python = ">=3.12"
# ///
"""Generate the profile banner: the Lorenz butterfly from mmt-labs.be as an animated SVG.

Two trajectories start 1e-5 apart (the same setup as the site's background).
Each gets a faint full path plus a bright "comet" that travels along it. The
comets move by integration time, not by path length, so they ride together
first and visibly split once the trajectories diverge.

Run: uv run scripts/banner.py   (writes assets/banner-dark.svg and assets/banner-light.svg)
"""

from __future__ import annotations

import math
from pathlib import Path

SIGMA, RHO, BETA = 10.0, 28.0, 8.0 / 3.0
DT = 0.0065
DELTA_ZERO = 1e-5
SETTLE_STEPS = 4350  # same start as the site: just before the visible split
DRAW_STEPS = 5200  # length of the drawn trajectories
SAMPLE_EVERY = 3  # keep every 3rd point in the SVG path
KEYFRAMES = 120  # time samples used to sync the comets
LOOP_SECONDS = 60

W, H = 1200, 340
CENTER = (0.0, 0.0, 25.0)
YAW, PITCH, FOCAL = -0.68, 0.16, 115.0
SCALE = 6.9

THEMES = {
    "dark": {
        "bg": "#1b1b25",
        "grid": "#bf94ff",
        "a": "#b598f0",
        "b": "#79cacf",
        "fg": "#d3d3dc",
        "muted": "#8d8d9e",
    },
    "light": {
        "bg": "#efeff5",
        "grid": "#6d28d9",
        "a": "#6b4bc4",
        "b": "#00778d",
        "fg": "#282833",
        "muted": "#6a6a7a",
    },
}


def deriv(p: tuple[float, float, float]) -> tuple[float, float, float]:
    x, y, z = p
    return (SIGMA * (y - x), x * (RHO - z) - y, x * y - BETA * z)


def rk4(p: tuple[float, float, float]) -> tuple[float, float, float]:
    def add(a, k, h):
        return tuple(a[i] + k[i] * h for i in range(3))

    k1 = deriv(p)
    k2 = deriv(add(p, k1, DT / 2))
    k3 = deriv(add(p, k2, DT / 2))
    k4 = deriv(add(p, k3, DT))
    return tuple(p[i] + DT / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(3))


def project(p: tuple[float, float, float]) -> tuple[float, float]:
    cx, cy, cz = (p[i] - CENTER[i] for i in range(3))
    rx = cx * math.cos(YAW) - cy * math.sin(YAW)
    ry = cx * math.sin(YAW) + cy * math.cos(YAW)
    rz = cz * math.cos(PITCH) - ry * math.sin(PITCH)
    depth = ry * math.cos(PITCH) + cz * math.sin(PITCH)
    persp = FOCAL / (FOCAL + depth * 0.55)
    return (W / 2 + rx * SCALE * persp, H / 2 + 6 - rz * SCALE * persp)


def trajectory(x0: float) -> list[tuple[float, float]]:
    p = (x0, 0.0, 0.0)
    for _ in range(SETTLE_STEPS):
        p = rk4(p)
    pts = []
    for i in range(DRAW_STEPS):
        p = rk4(p)
        if i % SAMPLE_EVERY == 0:
            pts.append(project(p))
    return pts


def path_d(pts: list[tuple[float, float]]) -> str:
    out = [f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"]
    out += [f"L{x:.1f} {y:.1f}" for x, y in pts[1:]]
    return "".join(out)


def length_fractions(pts: list[tuple[float, float]]) -> list[float]:
    """Cumulative path length at each point, as a fraction of the total."""
    acc = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        acc.append(acc[-1] + math.hypot(x1 - x0, y1 - y0))
    total = acc[-1]
    return [a / total for a in acc]


def comet_keyframes(name: str, fracs: list[float], tail: float) -> str:
    """Dash offset keyframes so the dash's leading edge follows integration time."""
    n = len(fracs) - 1
    lines = [f"@keyframes {name}{{"]
    for k in range(KEYFRAMES + 1):
        t = k / KEYFRAMES
        s = fracs[round(t * n)]
        lines.append(f"{t * 100:.2f}%{{stroke-dashoffset:{tail - s:.5f}}}")
    lines.append("}")
    return "".join(lines)


def grid(color: str) -> str:
    parts = []
    for x in range(40, W, 40):
        parts.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
    for y in range(20, H, 40):
        parts.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    return f'<g stroke="{color}" stroke-opacity="0.05" stroke-width="1">{"".join(parts)}</g>'


def build(theme: dict[str, str], a: list, b: list) -> str:
    fa, fb = length_fractions(a), length_fractions(b)
    tail, head = 0.035, 0.0015
    css = [
        comet_keyframes("ta", fa, tail),
        comet_keyframes("ha", fa, head),
        comet_keyframes("tb", fb, tail),
        comet_keyframes("hb", fb, head),
        "@keyframes fade{0%{opacity:0}3%{opacity:1}94%{opacity:1}100%{opacity:0}}",
        f".c{{fill:none;stroke-linecap:round;animation-duration:{LOOP_SECONDS}s;animation-timing-function:linear;animation-iteration-count:infinite}}",
        f".g{{animation:fade {LOOP_SECONDS}s linear infinite}}",
        f".ta{{stroke-dasharray:{tail} 2;stroke-width:2;stroke-opacity:.55;animation-name:ta}}",
        f".ha{{stroke-dasharray:{head} 2;stroke-width:5;animation-name:ha}}",
        f".tb{{stroke-dasharray:{tail} 2;stroke-width:2;stroke-opacity:.55;animation-name:tb}}",
        f".hb{{stroke-dasharray:{head} 2;stroke-width:5;animation-name:hb}}",
        "@media (prefers-reduced-motion:reduce){.c,.g{animation:none}.g{display:none}.base{stroke-opacity:.32}}",
    ]
    da, db = path_d(a), path_d(b)
    mono = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Lorenz butterfly: two trajectories that start almost together and split apart">
<style>{"".join(css)}</style>
<rect width="{W}" height="{H}" rx="14" fill="{theme["bg"]}"/>
{grid(theme["grid"])}
<defs>
<path id="a" pathLength="1" d="{da}"/>
<path id="b" pathLength="1" d="{db}"/>
</defs>
<use href="#a" class="base" fill="none" stroke="{theme["a"]}" stroke-opacity=".2" stroke-width="1"/>
<use href="#b" class="base" fill="none" stroke="{theme["b"]}" stroke-opacity=".2" stroke-width="1"/>
<g class="g" fill="none">
<use href="#a" class="c ta" stroke="{theme["a"]}"/>
<use href="#b" class="c tb" stroke="{theme["b"]}"/>
<use href="#a" class="c ha" stroke="{theme["a"]}"/>
<use href="#b" class="c hb" stroke="{theme["b"]}"/>
</g>
<g transform="translate(36 34) scale(1.25)" fill="none">
<path d="M5 24.5 V14 a4.25 4.25 0 0 1 8.5 0 V24.5 M13.5 14 a4.25 4.25 0 0 1 8.5 0 V24.5" stroke="{theme["fg"]}" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="26.4" cy="22.9" r="2.2" fill="{theme["b"]}"/>
</g>
<text x="{W - 36}" y="{H - 30}" text-anchor="end" font-family="{mono}" font-size="15" fill="{theme["muted"]}">mmt-labs.be</text>
</svg>
"""


def main() -> None:
    a = trajectory(0.1)
    b = trajectory(0.1 + DELTA_ZERO)
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"banner-{name}.svg").write_text(build(theme, a, b))
    # Where the split becomes visible, as a share of the loop (for tuning).
    for i, ((xa, ya), (xb, yb)) in enumerate(zip(a, b)):
        if math.hypot(xa - xb, ya - yb) > 4:
            print(f"split visible at {i / len(a):.0%} of the loop")
            break


if __name__ == "__main__":
    main()
