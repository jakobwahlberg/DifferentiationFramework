"""The two charts in images/, drawn from the code as it stands. Run: `python -m framework.chart`.

  images/all-atoms.svg   every lasting atom to x = 30 (the range the rules were made on)
  images/to-lead.svg     the same rule on every lasting atom to x = 82
Bars are calculated mass / measured - 1, in percent. No measured mass goes into the calculated one.
"""
import os

GREEN, BROWN, RED, INK, SOFT, GRID, AXIS = '#1D9E75', '#BA7517', '#E24B4A', '#2C2C2A', '#5F5E5A', '#E5E3DC', '#888780'
W, H, LEFT, RIGHT, TOP, BASE = 1360, 560, 70, 1340, 60, 438


def colour(v):
    return GREEN if abs(v) <= 0.01 else BROWN if abs(v) <= 0.1 else RED


def draw(rows, title, sub, top, bottom, ticks, label_every, band_to=None):
    """rows: [(name, x, off in percent)]. top and bottom: the axis ends in percent."""
    y = lambda v: TOP + (BASE - TOP) * (top - v) / (top - bottom)
    n = len(rows)
    step = (RIGHT - LEFT) / n
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="{LEFT}" y="30" font-size="18" fill="{INK}">{title}</text>',
         f'<text x="{LEFT}" y="50" font-size="13" fill="{SOFT}">{sub}</text>']
    if band_to is not None:
        k = sum(1 for r in rows if r[1] <= band_to)
        o.append(f'<rect x="{LEFT}" y="{TOP}" width="{k * step:.1f}" height="{BASE - TOP}" fill="#F1EFE8"/>')
        o.append(f'<text x="{LEFT + k * step / 2:.1f}" y="{BASE - 10}" font-size="12" fill="{SOFT}" text-anchor="middle">rules made here</text>')
    for t in ticks:
        zero = abs(t) < 1e-12
        o.append(f'<line x1="{LEFT}" y1="{y(t):.1f}" x2="{RIGHT}" y2="{y(t):.1f}" stroke="{AXIS if zero else GRID}" stroke-width="{1 if zero else 0.5}"/>')
        o.append(f'<text x="{LEFT - 8}" y="{y(t) + 4:.1f}" font-size="12" fill="{SOFT}" text-anchor="end">{t:+.2f}</text>')
    for i, (name, x, v) in enumerate(rows):
        x0, w = LEFT + i * step + 0.1 * step, 0.8 * step
        a, b = sorted((y(0), y(max(min(v, top), bottom))))
        o.append(f'<rect x="{x0:.1f}" y="{a:.1f}" width="{w:.1f}" height="{max(b - a, 0.8):.1f}" fill="{colour(v)}"/>')
        if label_every(i, name, x):
            cx = x0 + w / 2 + 3.5
            o.append(f'<text x="{cx:.1f}" y="462" font-size="10" fill="#444441" text-anchor="end" transform="rotate(-90 {cx:.1f} 462)">{name}</text>')
    for j, (c, lab) in enumerate(((GREEN, 'within 0.01 %'), (BROWN, '0.01 to 0.1 %'), (RED, 'over 0.1 %'))):
        o.append(f'<rect x="{LEFT + 170 * j}" y="538" width="12" height="12" fill="{c}"/><text x="{LEFT + 18 + 170 * j}" y="548" font-size="12" fill="#444441">{lab}</text>')
    o.append('</svg>')
    return '\n'.join(o) + '\n'


def main():
    from .beyond_zinc import run
    rows = [(name, x, 100 * off) for name, x, W_, off, _, _ in run(82)]
    made = [r for r in rows if r[1] <= 30]
    n1, n2 = sum(abs(r[2]) <= 0.01 for r in made), sum(abs(r[2]) <= 0.02 for r in made)
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images')
    a = draw(made, 'Every lasting atom to x = 30, computed by the classes: calculated mass ÷ measured − 1 (%)',
             f'The reported reading: relations split by depth, the layer, the closing, the lone stroke, the arch. {n1} of {len(made)} within 0.01 %, {n2} within 0.02 %.',
             0.02, -0.10, (0.02, 0.0, -0.02, -0.04, -0.06, -0.08, -0.10), lambda i, name, x: True)
    first = {}
    for i, (name, x, v) in enumerate(rows):
        first.setdefault(x, i)
    m1, m2 = sum(abs(r[2]) <= 0.01 for r in rows), sum(abs(r[2]) <= 0.02 for r in rows)
    b = draw(rows, 'The same rule on every lasting atom to x = 82: calculated mass ÷ measured − 1 (%)',
             f'{m1} of {len(rows)} within 0.01 %, {m2} within 0.02 %. Labels mark the first form of every fifth kind.',
             0.02, -0.10, (0.02, 0.0, -0.02, -0.04, -0.06, -0.08, -0.10), lambda i, name, x: (x % 5 == 0 or x in (1, 82)) and first[x] == i, band_to=30)
    for fname, svg in (('all-atoms.svg', a), ('to-lead.svg', b)):
        open(os.path.join(here, fname), 'w', encoding='utf-8').write(svg)
        print('wrote images/' + fname)


if __name__ == '__main__':
    main()
