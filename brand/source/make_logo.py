"""Build the UoGM AI Research Hub logo set (SVG with text as outlines, PNG via headless Chrome).

Usage: python3 make_logo.py <inter_font_dir> <out_dir>
The mark: a six-blade aperture (perception) around a hub of seven nodes (intelligence, the research hub).
"""
import math, subprocess, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NAVY, TEAL, BLUE, MINT = "#0B1F4B", "#14B8A6", "#0284C7", "#2DD4BF"
BLADES_LIGHT = [("#0B1F4B", "#1D3A8A"), ("#1D3A8A", "#2563EB"), ("#2563EB", "#0EA5E9"),
                ("#0284C7", "#06B6D4"), ("#0E9F9A", "#2DD4BF"), ("#0F766E", "#14B8A6")]
BLADES_DARK = [("#22409A", "#3B6FE0")] + BLADES_LIGHT[1:]  # the navy blade would vanish on navy


def mark(cx, cy, R, rc, gap, bg, blades, core, uid, rot=-90):
    """Aperture blades bounded by the extended edges of a hexagon of circumradius rc, inside a circle R."""
    V = [(cx + rc * math.cos(math.radians(rot + 60 * i)), cy + rc * math.sin(math.radians(rot + 60 * i)))
         for i in range(6)]
    P = []
    for i in range(6):
        a, b = V[i], V[(i + 1) % 6]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy)
        dx, dy = dx / n, dy / n
        fx, fy = b[0] - cx, b[1] - cy
        B, C = fx * dx + fy * dy, fx * fx + fy * fy - R * R
        t = -B + math.sqrt(B * B - C)
        P.append((b[0] + t * dx, b[1] + t * dy))
    defs, out = [], []
    for i in range(6):
        v, p, q = V[(i + 1) % 6], P[i], P[(i + 1) % 6]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        defs.append(f'<linearGradient id="{uid}{i}" gradientUnits="userSpaceOnUse" x1="{mx:.1f}" y1="{my:.1f}" '
                    f'x2="{v[0]:.1f}" y2="{v[1]:.1f}"><stop offset="0" stop-color="{blades[i][0]}"/>'
                    f'<stop offset="1" stop-color="{blades[i][1]}"/></linearGradient>')
        stroke = f' stroke="{bg}" stroke-width="{gap}" stroke-linejoin="round"' if bg != "none" else ""
        out.append(f'<path d="M{v[0]:.2f},{v[1]:.2f} L{p[0]:.2f},{p[1]:.2f} A{R},{R} 0 0 1 {q[0]:.2f},{q[1]:.2f} Z" '
                   f'fill="url(#{uid}{i})"{stroke}/>')
    r0 = rc * 0.30
    rr = rc * math.cos(math.radians(30)) - gap * 0.9
    for i in range(6):
        a = math.radians(rot + 30 + 60 * i)
        out.append(f'<line x1="{cx + r0 * math.cos(a):.1f}" y1="{cy + r0 * math.sin(a):.1f}" '
                   f'x2="{cx + rr * math.cos(a):.1f}" y2="{cy + rr * math.sin(a):.1f}" stroke="{core}" '
                   f'stroke-width="{rc * 0.055:.1f}" stroke-linecap="round"/>')
        out.append(f'<circle cx="{cx + rr * math.cos(a):.1f}" cy="{cy + rr * math.sin(a):.1f}" r="{rc * 0.075:.1f}" fill="{core}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r0:.1f}" fill="{core}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r0 * 0.42:.1f}" fill="{MINT}"/>')
    return "<defs>" + "".join(defs) + "</defs>" + "".join(out)


def text_path(font, s, x, y, size, spacing, fill):
    """Text as outlines, so the SVG renders the same without the font installed."""
    gs, cmap, scale = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    parts, pen_x = [], 0.0
    for ch in s:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, x + pen_x, y)))
        if pen.getCommands():
            parts.append(pen.getCommands())
        pen_x += font["hmtx"][g][0] * scale + spacing
    return f'<path d="{" ".join(parts)}" fill="{fill}"/>'


def svg(w, h, body, bg):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg != "none" else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{rect}{body}</svg>\n')


def main(font_dir, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    bold, med = TTFont(f"{font_dir}/Inter-Bold.ttf"), TTFont(f"{font_dir}/Inter-Medium.ttf")
    files = {
        "mark.svg": svg(1024, 1024, mark(512, 512, 400, 150, 13, "#ffffff", BLADES_LIGHT, NAVY, "m"), "none"),
        "mark-dark.svg": svg(1024, 1024, mark(512, 512, 400, 150, 13, NAVY, BLADES_DARK, "#ffffff", "d"), "none"),
        "avatar.svg": svg(1024, 1024, mark(512, 512, 380, 142, 13, "#ffffff", BLADES_LIGHT, NAVY, "a"), "#ffffff"),
    }
    for name, bg, blades, fg, acc in (("lockup", "#ffffff", BLADES_LIGHT, NAVY, BLUE),
                                      ("lockup-dark", NAVY, BLADES_DARK, "#ffffff", MINT)):
        body = (mark(400, 350, 280, 104, 10, bg, blades, fg, name[0])
                + text_path(bold, "UoGM", 880, 300, 190, -4, fg)
                + text_path(med, "AI Research Hub", 884, 428, 104, -1, fg)
                + text_path(med, "PERCEPTION · INTELLIGENCE · AUTONOMY · TRUST", 888, 526, 40, 5, acc))
        files[f"{name}.svg"] = svg(2300, 700, body, bg)
    for name, content in files.items():
        (out / name).write_text(content)
        w, h = (1024, 1024) if not name.startswith("lockup") else (2300, 700)
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--default-background-color=00000000", f"--window-size={w},{h}",
                        f"--screenshot={(out / name).with_suffix('.png').resolve()}",
                        (out / name).resolve().as_uri()], check=True, capture_output=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
