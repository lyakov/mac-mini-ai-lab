"""Generate Markdown manuals from numbered chapters using Python 3.9+."""
from pathlib import Path
import re, sys
root = Path(__file__).resolve().parents[1]
out = root/'manuals'
out.mkdir(exist_ok=True)
plans = {
'Build Guide': ([*range(11),13], 'For a new build start at section 1. For the lab’s next session follow docs/handoffs/2026-12-22.md for Phase 4 before section 6. Stop before erasing if the device identity is unclear.'),
'User Manual': ([0,8,9,10,11,12,13,14], 'For daily use, start with section 13, then use section 8 to start the engine and 13A to open the interface. Setup and installation are in the Build Guide.'),
'Administrator Manual': ([0,2,4,5,6,7,8,9,13,14], 'Start with section 13 for operations and section 5 for backups. Sections 2 and 4 cover initial setup. Never repeat the erase procedure during routine maintenance. See the Build Guide for MLX installation in section 10A.')}
parts = {}
for i in range(15):
    path, = (root/'docs').glob(f'{i:02d}-*.md')
    body = path.read_text(encoding='utf8').strip()
    if not body.startswith('## '+(str(i)+'.' if i else 'Overview')) or body.count('~~~')%2:
        raise ValueError(path)
    parts[i] = body
if set(parts) != set().union(*(set(p[0]) for p in plans.values())):
    raise ValueError('Unassigned chapter')
for title,(ids,intro) in plans.items():
    toc = []
    for i in ids:
        heading = parts[i].splitlines()[0][3:]
        anchor = re.sub(r'[^\w -]', '', heading.lower()).replace(' ','-')
        toc.append(f'- [{heading}](#{anchor})')
    result = '\n\n'.join(['# Mac Mini AI Lab | '+title,intro,'Generated from numbered chapters in docs/. Section numbers are shared across manuals.','## Contents','\n'.join(toc)]+[parts[i] for i in ids])+'\n'
    dest = out/(title.replace(' ','-')+'.md')
    if '--check' in sys.argv:
        if dest.read_text(encoding='utf8') != result:
            raise SystemExit(f'Stale manual: {dest}')
    else:
        dest.write_text(result,encoding='utf8')
    print(dest.name, len(ids), 'chapters')
