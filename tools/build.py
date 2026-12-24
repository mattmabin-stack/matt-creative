"""Build the static site in docs/ from the canvas pages in project/."""
import re, shutil, pathlib, json
root = pathlib.Path(__file__).resolve().parent.parent
src, out = root / 'project', root / 'docs'
if out.exists(): shutil.rmtree(out)
(out / 'assets').mkdir(parents=True)
assets = {p.stem: p.name for p in (root / 'assets').iterdir()}
names = {'Main.dc.html': 'index.html'}
for p in src.glob('*.dc.html'):
    names.setdefault(p.name, p.name.replace('.dc.html', '.html').lower())
used = set()
def blob(m):
    i = m.group(1); used.add(i); return 'assets/' + assets[i]
for p in sorted(src.glob('*.dc.html')):
    t = p.read_text()
    title = re.search(r'<title>(.*?)</title>', t, re.S).group(1)
    xdc = re.search(r'<x-dc>(.*)</x-dc>', t, re.S).group(1)
    helm = re.search(r'<helmet>(.*?)</helmet>', xdc, re.S)
    head = helm.group(1).strip() if helm else ''
    body = xdc.replace(helm.group(0), '') if helm else xdc
    script = re.search(r'<script type="text/x-dc".*?</script>', t, re.S).group(0)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{head}
</head>
<body>
<div id="dc-root"></div>
<template id="dc-template">{body.strip()}</template>
{script}
<script src="dc-lite.js"></script>
</body>
</html>
'''
    html = re.sub(r'/_blob/([0-9a-f]{32})', blob, html)
    for a, b in names.items():
        html = html.replace(a, b)
    (out / names[p.name]).write_text(html)
for i in used: shutil.copy(root / 'assets' / assets[i], out / 'assets' / assets[i])
shutil.copy(root / 'tools' / 'dc-lite.js', out / 'dc-lite.js')
(out / '.nojekyll').write_text('')
shutil.copytree(root / 'home-2027', out / '2027')
print('pages:', sorted(names.values()), 'assets:', len(used))
