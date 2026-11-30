import json, re, os

os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')

prefixes = ['ama', 'cit', 'cm', 'cnx', 'cs', 'ino', 'ml', 'res', 'sf']

for p in prefixes:
    fn = f'sections/{p}-pricing.liquid'
    s = open(fn, encoding='utf-8').read()
    m = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', s, re.S)
    if not m:
        continue
    sch = json.loads(m.group(1))
    existing_ids = {x.get('id') for x in sch['settings']}

    # Style block update
    btn_class = f'.{p}-bundle-btn, .{p}-bundle-select-btn'
    card_class = f'.{p}-bundle-card'
    
    style_additions = f'''
  {{% if section.settings.card_bg != blank %}}
    #shopify-section-{{{{ section.id }}}} {card_class} {{ background: {{{{ section.settings.card_bg }}}} !important; }}
  {{% endif %}}
  {{% if section.settings.card_featured_bg != blank %}}
    #shopify-section-{{{{ section.id }}}} {card_class}.featured, #shopify-section-{{{{ section.id }}}} {card_class}.popular {{ background: {{{{ section.settings.card_featured_bg }}}} !important; }}
  {{% endif %}}
  {{% if section.settings.btn_bg != blank %}}
    #shopify-section-{{{{ section.id }}}} {btn_class} {{ background: {{{{ section.settings.btn_bg }}}} !important; }}
  {{% endif %}}
  {{% if section.settings.btn_text_color != blank %}}
    #shopify-section-{{{{ section.id }}}} {btn_class} {{ color: {{{{ section.settings.btn_text_color }}}} !important; }}
  {{% endif %}}
  {{% if section.settings.price_color != blank %}}
    #shopify-section-{{{{ section.id }}}} [class*="price-now"], #shopify-section-{{{{ section.id }}}} [class*="bundle-price-val"] {{ color: {{{{ section.settings.price_color }}}} !important; }}
  {{% endif %}}
'''
    body = s[:m.start()]
    # Inject style additions into existing {% style %} or add {% style %}
    if '{%- style -%}' in body:
        idx = body.find('{%- style -%}') + len('{%- style -%}')
        # only add if not already present
        if 'card_bg' not in body:
            body = body[:idx] + style_additions + body[idx:]
    elif '{% style %}' in body:
        idx = body.find('{% style %}') + len('{% style %}')
        if 'card_bg' not in body:
            body = body[:idx] + style_additions + body[idx:]
    else:
        body = '{%- style -%}' + style_additions + '{%- endstyle -%}\n' + body

    # Settings to add
    new_settings = [
      {"type": "header", "content": "🎨 Colores de Ofertas y Paquetes"},
      {"type": "color", "id": "card_bg", "label": "Color de fondo de las tarjetas"},
      {"type": "color", "id": "card_featured_bg", "label": "Color de fondo de la tarjeta destacada"},
      {"type": "color", "id": "btn_bg", "label": "Color de fondo de los botones"},
      {"type": "color", "id": "btn_text_color", "label": "Color de texto de los botones"},
      {"type": "color", "id": "price_color", "label": "Color de los precios destacados"}
    ]
    
    # Filter settings
    to_add = [ns for ns in new_settings if ns.get('id') not in existing_ids and ns.get('type') != 'header']
    if to_add:
        # Find where to insert (before universal settings header)
        st = sch['settings']
        pos = next((i for i, x in enumerate(st) if x.get('id') == 'wtv_hide'), len(st))
        if pos > 0 and st[pos - 1]['type'] == 'header':
            pos -= 1
        sch['settings'] = st[:pos] + [{"type": "header", "content": "🎨 Colores de Ofertas y Paquetes"}] + to_add + st[pos:]

    s_new = body + m.group(0).split('{')[0] + '{% schema %}\n' + json.dumps(sch, ensure_ascii=False, indent=2) + '\n{% endschema %}' + s[m.end():]
    open(fn, 'w', encoding='utf-8').write(s_new)
    print(f'Updated {p}-pricing with color settings')

print("All pricing sections updated!")

