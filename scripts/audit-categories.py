import os, re
from pathlib import Path

base = Path(r'D:\Projects\Github-crypto\felag\src\content')
categories = {}

for lang in ['blog-ru', 'blog-en']:
    lang_path = base / lang
    if not lang_path.exists():
        continue
    for md in lang_path.rglob('index.md'):
        try:
            text = md.read_text('utf-8')
        except:
            continue
        cat = None
        draft = True
        title = ''
        for line in text.split('\n'):
            if line.startswith('category:'):
                cat = line.split(':',1)[1].strip().strip("'").strip('[]')
            if line.startswith('categories:'):
                m = re.search(r'\[(.+?)\]', line)
                if m:
                    cat = m.group(1).strip().strip("'")
            if line.startswith('draft:'):
                draft = line.split(':',1)[1].strip().lower() == 'true'
            if line.startswith('title:'):
                title = line.split(':',1)[1].strip().strip('"')
                break
        
        if cat:
            key = f'{lang}/{cat}'
            if key not in categories:
                categories[key] = {'total': 0, 'published': 0, 'draft': 0, 'titles': []}
            categories[key]['total'] += 1
            if draft:
                categories[key]['draft'] += 1
            else:
                categories[key]['published'] += 1
            categories[key]['titles'].append(f'{title} ({lang})')

for k in sorted(categories):
    v = categories[k]
    print(f'{k}: total={v["total"]} published={v["published"]} draft={v["draft"]}')
    for t in v['titles'][:3]:
        print(f'  - {t}')
    if len(v['titles']) > 3:
        print(f'  ... и ещё {len(v["titles"])-3}')
