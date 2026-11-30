import os

os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')

file_path = 'sections/relax-vision.liquid'
content = open(file_path, encoding='utf-8').read()

start_marker = '<div class="models-box">'
end_marker = '<div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center;">'

idx_start = content.find(start_marker)
idx_end = content.find(end_marker)

if idx_start != -1 and idx_end != -1:
    new_box = '''<div class="models-box">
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

      '''
    content = content[:idx_start] + new_box + content[idx_end:]
    open(file_path, 'w', encoding='utf-8').write(content)
    print("Replaced models-box successfully!")
else:
    print("Could not find markers:", idx_start, idx_end)

