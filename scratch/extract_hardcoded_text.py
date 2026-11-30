import glob, json, re, os, sys, html
os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')
APPLY = '--apply' in sys.argv
SCHEMA_RE = re.compile(r'({%-?\s*schema\s*-?%})(.*?)({%-?\s*endschema\s*-?%})', re.S)
MASK = [re.compile(p, re.S | re.I) for p in (
    r'<script\b.*?</script>', r'<style\b.*?</style>', r'{%-?\s*style\s*-?%}.*?{%-?\s*endstyle\s*-?%}',
    r'<svg\b.*?</svg>', r'<noscript\b.*?</noscript>', r'<textarea\b.*?</textarea>', r'<!--.*?-->',
    r'{%-?\s*(?:javascript|stylesheet)\s*-?%}.*?{%-?\s*end(?:javascript|stylesheet)\s*-?%}',
    r'{%.*?%}', r'{{.*?}}')]
TEXT_RE = re.compile(r'>([^<>]*)<')
total = 0
for f in sorted(glob.glob('sections/*.liquid')):
    s = open(f, encoding='utf-8').read()
    m = SCHEMA_RE.search(s)
    if not m: continue
    body = s[:m.start()]
    schema = json.loads(m.group(2))
    ids = {x.get('id') for x in schema.get('settings', [])}
    # mask protected regions with same-length placeholders so indices stay valid
    masked = body
    for r in MASK:
        masked = r.sub(lambda mm: '\x00' * len(mm.group(0)) if '<' not in mm.group(0) or r.pattern.startswith(('<script', '<style', '<svg', '<noscript', '<textarea', '<!--')) or True else mm.group(0), masked)
    # Liquid tags/outputs masked entirely would also hide text between them; fine (text with liquid is skipped)
    found = []
    for tm in TEXT_RE.finditer(masked):
        raw = tm.group(1)
        if '\x00' in raw: continue
        txt = raw.strip()
        if len(re.findall(r'[A-Za-zÁ-úñÑ]', txt)) < 2: continue
        # skip things inside <head>-like tags handled by mask; skip CSS-ish/JS-ish
        if re.search(r'[{};]', txt) and not re.search(r'[a-zA-Z]{3,}\s+[a-zA-Z]{3,}', txt): continue
        found.append((tm.start(1), tm.end(1), raw, txt))
    if not found: continue
    total += len(found)
    existing = len(schema.get('settings', []))
    print(f'{f}: {len(found)} hardcoded texts (settings now {existing})')
    if not APPLY: continue
    if existing + len(found) > 120:
        print('   SKIPPED: too many settings'); continue
    new_settings = []
    out = body
    for idx, (a, b, raw, txt) in sorted(enumerate(found, 1), key=lambda x: -x[1][0]):
        sid = f'txt_{idx}'
        while sid in ids: sid += '_x'
        lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
        out = out[:a] + lead + '{% if section.settings.' + sid + ' != blank %}{{ section.settings.' + sid + ' }}{% endif %}' + trail + out[b:]
        stype = 'textarea' if len(txt) > 70 or '\n' in txt else 'text'
        new_settings.append((idx, {'type': stype, 'id': sid, 'label': 'Texto: ' + (txt[:45] + '…' if len(txt) > 45 else txt), 'default': html.unescape(txt) if '&' in txt and False else txt}))
    new_settings.sort(key=lambda x: x[0])
    # insert before universal style header so they stay with content
    st = schema['settings']
    pos = next((i for i, x in enumerate(st) if x.get('id') == 'wtv_hide'), len(st))
    if pos > 0 and st[pos - 1]['type'] == 'header': pos -= 1
    add = [{'type': 'header', 'content': 'Otros textos de la sección'}] + [x[1] for x in new_settings]
    schema['settings'] = st[:pos] + add + st[pos:]
    open(f, 'w', encoding='utf-8').write(out + m.group(1) + '\n' + json.dumps(schema, ensure_ascii=False, indent=2) + '\n' + m.group(3) + s[m.end():])
print('TOTAL', total)
