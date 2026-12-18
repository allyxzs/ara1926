"""Deterministic SVG: sweet/sour/bitter indices of the demo recipe."""
from .core import demo_result


def grafico_svg():
    d = demo_result()
    rows = [("Sweet", d["indices"]["sweet"], "#fb923c"),
            ("Sour", d["indices"]["sour"], "#a3e635"),
            ("Bitter", d["indices"]["bitter"], "#facc15"),
            ("Final ABV %", d["finalAbv"], "#f87171")]
    w, row_h = 880, 48
    h = 84 + len(rows) * row_h
    body = []
    for i, (label, v, color) in enumerate(rows):
        y = 68 + i * row_h
        bw = int(round(min(v, 30) / 30 * 520))
        body.append('<text x="24" y="%d" fill="#dbe7f3" font-size="16" font-family="sans-serif">%s</text>' % (y + 20, label))
        body.append('<rect x="210" y="%d" width="520" height="24" rx="8" fill="#ffffff18"/>' % y)
        body.append('<rect x="210" y="%d" width="%d" height="24" rx="8" fill="%s"/>' % (y, bw, color))
        body.append('<text x="%d" y="%d" fill="#a9bccd" font-size="15" font-family="sans-serif">%s</text>' % (222 + bw, y + 20, v))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
            '<rect width="%d" height="%d" fill="#080a10"/>'
            '<text x="24" y="40" fill="#f2f5f9" font-size="22" font-weight="bold" font-family="sans-serif">'
            'ARA 1926 — Demo balance (score %d/100, %s)</text>%s</svg>\n'
            % (w, h, w, h, w, h, d["score"], d["method"], "".join(body)))
