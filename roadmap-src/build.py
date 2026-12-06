# Builds site/index.html and site/data/roadmap.json from the roadmap source.
# Run from the project folder:  python3 roadmap-src/build.py
import json, os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
ns = {}
exec(open(os.path.join(here, 'data.py'), encoding='utf-8').read(), ns)
WEEKS = ns['WEEKS']
d = {w: [l.split('|') for l in t.strip().split('\n')] for w, t in WEEKS.items()}
js = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
src = open(os.path.join(here, 'src.html'), encoding='utf-8').read()
squad = open(os.path.join(here, 'squad.js'), encoding='utf-8').read()
html = src.replace('/*__DATA__*/', js).replace('/*__SQUAD__*/', squad)
os.makedirs(os.path.join(root, 'site', 'data'), exist_ok=True)
open(os.path.join(root, 'site', 'index.html'), 'w', encoding='utf-8').write(html)
rm = [[r[0], r[1], r[2], int(w)] for w, rows in d.items() for r in rows]
json.dump(rm, open(os.path.join(root, 'site', 'data', 'roadmap.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('built site/index.html and site/data/roadmap.json:', len(rm), 'problems')
