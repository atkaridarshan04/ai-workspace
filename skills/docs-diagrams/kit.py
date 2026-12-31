"""Shared look for docs diagrams: writes one light and one dark SVG each, with dots that follow the arrows. Usage is in SKILL.md."""
import base64, os, re, html
D = os.path.dirname(os.path.abspath(__file__)); W = 1100; esc = html.escape
IGW = 'M-15 15V-1A15 15 0 0 1 15 -1V15H7V0A7 7 0 0 0 -7 0V15Z'
NAT = 'M-18 -12V12M-18 0H16M9 -7L16 0L9 7M-18 -12H-4M-18 12H-4'
L = dict(bg='#ffffff', ink='#1f2328', mut='#59636e', box='#f6f8fa', line='#c4ccd5', k='#818b98', b='#0969da', g='#1a7f37', p='#8250df', o='#bc4c00', r='#cf222e')
K = dict(bg='#0d1117', ink='#f0f6fc', mut='#9198a1', box='#151b23', line='#3d444d', k='#7d8590', b='#4493f8', g='#3fb950', p='#ab7df8', o='#f0883e', r='#ff7b72')


ENDPOINT = 'M-4 -16A16 16 0 1 1 -4 16M-20 0H6M-1 -7L6 0L-1 7'
CYL = 'M-15 -13V13C-15 20 15 20 15 13V-13M-15 -13C-15 -20 15 -20 15 -13C15 -6 -15 -6 -15 -13M-15 0C-15 7 15 7 15 0'
SHAPES = dict(igw=IGW, nat=NAT, endpoint=ENDPOINT, rds=CYL, efs='M-17 -14H-5L-1 -9H17V14H-17ZM-17 -2H17', lock='M-13 -3H13V16H-13ZM-8 -3V-9A8 8 0 0 1 8 -9V-3M0 4V9',
    disk='M-16 -14H16V14H-16ZM-16 5H16M8 10H11', envoy='M-18 0H-4L6 -12H17M-4 0H17M-4 0L6 12H17', cert='M-16 -15H16V9H4M-16 -15V9H-6M-9 -7H9M-9 0H1M-1 6A5 5 0 1 0 -1 16A5 5 0 1 0 -1 6M-5 15V21L-1 18L3 21V15',
    sync='M-15 -3A15 15 0 0 1 13 -8M15 -16V-7H6M15 3A15 15 0 0 1 -13 8M-15 16V7H-6', job='M-14 -17H14V17H-14ZM-7 -7L-3 -3L4 -10M-7 7H7', box3='M0 -18L16 -9V9L0 18L-16 9V-9ZM-16 -9L0 0L16 -9M0 0V18')
COLOR = dict(rds='#3b48cc', efs='#3f8624', lock='#dd344c', disk='#3f8624', envoy='#ac36b5', cert='#326ce5', sync='#326ce5', job='#326ce5', box3='#02a8ef')

SHAPES['list'] = 'M-14 -17H14V17H-14ZM-7 -8H7M-7 0H7M-7 8H2'; COLOR['list'] = '#57606a'
SHAPES.update(queue='M-18 -12H18V12H-18ZM-6 -12V12M6 -12V12', docs='M-14 -17H6L14 -9V17H-14ZM-7 -2H7M-7 7H7', hold='M-18 0A18 18 0 1 0 18 0A18 18 0 1 0 -18 0M-5 -7V7M5 -7V7', up='M-14 16V6M0 16V-4M14 16V-15M-15 -5L0 -17')
COLOR.update(queue='#bc4c00', docs='#57606a', hold='#326ce5', up='#326ce5')


def uri(n):
    b = open(f'{D}/icons/{n}', 'rb').read()
    return f"data:image/{'svg+xml' if n.endswith('svg') else 'png'};base64," + base64.b64encode(b).decode()


def person(x, y): return f'<g fill="#1f2328"><circle cx="{x}" cy="{y-13}" r="13"/><path d="M{x-25} {y+27}c0-34 50-34 50 0z"/></g>'
def mail(x, y): return f'<g fill="none" stroke="#cf222e" stroke-width="4" stroke-linejoin="round"><rect x="{x-27}" y="{y-19}" width="54" height="38" rx="4"/><path d="M{x-25} {y-15}L{x} {y+5}L{x+25} {y-15}"/></g>'
def net(x, y, d, s, c='#7b3ff2'): return f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" fill="{c}"/><g transform="translate({x} {y}) scale({s/60})" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></g>'


def length(d):
    x = y = t = 0
    for k, v in re.findall(r'([MHV])([-\d. ]+)', d):
        v = [float(q) for q in v.split()]
        if k == 'M': x, y = v
        elif k == 'H': t += abs(v[0] - x); x = v[0]
        else: t += abs(v[0] - y); y = v[0]
    return t


class Pic:
    def __init__(s, name, title, desc):
        s.name, s.title, s.desc = name, title, desc
        s.back = []; s.front = []; s.runs = []; s.uses = {}

    def num(s, x, y, n): return f'<circle class="n" cx="{x}" cy="{y}" r="15"/><text class="nt" x="{x}" y="{y+6}">{n}</text>'

    def node(s, x, y, icon, name='', sub='', n=None, z=80):
        o = f'<rect class="tile" x="{x-z/2}" y="{y-z/2}" width="{z}" height="{z}" rx="14"/>'; i = z * .72
        if icon == 'person': o += person(x, y)
        elif icon == 'mail': o += mail(x, y)
        elif icon in SHAPES: o += net(x, y, SHAPES[icon], i, COLOR.get(icon, '#7b3ff2'))
        else:
            k = s.uses.setdefault(icon, f'i{len(s.uses)}'); o += f'<use href="#{k}" x="{x-i/2}" y="{y-i/2}" width="{i}" height="{i}"/>'
        if name: o += f'<text class="b" x="{x}" y="{y+z/2+24}">{esc(name)}</text>'
        for j, l in enumerate(sub.split('|') if sub else []): o += f'<text class="s" x="{x}" y="{y+z/2+46+j*21}">{esc(l)}</text>'
        if n: o += s.num(x - z/2, y - z/2, n)
        s.front.append(o)

    def box(s, x, y, w, h, t='', c='m', fill=True):
        s.back.append(f'<rect class="box{"" if fill else " open"}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>' + (f'<text class="z {c}" x="{x+18}" y="{y+29}">{esc(t)}</text>' if t else ''))

    def line(s, d, c='k', dash=False, arrow=True):
        s.back.append(f'<path class="l l{c}{" dash" if dash else ""}" d="{d}"' + (f' marker-end="url(#{c})"' if arrow else '') + '/>')

    def text(s, x, y, t, c='a', anchor='middle'): s.front.append(f'<text class="{c}" x="{x}" y="{y}" style="text-anchor:{anchor}">{esc(t)}</text>')

    def steps(s, y, items, x2=560, gap=33):
        half = (len(items) + 1) // 2
        for i, t in enumerate(items):
            x, yy = (24, y + i*gap) if x2 is None or i < half else (x2, y + (i-half)*gap)
            s.front.append(s.num(x + 15, yy, i + 1) + f'<text class="m0" x="{x+42}" y="{yy+6}">{esc(t)}</text>')

    def run(s, *paths): s.runs.append(paths)  # dots: each run starts when the one before has arrived

    def save(s, H):
        t = .5; seq = []
        for r in s.runs:
            e = t + max(length(d) for _, d in r) / 170
            seq += [(c, d, t, t + length(d) / 170) for c, d in r]; t = e + .35
        loop = round(t + 1.2, 1)
        for th, c in (('light', L), ('dark', K)):
            css = f"text{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;fill:{c['ink']};text-anchor:middle}}.b{{font-size:20px;font-weight:600}}.s{{font-size:18px;fill:{c['mut']}}}.a{{font-size:18px;fill:{c['mut']}}}.c{{font-size:24px;font-weight:600}}.m0{{font-size:18.5px;text-anchor:start}}.h1{{font-size:27px;font-weight:600;text-anchor:start}}.z{{font-size:19px;font-weight:600;text-anchor:start}}.m{{fill:{c['mut']}}}.box{{fill:{c['box']};stroke:{c['line']};stroke-width:1.5}}.tile2{{fill:{c['bg']};stroke:{c['line']};stroke-width:1.5}}.cr{{stroke:{c['r']}}}.cg{{stroke:{c['g']}}}.co{{stroke-dasharray:6 5;fill:none}}.cb{{stroke:{c['b']}}}.cp{{stroke:{c['p']}}}.f1{{fill:{c['k']}}}.f2{{fill:{c['g']}}}.fb{{fill:{c['b']}}}.xb{{fill:{c['box']}}}.ring{{fill:{c['box']};stroke:{c['r']};stroke-width:2.5;stroke-dasharray:4 4}}.on{{font-size:19px;font-weight:700;fill:{c['bg']}}}.open{{fill:none}}.tile{{fill:#fff;stroke:{c['line']};stroke-width:1.5}}.n{{fill:{c['ink']}}}text.nt{{font-size:17px;font-weight:700;fill:{c['bg']}}}.l{{fill:none;stroke-width:3.5;stroke-linejoin:round}}.dash{{stroke-dasharray:8 6}}"
            css += ''.join(f".l{k}{{stroke:{c[k]}}}text.t{k}{{font-size:18px;font-weight:600;fill:{c[k]}}}" for k in 'bgpork') + '.lk{stroke-width:2.5}'
            dots = ''
            for i, (k, d, a, b) in enumerate(seq):
                a, b = a/loop*100, b/loop*100
                css += f"@keyframes d{i}{{0%,{a:.2f}%{{offset-distance:0%;opacity:0}}{a+.8:.2f}%{{opacity:1}}{b-.8:.2f}%{{opacity:1}}{b:.2f}%,100%{{offset-distance:100%;opacity:0}}}}"
                dots += f"<circle class=\"dot\" r=\"9\" fill=\"{c[k]}\" style=\"offset-path:path('{d}');animation-name:d{i}\"/>"
            css += f".dot{{opacity:0;stroke:{c['bg']};stroke-width:2.5}}@media (prefers-reduced-motion:no-preference){{.dot{{animation-duration:{loop}s;animation-timing-function:linear;animation-iteration-count:infinite}}}}"
            defs = ''.join(f'<marker id="{k}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="{5 if k == "k" else 4}" markerHeight="{5 if k == "k" else 4}" orient="auto"><path d="M0 0 10 5 0 10z" fill="{c[k]}"/></marker>' for k in 'bgpork')
            defs += ''.join(f'<symbol id="{k}" viewBox="0 0 64 64"><image href="{uri(n)}" width="64" height="64"/></symbol>' for n, k in s.uses.items())
            os.makedirs('out', exist_ok=True)
            open(f'out/{s.name}-{th}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d"><title id="t">{esc(s.title)}</title><desc id="d">{esc(s.desc)}</desc><style>{css}</style><defs>{defs}</defs><rect width="{W}" height="{H}" fill="{c["bg"]}"/><text class="h1" x="20" y="42">{esc(s.title)}</text>' + ''.join(s.back) + dots + ''.join(s.front) + '</svg>\n')
        print(s.name, H, f'{loop}s')


class P(Pic):
    def card(s, x, y, w, h, name, *sub, c='', n=None):
        o = f'<rect class="tile2 {c}" x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="8"/>'
        top = y - (len(sub) * 24) / 2 + 7
        o += f'<text class="b" x="{x}" y="{top}">{esc(name)}</text>' + ''.join(f'<text class="s" x="{x}" y="{top+26+i*23}">{esc(t)}</text>' for i, t in enumerate(sub))
        if n: o += s.num(x - w/2, y - h/2, n)
        s.front.append(o)


def block(p, x, y, w, c, t): p.front.append(f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="54" rx="7"/><text class="on" x="{x+w/2}" y="{y+34}">{t}</text>')
