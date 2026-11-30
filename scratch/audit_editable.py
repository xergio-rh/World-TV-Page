import glob, json, re, os
os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')
for f in sorted(glob.glob('sections/*.liquid')):
    s = open(f).read()
    m = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', s, re.S)
    sch = None
    err = ''
    if m:
        try: sch = json.loads(m.group(1))
        except Exception as e: err = 'BADJSON'
    types = {}
    nb = 0
    if sch:
        for x in sch.get('settings', []): types[x['type']] = types.get(x['type'], 0) + 1
        nb = len(sch.get('blocks', []))
    body = s[:m.start()] if m else s
    settings_refs = len(re.findall(r'section\.settings\.', body))
    block_refs = len(re.findall(r'block\.settings\.', body))
    # visible hardcoded text lines (rough): text between > <
    texts = [t.strip() for t in re.findall(r'>([^<>{}]{3,})<', body) if re.search(r'[A-Za-zÁ-ú]{3}', t)]
    print(f"{f:45s} {len(s):6d}B schema={'Y' if sch else 'N'}{err} nsettings={sum(types.values()):3d} blocks={nb} refs={settings_refs}/{block_refs} hardtext={len(texts)} colors={types.get('color',0)} img={types.get('image_picker',0)}")

