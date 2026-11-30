"""Upgrade all Shopify sections:
 1. Repeated numbered settings (b1_title, faq2_q ...) -> real BLOCKS (add / delete / reorder in editor)
 2. Universal style settings on every section (bg, text colour, heading colour, padding, hide, custom CSS)
 3. Per-block background / text colour
 4. Migrates the JSON templates (settings -> blocks) so the current content is preserved.
Run from repo root:  python3 scratch/make_blocks_and_styles.py
"""
import glob, json, re, os, collections, sys

ROOT = '/home/camper/Escritorio/World-TV-Page/shopify-theme'
os.chdir(ROOT)

SKIP_BLOCKS = re.compile(r'(pricing|sticky-bar|hero-banner|outlet-banner|cs-table|relax-vision|kits-combos)')
SCHEMA_RE = re.compile(r'({%-?\s*schema\s*-?%})(.*?)({%-?\s*endschema\s*-?%})', re.S)
TAG_RE = re.compile(r'{%-?\s*(if|unless|case|for|endif|endunless|endcase|endfor)\b[^%]*?-?%}')
GROUP_RES = [re.compile(r'^([a-z_]*?[a-z])_?(\d+)_(.+)$'), re.compile(r'^([a-z]+)(\d+)_(.+)$')]

def parse_group(i):
    for r in GROUP_RES:
        m = r.match(i)
        if m: return m.group(1), int(m.group(2)), m.group(3)
    return None

def find_chunk_end(body, start):
    """start = index of an opening if tag. Return end index (after matching endif)."""
    depth = 0
    for m in TAG_RE.finditer(body, start):
        kind = m.group(1)
        if kind in ('if', 'unless', 'case', 'for'): depth += 1
        else:
            depth -= 1
            if depth == 0: return m.end()
    return None

def only_n(chunk, g, n):
    refs = set(re.findall(r'section\.settings\.([a-z0-9_]+)', chunk))
    if not refs: return False
    for r in refs:
        pg = parse_group(r)
        if not pg or pg[:2] != (g, n): return False
    return True

def locate_if(body, g, n):
    pat = re.compile(r'{%%-?\s*if\s+section\.settings\.%s_?%s_[a-z0-9_]+[^%%]*?-?%%}' % (re.escape(g), n))
    for cand in pat.finditer(body):
        end = find_chunk_end(body, cand.start())
        if end and only_n(body[cand.start():end], g, n):
            return (cand.start(), end)
    return None

def locate_element(body, g, n):
    refpat = re.compile(r'section\.settings\.%s_?%s_[a-z0-9_]+' % (re.escape(g), n))
    refs = list(refpat.finditer(body))
    if not refs: return None
    first, last = refs[0].start(), refs[-1].end()
    best = None
    for om in re.finditer(r'<([a-zA-Z][a-zA-Z0-9]*)\b[^>]*>', body[:first]):
        tag = om.group(1)
        if tag in ('br', 'img', 'input', 'path', 'hr', 'source', 'link', 'meta', 'circle', 'polyline'): continue
        depth = 0; end = None
        for tm in re.finditer(r'<(/?)%s\b[^>]*?(/?)>' % tag, body[om.start():]):
            if tm.group(2) == '/': continue
            depth += -1 if tm.group(1) else 1
            if depth == 0: end = om.start() + tm.end(); break
        if end and end >= last and only_n(body[om.start():end], g, n):
            if best is None or om.start() < best[0]: best = (om.start(), end)
    return best

LABEL_CLEAN = re.compile(r'\s*\d+\s*$')
report = collections.defaultdict(list)
converted = {}   # section type -> list of (group, [(N, fields)] , {field: default})

def convert_section(path, content):
    name = os.path.basename(path)[:-7]
    m = SCHEMA_RE.search(content)
    schema = json.loads(m.group(2))
    body = content[:m.start()]
    tail = content[m.end():]
    if name in ('header','footer') or SKIP_BLOCKS.search(name) or schema.get('blocks'):
        return content, schema, []
    settings = schema.get('settings', [])
    groups = collections.defaultdict(lambda: collections.defaultdict(list))
    for s in settings:
        if 'id' not in s: continue
        g = parse_group(s['id'])
        if g and not g[0].startswith(('perk', 'p', 'pkg')) or (g and g[0] in ('p',) and False):
            groups[g[0]][g[1]].append(g[2])
    done = []
    for g, nums in groups.items():
        if len(nums) < 2: continue
        ns = sorted(nums)
        fields = nums[ns[0]]
        # locate chunks
        chunks = None
        for mode in ('if', 'element'):
            cand_chunks = []
            for n in ns:
                mm = locate_if(body, g, n) if mode == 'if' else locate_element(body, g, n)
                if not mm: cand_chunks = None; break
                cand_chunks.append((n, mm))
            if not cand_chunks: continue
            rest = body
            for n, (a, b) in sorted(cand_chunks, key=lambda x: -x[1][0]):
                rest = rest[:a] + rest[b:]
            if re.search(r'section\.settings\.%s_?\d+_' % re.escape(g), rest): continue
            chunks = cand_chunks; break
        if not chunks:
            report['unmatched'].append(f'{name}:{g}')
            continue
        n0, (a0, b0) = chunks[0]
        first = body[a0:b0]
        HOLE = re.compile(r'(<svg\b.*?</svg>)|(\bclass="([^"]*)")|\'([^\']+\.(?:png|jpg|jpeg|webp|svg|gif))\'\s*\|\s*asset_url', re.S)
        def hole_list(txt):
            out = []
            for hm in HOLE.finditer(txt):
                if hm.group(1): out.append(('svg', hm.group(1), hm.span()))
                elif hm.group(2): out.append(('cls', hm.group(3), hm.span(3)))
                else: out.append(('img', hm.group(4), hm.span(4)))
            return out
        hl = [hole_list(body[a:b]) for n, (a, b) in chunks]
        okk = {k for k in ('svg', 'cls', 'img') if len({sum(1 for h in x if h[0] == k) for x in hl}) == 1}
        hl = [[h for h in x if h[0] in okk] for x in hl]
        extra_vals = {n: {} for n in ns}
        extra_settings = []
        if all(len(x) == len(hl[0]) and [h[0] for h in x] == [h[0] for h in hl[0]] for x in hl):
            counters = {'svg': 0, 'cls': 0, 'img': 0}
            edits = []
            for i, h0 in enumerate(hl[0]):
                vals = [x[i][1] for x in hl]
                if len(set(vals)) == 1: continue
                kind = h0[0]
                if kind == 'cls' and ('{' in h0[1] or "'" in h0[1] or any('{' in v or "'" in v for v in vals)): continue
                counters[kind] += 1
                sid = {'svg': 'icon_svg', 'cls': 'estilo_clase', 'img': 'archivo_imagen'}[kind] + ('' if counters[kind] == 1 else '_%d' % counters[kind])
                for (n, _), v in zip(chunks, vals): extra_vals[n][sid] = v
                label = {'svg': 'Ícono (código SVG, avanzado)', 'cls': 'Variante de estilo (clase CSS, avanzado)', 'img': 'Imagen por defecto del tema (nombre de archivo, avanzado)'}[kind]
                extra_settings.append({'type': 'html' if kind == 'svg' else 'text', 'id': sid, 'label': label})
                edits.append((kind, sid, h0))
            for kind, sid, h0 in sorted(edits, key=lambda e: -e[2][2][0]):
                a_, b_ = h0[2]
                if kind == 'svg':
                    rep = '{%% if block.settings.%s != blank %%}{{ block.settings.%s }}{%% else %%}%s{%% endif %%}' % (sid, sid, h0[1])
                elif kind == 'cls':
                    rep = '{{ block.settings.%s | default: \'%s\' }}' % (sid, h0[1])
                else:
                    # replace whole "'file' | asset_url" expression
                    a_ = a_ - 1; b_ = first.index('asset_url', b_) + len('asset_url')
                    rep = '{{ block.settings.%s | default: \'%s\' | asset_url }}' % (sid, h0[1])
                    # drop the surrounding {{ }} already present
                    pre = first[:a_].rstrip(); 
                    assert pre.endswith('{{'), pre[-20:]
                    a_ = len(pre) - 2; b_ = first.index('}}', b_) + 2
                first = first[:a_] + rep + first[b_:]
        else:
            report['holes_mismatch'].append(f'{name}:{g}')
        # rewrite template chunk
        t = re.sub(r'section\.settings\.%s_?%d_([a-z0-9_]+)' % (re.escape(g), n0), r'block.settings.\1', first)
        # replace hardcoded index numbers in number badges
        if 'class="cs-faq-item active"' in t: t = t.replace('class="cs-faq-item active"', 'class="cs-faq-item{% if forloop.first %} active{% endif %}"')
        t = re.sub(r'(class="[^"]*(?:num|step-n|number|index)[^"]*">\s*)%d(\s*<)' % n0, r'\g<1>{{ forloop.index }}\g<2>', t)
        # inject shopify_attributes + style into first opening element tag
        mt = re.search(r'<([a-zA-Z][a-zA-Z0-9]*)\b([^>]*)>', t)
        if not mt: report['notag'].append(f'{name}:{g}'); continue
        attrs = mt.group(2)
        add = ' {{ block.shopify_attributes }}'
        has_style = 'style=' in attrs
        stylebits = ("{% if block.settings.wtv_bg != blank %}background:{{ block.settings.wtv_bg }} !important;{% endif %}"
                     "{% if block.settings.wtv_color != blank %}color:{{ block.settings.wtv_color }} !important;{% endif %}")
        if not has_style:
            add += ' {% if block.settings.wtv_bg != blank or block.settings.wtv_color != blank %}style="' + stylebits + '"{% endif %}'
        new_open = '<%s%s%s>' % (mt.group(1), attrs, add) if not attrs.endswith('/') else mt.group(0)
        t = t[:mt.start()] + new_open + t[mt.end():]
        loop = ("{%- for block in section.blocks -%}\n{%- if block.type == 'item_" + g + "' -%}\n" + t +
                "\n{%- endif -%}\n{%- endfor -%}")
        # apply: remove other chunks (from the back), replace first
        new_body = body
        for n, (a, b) in sorted(chunks, key=lambda x: -x[1][0]):
            if n == n0: new_body = new_body[:a] + loop + new_body[b:]
            else: new_body = new_body[:a] + new_body[b:]
        body = new_body
        # schema: build block definition
        defaults = {}
        for s in settings:
            pg = parse_group(s.get('id', ''))
            if pg and pg[0] == g:
                defaults[(pg[1], pg[2])] = s.get('default', '')
        block_settings = []
        for s in settings:
            pg = parse_group(s.get('id', ''))
            if pg and pg[0] == g and pg[1] == n0:
                ns_ = dict(s); ns_['id'] = pg[2]
                ns_['label'] = LABEL_CLEAN.sub('', ns_.get('label', pg[2])).replace(' %d ' % n0, ' ')
                ns_.pop('default', None) if ns_['type'] in ('image_picker',) else None
                block_settings.append(ns_)
        block_settings += extra_settings
        block_settings += [
            {'type': 'color', 'id': 'wtv_bg', 'label': 'Color de fondo de este cuadro'},
            {'type': 'color', 'id': 'wtv_color', 'label': 'Color de texto de este cuadro'},
        ]
        bname = {'b': 'Beneficio', 'faq': 'Pregunta', 'ing': 'Ingrediente', 'r': 'Reseña', 'step': 'Paso', 't': 'Garantía',
                 'trust': 'Garantía', 'cred': 'Garantía', 'card': 'Cuadro', 'gift': 'Regalo', 'time': 'Momento',
                 'nav': 'Enlace', 'link': 'Enlace', 'm': 'Item', 'col': 'Columna', 'g': 'Regalo', 'kit': 'Kit', 'slide': 'Slide'}.get(g, 'Item')
        schema.setdefault('blocks', []).append({'type': 'item_' + g, 'name': bname, 'settings': block_settings})
        # (we use block.type independent loop; if many groups, filter by type)
        done.append((g, ns, defaults, fields, extra_vals))
    if len(done) > 1:
        # multiple groups in same section -> filter loops by type
        for g, ns, defaults, fields, extra_vals in done:
            body = body.replace('{%- for block in section.blocks -%}\n', '{%- for block in section.blocks -%}\n', 1)
        report['multigroup'].append(name + ':' + ','.join(d[0] for d in done))
    if done:
        removed = set()
        for g, ns, defaults, fields, extra_vals in done:
            for n in ns:
                for f in defaults and [k[1] for k in defaults if k[0] == n]:
                    removed.add(f'{g}{n}_{f}'); removed.add(f'{g}_{n}_{f}')
        # drop settings + orphan headers
        out = []
        items = settings
        for idx, s in enumerate(items):
            if s.get('id') in removed: continue
            if s['type'] == 'header':
                j = idx + 1; nxt = []
                while j < len(items) and items[j]['type'] != 'header':
                    nxt.append(items[j]); j += 1
                nxt = [x for x in nxt if x.get('id')]
                if nxt and all(x['id'] in removed for x in nxt): continue
            out.append(s)
        schema['settings'] = out
        schema['max_blocks'] = 24
    return body + m.group(1) + '\n' + json.dumps(schema, ensure_ascii=False, indent=2) + '\n' + m.group(3) + tail, schema, done

UNIVERSAL = [
    {'type': 'header', 'content': 'Estilo de la sección (colores y espacios)'},
    {'type': 'checkbox', 'id': 'wtv_hide', 'label': 'Ocultar esta sección', 'default': False},
    {'type': 'color', 'id': 'wtv_bg', 'label': 'Color de fondo de la sección'},
    {'type': 'color', 'id': 'wtv_heading', 'label': 'Color de títulos'},
    {'type': 'color', 'id': 'wtv_text', 'label': 'Color de textos'},
    {'type': 'range', 'id': 'wtv_pad_top', 'label': 'Espacio superior extra (px)', 'min': 0, 'max': 200, 'step': 4, 'default': 0},
    {'type': 'range', 'id': 'wtv_pad_bottom', 'label': 'Espacio inferior extra (px)', 'min': 0, 'max': 200, 'step': 4, 'default': 0},
    {'type': 'textarea', 'id': 'wtv_custom_css', 'label': 'CSS personalizado (avanzado, opcional)'},
]
STYLE = """
{%- style -%}
  {% if section.settings.wtv_hide %}#shopify-section-{{ section.id }} { display: none !important; }{% endif %}
  {% if section.settings.wtv_bg != blank %}#shopify-section-{{ section.id }}, #shopify-section-{{ section.id }} > :first-child { background: {{ section.settings.wtv_bg }} !important; }{% endif %}
  {% if section.settings.wtv_heading != blank %}#shopify-section-{{ section.id }} h1, #shopify-section-{{ section.id }} h2, #shopify-section-{{ section.id }} h3, #shopify-section-{{ section.id }} h4 { color: {{ section.settings.wtv_heading }} !important; }{% endif %}
  {% if section.settings.wtv_text != blank %}#shopify-section-{{ section.id }} p, #shopify-section-{{ section.id }} li, #shopify-section-{{ section.id }} summary { color: {{ section.settings.wtv_text }} !important; }{% endif %}
  {% if section.settings.wtv_pad_top > 0 %}#shopify-section-{{ section.id }} > :first-child { padding-top: calc(var(--wtv-pt, 0px) + {{ section.settings.wtv_pad_top }}px) !important; }{% endif %}
  {% if section.settings.wtv_pad_bottom > 0 %}#shopify-section-{{ section.id }} > :first-child { padding-bottom: {{ section.settings.wtv_pad_bottom }}px !important; }{% endif %}
  {{ section.settings.wtv_custom_css }}
{%- endstyle -%}
"""

def add_universal(content, schema_ids_exist=None):
    m = SCHEMA_RE.search(content)
    schema = json.loads(m.group(2))
    ids = {s.get('id') for s in schema.get('settings', [])}
    body = content[:m.start()]
    if 'wtv_hide' in ids:
        return content
    schema.setdefault('settings', [])
    schema['settings'] += UNIVERSAL
    if 'wtv_pad_top' not in body:
        body = body.rstrip('\n') + '\n' + STYLE
    return body + m.group(1) + '\n' + json.dumps(schema, ensure_ascii=False, indent=2) + '\n' + m.group(3) + content[m.end():]

def main():
    for f in sorted(glob.glob('sections/*.liquid')):
        c = open(f, encoding='utf-8').read()
        if not SCHEMA_RE.search(c):
            report['noschema'].append(f); continue
        c2, schema, done = convert_section(f, c)
        if done:
            converted[os.path.basename(f)[:-7]] = done
        c2 = add_universal(c2)
        open(f, 'w', encoding='utf-8').write(c2)

    # fix multi-group sections: loops must filter by block type
    # (handled by wrapping each loop in a type check)
    # migrate templates
    for tf in glob.glob('templates/*.json'):
        data = json.load(open(tf, encoding='utf-8'))
        changed = False
        for sid, sec in data.get('sections', {}).items():
            done = converted.get(sec.get('type'))
            if not done: continue
            st = sec.setdefault('settings', {})
            blocks = sec.setdefault('blocks', {})
            order = sec.setdefault('block_order', [])
            for g, ns, defaults, fields, extra_vals in done:
                for n in ns:
                    vals = {}
                    for (nn, fld), dflt in defaults.items():
                        if nn != n: continue
                        v = st.pop(f'{g}{n}_{fld}', None)
                        v2 = st.pop(f'{g}_{n}_{fld}', None)
                        if v is None: v = v2
                        if v is None: v = dflt
                        if v not in (None, ''): vals[fld] = v
                    vals.update(extra_vals.get(n, {}))
                    if vals:
                        bid = f'{g}_{n}'
                        blocks[bid] = {'type': 'item_' + g, 'settings': vals}
                        order.append(bid)
            changed = True
        if changed:
            json.dump(data, open(tf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump({k: v for k, v in report.items()}, sys.stdout, indent=1)
    print('\nconverted:', len(converted))

main()
