"""Show drawings on one page, light then dark, at the width of a GitHub README. Run in the folder that has out/."""
import base64, glob, os, sys
names = sys.argv[1:] or sorted({os.path.basename(f).rsplit('-', 1)[0] for f in glob.glob('out/*-light.svg')})
page = '<!doctype html><html lang="en"><meta charset="utf-8"><title>Diagram preview</title><style>body{margin:0;font:16px system-ui}section{padding:24px 20px}div{max-width:838px;margin:auto}img{width:100%;margin-bottom:28px}</style>'
for theme, back, ink in (('light', '#fff', '#1f2328'), ('dark', '#0d1117', '#f0f6fc')):
    page += f'<section style="background:{back};color:{ink}"><div>'
    for n in names:
        with open(f'out/{n}-{theme}.svg', 'rb') as f: page += f'<p>{n}</p><img alt="{n}, {theme}" src="data:image/svg+xml;base64,{base64.b64encode(f.read()).decode()}">'
    page += '</div></section>'
with open('preview.html', 'w') as f: f.write(page)
print(f'preview.html: {", ".join(names)}')
