"""Drawing helpers in the AILAYZER brand. Text becomes outlines because GitHub blocks web fonts inside SVG images."""
import json, math, pathlib, random
ROOT = pathlib.Path(__file__).resolve().parent.parent
G = json.loads((ROOT / "scripts/glyphs.json").read_text("utf-8"))
ICONS = json.loads((ROOT / "scripts/icons.json").read_text("utf-8"))
BG, ELEV, SOFT, TEXT, DIM, MUTE, LINE, LINE2, MINT = "#0A0A0B", "#0F0F11", "#131316", "#F0F0F2", "#8A8A93", "#3F3F47", "#1A1A1F", "#26262E", "#5EEAD4"
def width(s, size, font="sans", ls=0): return sum(G[font][c][0] / 1000 + ls for c in s) * size
def text(s, x, y, size, fill, font="sans", ls=0, anchor="start"):
    if anchor != "start": x -= width(s, size, font, ls) * (1 if anchor == "end" else .5)
    out, cx = [], 0
    for c in s:
        adv, d = G[font][c]
        if d: out.append(f'<path transform="translate({cx:.0f})" d="{d}"/>')
        cx += adv + ls * 1000
    return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({size/1000:.4f})">{"".join(out)}</g>'
def tags(items, x, y, xmax=9999):
    """Outlined pills, wrapped at xmax. y is the top of the first row."""
    o, x0 = [], x
    for s in items:
        w = width(s, 13, "mono") + 22
        if x + w > xmax: x, y = x0, y + 34
        o.append(f'<rect x="{x+.5:.1f}" y="{y+.5}" width="{w:.1f}" height="26" rx="13" fill="none" stroke="{LINE2}"/>' + text(s, x + 11, y + 18, 13, DIM, "mono")); x += w + 8
    return "".join(o)
def rule(x1, y1, x2, y2, c=LINE2): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" fill="none"/>'
def panel(w, h, body, title, css="", fill=BG, rx=4):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title>'
            f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><clipPath id="r"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>'
            f'<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{fill}"/>{body}</g><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="none" stroke="{LINE2}"/></svg>')
def save(name, s):
    (ROOT / "assets").mkdir(exist_ok=True); (ROOT / "assets" / f"{name}.svg").write_text(s, "utf-8")
def both(name, fn):
    save(name, fn(False)); save(name + "-mobile", fn(True))
