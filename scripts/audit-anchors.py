import os, re, sys
sys.stdout = open(sys.stdout.fileno(), mode='w', encoding='utf-8', buffering=1)

ru_dir = 'src/content/blog-ru/saga'
en_dir = 'src/content/blog-en/saga'

results = []

for lang_dir, lang in [(ru_dir, 'ru'), (en_dir, 'en')]:
    for article in sorted(os.listdir(lang_dir)):
        md_path = os.path.join(lang_dir, article, 'index.md')
        if not os.path.exists(md_path):
            continue
        with open(md_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        h2s = re.findall(r'^## (.+)$', content, re.MULTILINE)
        
        lines = content.split('\n')
        first_h2_idx = None
        for i, line in enumerate(lines):
            if line.startswith('## '):
                first_h2_idx = i
                break
        
        intro_text = False
        if first_h2_idx is not None:
            fm_end = -1
            for i, line in enumerate(lines):
                if line.strip() == '---':
                    fm_end = i
            if fm_end >= 0 and first_h2_idx > fm_end + 2:
                between = lines[fm_end+1:first_h2_idx]
                non_empty = [l for l in between if l.strip()]
                if non_empty:
                    intro_text = True
        
        first_h2_text = h2s[0] if h2s else 'NO H2'
        has_intro_heading = any(h.lower() in ['введение', 'introduction', 'intro'] for h in h2s)
        
        results.append({
            'lang': lang,
            'article': article,
            'h2_count': len(h2s),
            'h2_list': h2s[:5],
            'has_intro_heading': has_intro_heading,
            'intro_text_before_h2': intro_text,
            'first_h2': first_h2_text
        })

print(f'Total articles: {len(results)}')
print()

type_b = []
type_c = []

for r in results:
    if r['intro_text_before_h2']:
        if r['has_intro_heading']:
            type_c.append(r)
        else:
            type_b.append(r)

print(f'Type B (intro text, no heading): {len(type_b)}')
for r in type_b:
    print(f'  {r["lang"]}/{r["article"]}: first_h2="{r["first_h2"]}"')

print()
print(f'Type C (has intro heading): {len(type_c)}')
for r in type_c:
    print(f'  {r["lang"]}/{r["article"]}: first_h2="{r["first_h2"]}"')

print()
clean = [r for r in results if not r['intro_text_before_h2']]
print(f'Clean (no intro text before h2): {len(clean)}')
for r in clean:
    print(f'  {r["lang"]}/{r["article"]}: first_h2="{r["first_h2"]}"')
