import glob, json, re, os, collections
os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')
tot = collections.Counter()
for f in sorted(glob.glob('sections/*.liquid')):
    s = open(f).read()
    m = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', s, re.S)
    if not m: print('NOSCHEMA', f); continue
    sch = json.loads(m.group(1))
    ids = [x['id'] for x in sch.get('settings', []) if 'id' in x]
    groups = collections.defaultdict(list)
    for i in ids:
        mm = re.match(r'^([a-z_]*?[a-z])_?(\d+)_(.+)$', i) or re.match(r'^([a-z]+)(\d+)_(.+)$', i)
        if mm: groups[mm.group(1)].append((int(mm.group(2)), mm.group(3)))
    out = []
    for g, items in groups.items():
        nums = sorted(set(n for n, _ in items)); fields = sorted(set(fn for _, fn in items))
        if len(nums) >= 2: out.append(f"{g}[{len(nums)}]:{','.join(fields)}")
    print(os.path.basename(f), '|', ' ; '.join(out))

