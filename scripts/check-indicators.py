import os, re

base = r'D:\Projects\Github-crypto\felag\src\content'
indicators = ['bollinger-bands', 'mfi-money-flow-index', 'roc-rate-of-change', 'rsi-indicator', 'vortex-oscillator']

for lang in ['blog-ru', 'blog-en']:
    print(f'=== {lang} ===')
    for ind in indicators:
        fpath = os.path.join(base, lang, 'saga', ind, 'index.md')
        if os.path.exists(fpath):
            with open(fpath, 'r', encoding='utf-8') as f:
                content = f.read()
            m = re.search(r'^---\n(.*?)\n---', content, re.DOTALL)
            if m:
                fm = m.group(1)
                title = re.search(r'^title:\s*(.*)', fm, re.M)
                draft = re.search(r'^draft:\s*(.*)', fm, re.M)
                cat = re.search(r'^category:\s*(.*)', fm, re.M)
                pub = re.search(r'^pubDate:\s*(.*)', fm, re.M)
                print(f'  {ind}:')
                print(f'    title: {title.group(1).strip() if title else "?"}')
                print(f'    draft: {draft.group(1).strip() if draft else "?"}')
                print(f'    category: {cat.group(1).strip() if cat else "?"}')
                print(f'    pubDate: {pub.group(1).strip() if pub else "?"}')
            else:
                print(f'  {ind}: NO FRONTMATTER')
        else:
            print(f'  {ind}: NOT FOUND')
    print()
