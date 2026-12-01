"""Numbers for the motion part: cubic-bezier progress, frame sampling at the measured WinForms tick,
alpha quantization, drift pixel steps, colour contrast of the buzz flash, flash area, loader speeds."""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")


def bezier(x1, y1, x2, y2):
    def bx(t):
        return 3 * x1 * t * (1 - t) ** 2 + 3 * x2 * t * t * (1 - t) + t ** 3

    def by(t):
        return 3 * y1 * t * (1 - t) ** 2 + 3 * y2 * t * t * (1 - t) + t ** 3

    def solve(x):
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if bx(mid) < x:
                lo = mid
            else:
                hi = mid
        return by((lo + hi) / 2)

    return solve


CURVES = {
    "overlay (0.16,1,0.3,1)": (0.16, 1, 0.3, 1),
    "travel (0.87,0,0.13,1)": (0.87, 0, 0.13, 1),
    "tw ease-out (0,0,0.2,1)": (0, 0, 0.2, 1),
    "tw default/ease-in-out (0.4,0,0.2,1)": (0.4, 0, 0.2, 1),
    "tw ease-in (0.4,0,1,1)": (0.4, 0, 1, 1),
    "css ease (0.25,0.1,0.25,1)": (0.25, 0.1, 0.25, 1),
    "css ease-out (0,0,0.58,1)": (0, 0, 0.58, 1),
    "css ease-in-out (0.42,0,0.58,1)": (0.42, 0, 0.58, 1),
    "logo (0.39,0.29,0.5,0.59)": (0.39, 0.29, 0.5, 0.59),
    "pulse (0.4,0,0.6,1)": (0.4, 0, 0.6, 1),
    "zoom-img (0.24,0.25,0.05,1)": (0.24, 0.25, 0.05, 1),
}

print("== progress at fraction of duration")
for name, c in CURVES.items():
    f = bezier(*c)
    print(f"{name:40s}", "  ".join(f"{p:>3.0%}:{f(p):6.3f}" for p in (0.1, 0.25, 0.5, 0.75, 0.9)))

TICK = 15.65  # measured mean spacing of a WinForms Timer at Interval 14 on the owner's machine
P95 = 26.0

print("\n== frames per duration at the measured tick")
for d in (75, 100, 150, 200, 250, 300, 500, 700, 1000):
    print(f"{d:5d} ms -> {d / TICK:5.1f} frames at mean {TICK} ms; {d / P95:5.1f} at p95 {P95} ms")

print("\n== overlay-show 300 ms sampled at the measured tick: opacity, alpha byte, drift for 240 px")
f = bezier(0.16, 1, 0.3, 1)
height = 240
drift = 0.02 * height
k = 0
last_move = None
prev_px = None
alphas = []
while True:
    t = min(k * TICK, 300)
    p = f(t / 300)
    alpha = int(p * 255)
    px = round(-drift * (1 - p))
    alphas.append(alpha)
    if prev_px is not None and px != prev_px:
        last_move = t
    prev_px = px
    print(f"  frame {k:2d} t={t:6.1f} ms  p={p:5.3f}  alpha={alpha:3d}  y-offset={px:+d}px")
    if t >= 300:
        break
    k += 1
print(f"  distinct alpha levels {len(set(alphas))}; last whole-pixel move at {last_move} ms (drift {drift:.1f} px)")

print("\n== existing fade: +0.14 per tick, Interval 14")
op = 0.0
n = 0
while op < 1.0:
    op = min(1.0, op + 0.14)
    n += 1
print(f"  visible steps {n}; nominal {n * 14} ms; at measured mean {n * TICK:.0f} ms; at p95 {n * P95:.0f} ms;"
      f" at the documented 55 ms accuracy {n * 55} ms")

print("\n== time to reach 95% / 99% visibility")
for name, (dur, c) in {"existing linear 8 x 15.65": (8 * TICK, (0, 0, 1, 1)),
                       "overlay-show 300": (300, (0.16, 1, 0.3, 1)),
                       "overlay-show 100 (dropdown-content-show)": (100, (0.16, 1, 0.3, 1))}.items():
    g = bezier(*c)
    t95 = next(t for t in range(0, int(dur) + 2) if g(min(t / dur, 1)) >= 0.95)
    t99 = next(t for t in range(0, int(dur) + 2) if g(min(t / dur, 1)) >= 0.99)
    print(f"  {name:42s} 95% at {t95:4d} ms, 99% at {t99:4d} ms")

print("\n== button colour tween: 200 ms tw ease-out, frames and progress")
g = bezier(0, 0, 0.2, 1)
print("  ", [round(g(min(k * TICK / 200, 1)), 3) for k in range(0, 14)])


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(hexs):
    r, g_, b = (int(hexs[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * lin(r) + 0.7152 * lin(g_) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def lab(hexs):
    r, g_, b = (lin(int(hexs[i:i + 2], 16)) for i in (1, 3, 5))
    x = (0.4124 * r + 0.3576 * g_ + 0.1805 * b) / 0.95047
    y = (0.2126 * r + 0.7152 * g_ + 0.0722 * b) / 1.0
    z = (0.0193 * r + 0.1192 * g_ + 0.9505 * b) / 1.08883

    def fn(v):
        return v ** (1 / 3) if v > 216 / 24389 else (24389 / 27 * v + 16) / 116

    fx, fy, fz = fn(x), fn(y), fn(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def de76(a, b):
    return math.dist(lab(a), lab(b))


BUZZ = "#E62828"
print("\n== buzz flash colour against each resting border")
for name, col in {"WindowBorder (base)": "#D8D8D8", "AccentPrimary (info)": "#217346",
                  "AccentWarn": "#F0A400", "AccentError": "#DA3232", "AccentQuestion": "#0078D4"}.items():
    print(f"  {name:22s} {col}: contrast {contrast(col, BUZZ):4.2f}:1, dE76 {de76(col, BUZZ):5.1f}")
for col in (BUZZ, "#DA3232"):
    r, g_, b = (int(col[i:i + 2], 16) for i in (1, 3, 5))
    print(f"  {col} red ratio R/(R+G+B) = {r / (r + g_ + b):.3f}")

print("\n== flash area of a 1.5 px border vs WCAG 25% of 341x256")
limit = 0.25 * 341 * 256
for w, h in ((350, 160), (550, 300), (550, 420)):
    area = 1.5 * 2 * (w + h)
    print(f"  {w}x{h}: {area:,.0f} px^2 vs {limit:,.0f} px^2 ({area / limit:.0%} of the limit)")

print("\n== loader speeds per measured frame")
print(f"  spin 1s linear: {360 / 1000 * TICK:.1f} deg/frame mean, {360 / 1000 * P95:.1f} deg at p95")
print(f"  ShimmeringLoader 2000 px over 2 s: {1000 / 1000 * TICK:.1f} px/frame mean")
for pane in (350, 420):
    travel = 1.10 * pane
    print(f"  LoadingLine in {pane}px: {travel:.0f} px per 1.15 s half-cycle = {travel / 1150 * TICK:.1f} px/frame")
print(f"  pulse 2s: opacity 1 -> 0.5 -> 1; ping 1s scale 1 -> 2, opacity -> 0 by 75%")
