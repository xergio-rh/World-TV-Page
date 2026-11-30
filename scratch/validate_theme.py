import glob, json, re, os, collections
os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')
SCHEMA_RE = re.compile(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema\s*-?%}', re.S)
OPEN = ('if', 'unless', 'case', 'for', 'capture', 'form', 'style', 'raw', 'comment', 'paginate', 'schema')
tok = re.compile(r'{%-?\s*(\w+)')
errs = []
schemas = {}
for f in sorted(glob.glob('sections/*.liquid')):
    s = open(f, encoding='utf-8').read()
    n = os.path.basename(f)[:-7]
    m = SCHEMA_RE.search(s)
    if not m: continue
    try: sch = json.loads(m.group(1))
    except Exception as e: errs.append(f'{f}: bad schema json {e}'); continue
    schemas[n] = sch
    body = s[:m.start()]
    stack = []
    for t in tok.finditer(body):
        w = t.group(1)
        if w in OPEN: stack.append(w)
        elif w.startswith('end') and w[3:] in OPEN:
            if not stack or stack[-1] != w[3:]: errs.append(f'{f}: unbalanced {w} (stack {stack[-3:]})'); break
            stack.pop()
    else:
        if stack: errs.append(f'{f}: unclosed {stack}')
    ids = [x.get('id') for x in sch.get('settings', []) if x.get('id')]
    if len(ids) != len(set(ids)): errs.append(f'{f}: duplicate setting ids {[i for i,c in collections.Counter(ids).items() if c>1]}')
    for r in set(re.findall(r'section\.settings\.([a-zA-Z0-9_]+)', body)):
        if r not in ids: errs.append(f'{f}: section.settings.{r} not in schema')
    for b in sch.get('blocks', []):
        bids = [x.get('id') for x in b.get('settings', []) if x.get('id')]
        if len(bids) != len(set(bids)): errs.append(f'{f}: dup block ids')
    allb = set()
    for b in sch.get('blocks', []): allb |= {x.get('id') for x in b['settings'] if x.get('id')}
    for r in set(re.findall(r'block\.settings\.([a-zA-Z0-9_]+)', body)):
        if r not in allb: errs.append(f'{f}: block.settings.{r} not in block schema')
    if len(sch.get('settings', [])) > 0 and sch.get('blocks') and 'max_blocks' not in sch: errs.append(f'{f}: no max_blocks')
for tf in sorted(glob.glob('templates/*.json')):
    try: d = json.load(open(tf, encoding='utf-8'))
    except Exception as e: errs.append(f'{tf}: bad json {e}'); continue
    for sid, sec in d.get('sections', {}).items():
        sch = schemas.get(sec.get('type'))
        if sch is None:
            errs.append(f'{tf}: unknown section type {sec.get("type")}'); continue
        ids = {x.get('id') for x in sch.get('settings', [])}
        for k in sec.get('settings', {}):
            if k not in ids: errs.append(f'{tf}:{sid}: stale setting {k}')
        btypes = {b['type'] for b in sch.get('blocks', [])}
        for bid, b in sec.get('blocks', {}).items():
            if b['type'] not in btypes: errs.append(f'{tf}:{sid}: bad block type {b["type"]}')
        if set(sec.get('block_order', [])) != set(sec.get('blocks', {})): errs.append(f'{tf}:{sid}: block_order mismatch')
print('\n'.join(errs) or 'ALL OK'); print(len(errs), 'issues;', len(schemas), 'sections')

