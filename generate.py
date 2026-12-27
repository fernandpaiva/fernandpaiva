"""Draws the README artwork. Edit the texts below and run: python3 generate.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "assets"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

THEMES = {
    "light": dict(bg="#DDEBE4", text="#10231F", muted="#48635A", me="#FFFFFF", me_t="#10231F",
                  you="#1B6B52", you_t="#FFFFFF", line="#9DB9AD", tick="#8FE0FF", dot="#D9480F"),
    "dark": dict(bg="#13241F", text="#EAF4EF", muted="#9DB8AD", me="#223A33", me_t="#EAF4EF",
                   you="#2A7F63", you_t="#FFFFFF", line="#446358", tick="#9BE5FF", dot="#FF9A5C"),
}

# (who, lines)
CHAT = [
    ("you", ["Hi! What do you do?"]),
    ("me", ["I build whole SaaS products,", "from database to app store."]),
    ("you", ["Anything live?"]),
    ("me", ["Three: Trivu, Agefy and Waply."]),
    ("you", ["Who fixes them when they break?"]),
    ("me", ["Also me. Servers, deploys", "and support. 😅"]),
]

PRODUCTS = [
    ("trivu", "Trivu", ["Scheduling and management", "for salons and barbershops."], "trivu.com.br"),
    ("agefy", "Agefy", ["Customers book without", "leaving WhatsApp."], "agefy.chat"),
    ("waply", "Waply", ["WhatsApp API for", "software and AI agents."], "waply.dev"),
]

PATH = [
    ("Your system", "or AI agent"),
    (".NET 10 API", "saves, returns 202"),
    ("PostgreSQL", "holds the queue"),
    ("Worker", "picks up and sends"),
    ("WhatsApp", "delivers to phone"),
]


def text_width(s, t):
    """Estimated width, with slack for each system font."""
    p = {**dict.fromkeys("il.,:!'|", .28), **dict.fromkeys("frtj I", .36), **dict.fromkeys("mwMW", .86), "😅": 1.3}
    return sum(p.get(c, .68 if c.isupper() else .565) for c in s) * t


def svg(w, h, title, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title><style>text{{font-family:{FONT}}}{css}'
            f'@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.typing,.dot{{opacity:0}}}}'
            f'</style>{body}</svg>\n')


def chat(c, x, y, w, t=17):
    out, css, clock = [], "", .2
    lh, px, py, n = t * 1.35, 15, 11, 0
    for who, lines in CHAT:
        extra = 28 if who == "you" else 0
        bw = max(text_width(l, t) for l in lines) + 2 * px + extra
        bh = lh * len(lines) + 2 * py - 3
        bx = x + w - bw if who == "you" else x
        if who == "me":
            start, end = clock + .5, clock + 1.5
            pts = "".join(f'<circle cx="{bx+20+i*12}" cy="{y+19}" r="4" fill="{c["muted"]}"/>' for i in range(3))
            out.append(f'<g class="typing" style="animation:typing {end-start:.1f}s {start:.1f}s both">'
                       f'<rect x="{bx}" y="{y}" width="64" height="38" rx="16" fill="{c["me"]}"/>{pts}</g>')
            clock = end
        else:
            clock += .9 if n else 0
        color = c[who]
        radius = 16
        g = f'<rect x="{bx:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{radius}" fill="{color}"/>'
        corner = bx + bw - radius if who == "you" else bx
        g += f'<rect x="{corner:.1f}" y="{y+bh-radius:.1f}" width="{radius}" height="{radius}" rx="4" fill="{color}"/>'
        for i, l in enumerate(lines):
            g += f'<text x="{bx+px:.1f}" y="{y+py+t*.88+i*lh:.1f}" font-size="{t}" fill="{c[who + "_t"]}">{escape(l)}</text>'
        if who == "you":
            tx, ty = bx + bw - 31, y + bh - 15
            g += (f'<path d="M{tx:.1f} {ty:.1f}l4 4 8-9M{tx+7:.1f} {ty+3:.1f}l1 1 8-9" fill="none" stroke="{c["tick"]}" '
                  'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
        out.append(f'<g style="animation:pop .35s {clock:.1f}s cubic-bezier(.2,.8,.3,1) both">{g}</g>')
        y += bh + (14 if who == "me" else 8)
        n += 1
    css = ("@keyframes pop{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
           "@keyframes typing{0%{opacity:0}15%,90%{opacity:1}100%{opacity:0}}")
    return "".join(out), css, y - 14


def hero(c, mobile):
    if mobile:
        w, m = 400, 24
        body, css, end = chat(c, m, 168, w - 2 * m, 17)
        h = round(end + 26)
        name = (f'<text x="{m-2}" y="70" font-size="45" font-weight="800" letter-spacing="-1.2" fill="{c["text"]}">Fernando Paiva</text>'
                f'<text x="{m}" y="104" font-size="17" fill="{c["muted"]}">Full stack developer.</text>'
                f'<text x="{m}" y="128" font-size="17" fill="{c["muted"]}">.NET, React, Flutter and data.</text>')
    else:
        w, m = 846, 44
        body, css, end = chat(c, 440, 38, w - 440 - 38, 17)
        h = round(end + 38)
        b = h - 44
        name = (f'<text x="{m-4}" y="106" font-size="78" font-weight="800" letter-spacing="-2.4" fill="{c["text"]}">Fernando</text>'
                f'<text x="{m-4}" y="180" font-size="78" font-weight="800" letter-spacing="-2.4" fill="{c["text"]}">Paiva</text>'
                f'<text x="{m}" y="{b-26}" font-size="18" fill="{c["muted"]}">Full stack developer.</text>'
                f'<text x="{m}" y="{b}" font-size="18" fill="{c["muted"]}">.NET, React, Flutter and data.</text>')
    alt = "Chat with Fernando Paiva. " + " ".join(("You: " if q == "you" else "Fernando: ") + " ".join(l) for q, l in CHAT)
    return svg(w, h, alt, css, f'<rect width="{w}" height="{h}" rx="20" fill="{c["bg"]}"/>{name}{body}')


def path(c, mobile):
    n, cycle = len(PATH), 7
    step = 78 if mobile else 164
    x0, y0 = (50, 48) if mobile else (95, 66)
    w, h = (400, y0 + step * (n - 1) + 48) if mobile else (846, 214)
    pos = [(x0, y0 + i * step) if mobile else (x0 + i * step, y0) for i in range(n)]
    axis = "Y" if mobile else "X"
    # outbound: 4 hops up to 60% of the cycle; return: WhatsApp -> API from 68% to 88%
    out = "".join(f"{i*14}%,{i*14+5}%{{transform:translate{axis}({i*step}px)}}" for i in range(n))
    css = f"@keyframes out{{{out}61%{{opacity:1}}62%,100%{{opacity:0;transform:translate{axis}({(n-1)*step}px)}}}}"
    css += f"@keyframes back{{0%,67%{{opacity:0;transform:none}}68%{{opacity:1;transform:none}}88%{{opacity:1;transform:translate{axis}({-(n-2)*step}px)}}89%,100%{{opacity:0;transform:translate{axis}({-(n-2)*step}px)}}}}"
    css += f".i{{animation:out {cycle}s ease-in-out infinite}}.v{{animation:back {cycle}s ease-in-out infinite}}"
    a, z = pos[0], pos[-1]
    s = f'<rect width="{w}" height="{h}" rx="20" fill="{c["bg"]}"/>'
    s += f'<path d="M{a[0]} {a[1]}L{z[0]} {z[1]}" stroke="{c["line"]}" stroke-width="3"/>'
    api = pos[1]
    if mobile:
        vx = 304
        s += f'<path d="M{vx-52} {z[1]}H{vx}V{api[1]}H{vx-52}" fill="none" stroke="{c["line"]}" stroke-width="2" stroke-dasharray="3 6" stroke-linecap="round"/>'
        my = (z[1] + api[1]) / 2
        s += "".join(f'<text x="{vx+12}" y="{my-9+i*18}" font-size="14" fill="{c["muted"]}">{t}</text>' for i, t in enumerate(["status", "webhook"]))
        back = (vx, z[1])
    else:
        vy = 156
        s += f'<path d="M{z[0]} 130V{vy}H{api[0]}V130" fill="none" stroke="{c["line"]}" stroke-width="2" stroke-dasharray="3 6" stroke-linecap="round"/>'
        s += f'<text x="{(z[0]+api[0])/2}" y="{vy+28}" font-size="15" text-anchor="middle" fill="{c["muted"]}">a webhook brings back the status: sent, delivered, read</text>'
        back = (z[0], vy)
    for (x, y), (t, d) in zip(pos, PATH):
        s += f'<circle cx="{x}" cy="{y}" r="13" fill="{c["bg"]}" stroke="{c["you"]}" stroke-width="4"/>'
        if mobile:
            s += (f'<text x="{x+32}" y="{y-1}" font-size="18" font-weight="700" fill="{c["text"]}">{t}</text>'
                  f'<text x="{x+32}" y="{y+19}" font-size="15" fill="{c["muted"]}">{d}</text>')
        else:
            s += (f'<text x="{x}" y="{y+37}" font-size="17" font-weight="700" text-anchor="middle" fill="{c["text"]}">{t}</text>'
                  f'<text x="{x}" y="{y+57}" font-size="14" text-anchor="middle" fill="{c["muted"]}">{d}</text>')
    s += f'<circle class="dot i" cx="{a[0]}" cy="{a[1]}" r="7" fill="{c["dot"]}"/>'
    s += f'<circle class="dot v" cx="{back[0]}" cy="{back[1]}" r="6" fill="{c["dot"]}" opacity="0"/>'
    alt = "Path of a message through Waply: " + ", ".join(f"{t} {d}" for t, d in PATH) + ". A webhook brings back the status."
    return svg(w, h, alt, css, s)


def card(c, name, lines, site):
    w, h = 270, 176
    s = f'<path d="M20 0H250a20 20 0 0 1 20 20V156a20 20 0 0 1-20 20H5a5 5 0 0 1-5-5V20A20 20 0 0 1 20 0Z" fill="{c["bg"]}"/>'
    s += f'<text x="20" y="44" font-size="28" font-weight="800" letter-spacing="-.8" fill="{c["text"]}">{name}</text>'
    for i, l in enumerate(lines):
        s += f'<text x="20" y="{74+i*22}" font-size="16" fill="{c["muted"]}">{l}</text>'
    s += f'<path d="M0 124H{w}" stroke="{c["line"]}" stroke-opacity=".6"/>'
    s += f'<text x="{w/2}" y="156" font-size="16" font-weight="600" text-anchor="middle" fill="{c["text"]}">Open {site}</text>'
    return svg(w, h, f"{name}: {' '.join(lines)} {site}", "", s)


OUT.mkdir(exist_ok=True)
for theme, c in THEMES.items():
    for name, f in (("chat", hero), ("path", path)):
        (OUT / f"{name}-{theme}.svg").write_text(f(c, False))
        (OUT / f"{name}-mobile-{theme}.svg").write_text(f(c, True))
    for slug, *resto in PRODUCTS:
        (OUT / f"{slug}-{theme}.svg").write_text(card(c, *resto))
