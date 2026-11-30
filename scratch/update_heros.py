import json, re, os

os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')

# 1. Update ino-hero.liquid
fn = 'sections/ino-hero.liquid'
s = open(fn, encoding='utf-8').read()
m = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', s, re.S)
sch = json.loads(m.group(1))
sch['settings'].insert(1, {"type": "color", "id": "btn_bg", "label": "Color Fondo Botón Principal"})
sch['settings'].insert(2, {"type": "color", "id": "btn_text_color", "label": "Color Texto Botón Principal"})
sch['settings'].insert(3, {"type": "color", "id": "price_color", "label": "Color de Precio Destacado"})

style_add = '''
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ino-btn-hero-cta { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_text_color != blank %}
    #shopify-section-{{ section.id }} .ino-btn-hero-cta { color: {{ section.settings.btn_text_color }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .ino-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
'''
body = s[:m.start()]
idx = body.find('{%- style -%}') + len('{%- style -%}')
body = body[:idx] + style_add + body[idx:]
open(fn, 'w', encoding='utf-8').write(body + '{% schema %}\n' + json.dumps(sch, ensure_ascii=False, indent=2) + '\n{% endschema %}')

# 2. Update cnx-hero.liquid
fn = 'sections/cnx-hero.liquid'
s = open(fn, encoding='utf-8').read()
m = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', s, re.S)
sch = json.loads(m.group(1))
sch['settings'].insert(1, {"type": "color", "id": "hero_bg", "label": "Color Fondo Hero"})
sch['settings'].insert(2, {"type": "color", "id": "btn_bg", "label": "Color Fondo Botón Principal"})
sch['settings'].insert(3, {"type": "color", "id": "btn_text_color", "label": "Color Texto Botón Principal"})
sch['settings'].insert(4, {"type": "color", "id": "price_color", "label": "Color de Precio Destacado"})

style_block = '''{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .cnx-hero-section { background: {{ section.settings.hero_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .cnx-btn-hero-cta { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_text_color != blank %}
    #shopify-section-{{ section.id }} .cnx-btn-hero-cta { color: {{ section.settings.btn_text_color }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .cnx-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
{%- endstyle -%}
'''
body = style_block + s[:m.start()]
open(fn, 'w', encoding='utf-8').write(body + '{% schema %}\n' + json.dumps(sch, ensure_ascii=False, indent=2) + '\n{% endschema %}')

print("Updated ino-hero and cnx-hero successfully!")

