import re, json, glob, os
os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')
SCHEMA_RE = re.compile(r'({%-?\s*schema\s*-?%})(.*?)({%-?\s*endschema\s*-?%})', re.S)

def load(n):
    s = open(f'sections/{n}.liquid', encoding='utf-8').read()
    m = SCHEMA_RE.search(s)
    return s, m, json.loads(m.group(2))

def save(n, s, m, schema, body=None):
    body = s[:m.start()] if body is None else body
    open(f'sections/{n}.liquid', 'w', encoding='utf-8').write(body + m.group(1) + '\n' + json.dumps(schema, ensure_ascii=False, indent=2) + '\n' + m.group(3) + s[m.end():])

def add_settings(n, new, before_universal=True):
    s, m, sch = load(n)
    ids = {x.get('id') for x in sch['settings']}
    new = [x for x in new if x.get('id') not in ids]
    st = sch['settings']
    pos = next((i for i, x in enumerate(st) if x.get('id') == 'wtv_hide'), len(st))
    if pos > 0 and st[pos - 1]['type'] == 'header': pos -= 1
    sch['settings'] = st[:pos] + new + st[pos:]
    save(n, s, m, sch)

T = lambda i, l, d='': {'type': 'text', 'id': i, 'label': l, 'default': d}
C = lambda i, l: {'type': 'color', 'id': i, 'label': l}
add_settings('header', [{'type': 'checkbox', 'id': 'announcement_icon', 'label': 'Mostrar ícono en el anuncio', 'default': True}])
add_settings('ml-pricing', [T(f'p{n}_perk4', f'Beneficio extra (paquete {n}) ') for n in (2, 3)])
add_settings('res-pricing', [T(f'p{p}_perk{k}', f'Beneficio {k} (paquete {p})') for p in (1, 2, 3) for k in (1, 2, 3, 4)])
add_settings('res-faq', [T('badge', 'Etiqueta superior'), C('bg_color', 'Color de fondo'), C('card_border', 'Color de borde de preguntas'), C('q_color', 'Color de preguntas'), C('a_color', 'Color de respuestas')])
add_settings('res-reviews', [T('badge', 'Etiqueta superior'), C('bg_color', 'Color de fondo'), C('card_border', 'Color de borde de reseñas'), C('author_color', 'Color del autor'), C('comment_color', 'Color del comentario')])
add_settings('res-credentials', [C('bg_color', 'Color de fondo')])
add_settings('wtv-image-banner', [
    {'type': 'select', 'id': 'align', 'label': 'Posición horizontal del contenido', 'default': 'center', 'options': [{'value': 'flex-start', 'label': 'Izquierda'}, {'value': 'center', 'label': 'Centro'}, {'value': 'flex-end', 'label': 'Derecha'}]},
    {'type': 'select', 'id': 'text_align', 'label': 'Alineación del texto', 'default': 'center', 'options': [{'value': 'left', 'label': 'Izquierda'}, {'value': 'center', 'label': 'Centro'}, {'value': 'right', 'label': 'Derecha'}]}])
add_settings('wtv-rich-text', [{'type': 'range', 'id': 'btn_radius', 'label': 'Redondeo del botón (px)', 'min': 0, 'max': 40, 'step': 1, 'default': 8}])
s, m, sch = load('wtv-custom-cards'); sch.setdefault('max_blocks', 24); save('wtv-custom-cards', s, m, sch)

# ---- cs-table -> blocks (rows) -----
snip = open('snippets/landing-colasteel.liquid', encoding='utf-8').read()
tbody = snip[snip.index('cs-compare-table'):]
tbody = tbody[tbody.index('<tbody>'):tbody.index('</tbody>')]
rows = []
for tr in re.findall(r'<tr>(.*?)</tr>', tbody, re.S):
    label = re.search(r'<strong>(.*?)</strong>', tr).group(1)
    tds = re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)[1:]
    cells = [re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>', '', c, flags=re.S).replace('<span class="cs-table-cell-icon">', '')).replace('</span>', '').replace('<span>', '').strip() for c in tds]
    svgs = [re.search(r'<svg.*?</svg>', c, re.S).group(0) for c in tds]
    rows.append((label, cells, svgs))
s, m, sch = load('cs-table')
body = s[:m.start()]
a = body.index('<tbody>'); b = body.index('</tbody>') + len('</tbody>')
first_svgs = rows[0][2]
def cell(i, cls=''):
    return ('<td%s {{ block.shopify_attributes }}>' % '') if False else ''
tmpl = ('<tbody>\n{%- for block in section.blocks -%}\n'
        '<tr {{ block.shopify_attributes }}>\n'
        '  <td><strong>{{ block.settings.label }}</strong></td>\n'
        '  <td class="col-colasteel"><span class="cs-table-cell-icon">' + first_svgs[0] + '{% if block.settings.col1 != blank %}<span>{{ block.settings.col1 }}</span>{% endif %}</span></td>\n'
        '  <td><span class="cs-table-cell-icon">' + first_svgs[1] + '{% if block.settings.col2 != blank %}<span>{{ block.settings.col2 }}</span>{% endif %}</span></td>\n'
        '  <td><span class="cs-table-cell-icon">' + first_svgs[2] + '{% if block.settings.col3 != blank %}<span>{{ block.settings.col3 }}</span>{% endif %}</span></td>\n'
        '</tr>\n{%- endfor -%}\n</tbody>')
body = body[:a] + tmpl + body[b:]
body = body.replace('<th>Característica</th>', '<th>{% if section.settings.col0_header != blank %}{{ section.settings.col0_header }}{% endif %}</th>')
sch['settings'].insert(2, {'type': 'text', 'id': 'col0_header', 'label': 'Encabezado primera columna', 'default': 'Característica'})
sch['blocks'] = [{'type': 'row', 'name': 'Fila', 'settings': [
    {'type': 'text', 'id': 'label', 'label': 'Característica', 'default': 'Característica'},
    {'type': 'text', 'id': 'col1', 'label': 'Columna 1 (destacada)'},
    {'type': 'text', 'id': 'col2', 'label': 'Columna 2'},
    {'type': 'text', 'id': 'col3', 'label': 'Columna 3'}]}]
sch['max_blocks'] = 16
save('cs-table', s, m, sch, body)
for tf in glob.glob('templates/*.json'):
    d = json.load(open(tf, encoding='utf-8')); ch = False
    for sid, sec in d['sections'].items():
        if sec['type'] == 'cs-table':
            sec['blocks'] = {f'row_{i}': {'type': 'row', 'settings': {'label': l, 'col1': c[0], 'col2': c[1], 'col3': c[2]}} for i, (l, c, _) in enumerate(rows, 1)}
            sec['block_order'] = list(sec['blocks']); ch = True
    if ch: json.dump(d, open(tf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# ---- strip stale template settings (not in schema) ----
schemas = {}
for f in glob.glob('sections/*.liquid'):
    schemas[os.path.basename(f)[:-7]] = json.loads(SCHEMA_RE.search(open(f, encoding='utf-8').read()).group(2))
for tf in glob.glob('templates/*.json'):
    d = json.load(open(tf, encoding='utf-8')); ch = False
    for sid, sec in d['sections'].items():
        ids = {x.get('id') for x in schemas[sec['type']]['settings']}
        for k in list(sec.get('settings', {})):
            if k not in ids: del sec['settings'][k]; ch = True
    if ch: json.dump(d, open(tf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('rows', len(rows), rows[0])

