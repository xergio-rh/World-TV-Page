import json, re, os

os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')

file_path = 'sections/relax-vision.liquid'
content = open(file_path, encoding='utf-8').read()

models_box_old_pat = re.compile(r'<div class="models-box">.*?</div>\s*</div>\s*<div class="showcase-box"', re.S)

models_box_new = '''<div class="models-box">
        {%- if section.blocks.size > 0 -%}
          {%- for block in section.blocks -%}
            {% assign m_img = block.settings.thumb | image_url: width: 300 %}
            {% if block.settings.thumb == blank %}
              {% if forloop.index == 1 %}{% assign m_img = 'gafas_premium.png' | asset_url %}
              {% elsif forloop.index == 2 %}{% assign m_img = 'gafas_clasicas.png' | asset_url %}
              {% elsif forloop.index == 3 %}{% assign m_img = 'gafas_chromax.png' | asset_url %}
              {% else %}{% assign m_img = 'gafas_sky.png' | asset_url %}{% endif %}
            {% endif %}
            {% assign m_full = block.settings.full_img | image_url: width: 900 %}
            {% if block.settings.full_img == blank %}
              {% if forloop.index == 1 %}{% assign m_full = 'realx_vision_premuim_uso.webp' | asset_url %}
              {% elsif forloop.index == 2 %}{% assign m_full = 'clasicas_en_uso.webp' | asset_url %}
              {% elsif forloop.index == 3 %}{% assign m_full = 'cromax_uso_pareja.webp' | asset_url %}
              {% else %}{% assign m_full = 'sky_en_uso.webp' | asset_url %}{% endif %}
            {% endif %}
            <div class="model-item{% if forloop.first %} active{% endif %}"
                 data-img="{{ m_full }}"
                 data-title="{{ block.settings.name }}"
                 data-desc="{{ block.settings.desc }}"
                 data-price="{{ block.settings.price_val | default: 217651 }}"
                 data-url="{{ block.settings.url | default: '#' }}"
                 {{ block.shopify_attributes }}>
              <div class="model-img-thumb">
                <img src="{{ m_img }}" alt="{{ block.settings.name }}" width="500" height="500" loading="lazy" decoding="async">
              </div>
              <span>{{ block.settings.name }}</span>
            </div>
          {%- endfor -%}
        {%- endif -%}
      </div>
    </div>

    <div class="showcase-box"'''

m = models_box_old_pat.search(content)
if m:
    content = content[:m.start()] + models_box_new + content[m.end() - len('<div class="showcase-box"'):]

# Update schema
m_sch = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', content, re.S)
if m_sch:
    sch = json.loads(m_sch.group(1))
    # Filter out m1_*, m2_*, etc.
    new_settings = [s for s in sch['settings'] if not re.match(r'^m\d+_', s.get('id', ''))]
    sch['settings'] = new_settings
    sch['max_blocks'] = 12
    sch['blocks'] = [
      {
        "type": "model",
        "name": "Modelo de Lentes",
        "settings": [
          {"type": "text", "id": "name", "label": "Nombre del Modelo", "default": "Premium"},
          {"type": "textarea", "id": "desc", "label": "Descripción y Precio", "default": "Filtro Luz Azul + Protección UV400 Avanzada • $217.651 COP"},
          {"type": "text", "id": "price_val", "label": "Precio Numérico (ej: 217651)", "default": "217651"},
          {"type": "image_picker", "id": "thumb", "label": "Miniatura del Lente (Selector)"},
          {"type": "image_picker", "id": "full_img", "label": "Foto Grande en Uso (Showcase)"},
          {"type": "url", "id": "url", "label": "Enlace a la Página del Producto"}
        ]
      }
    ]
    content = content[:m_sch.start(1)] + json.dumps(sch, ensure_ascii=False, indent=2) + content[m_sch.end(1):]
    open(file_path, 'w', encoding='utf-8').write(content)

# Update index.json
idx_file = 'templates/index.json'
idx_data = json.load(open(idx_file, encoding='utf-8'))
idx_data['sections']['relax_vision']['blocks'] = {
  "model_1": {
    "type": "model",
    "settings": {
      "name": "Premium",
      "desc": "Filtro Luz Azul + Protección UV400 Avanzada • $217.651 COP",
      "price_val": "217651",
      "url": "/products/relax-vision-premium-gafas-con-filtro-uv-400-antirreflejo-y-proteccion-visual-world-tv-copia"
    }
  },
  "model_2": {
    "type": "model",
    "settings": {
      "name": "Clásicas",
      "desc": "Filtro Antirreflejo + Luz Azul • $202.181 COP",
      "price_val": "202181",
      "url": "/products/relax-vision-clasicas-lentes-de-proteccion-visual"
    }
  },
  "model_3": {
    "type": "model",
    "settings": {
      "name": "Chromax",
      "desc": "Protección UV400 y Contraste Mejorado • $231.931 COP",
      "price_val": "231931",
      "url": "/products/relax-vision-premium-gafas-con-filtro-azul-uv-400-y-antirreflejo-world-tv-copia"
    }
  },
  "model_4": {
    "type": "model",
    "settings": {
      "name": "Sky",
      "desc": "Filtro Azul y Diseño Liviano • $206.900 COP",
      "price_val": "206900"
    }
  }
}
idx_data['sections']['relax_vision']['block_order'] = ["model_1", "model_2", "model_3", "model_4"]
for k in list(idx_data['sections']['relax_vision']['settings'].keys()):
    if re.match(r'^m\d+_', k):
        del idx_data['sections']['relax_vision']['settings'][k]

json.dump(idx_data, open(idx_file, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print("Relax vision upgraded successfully to blocks!")

