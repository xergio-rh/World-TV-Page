import json, re, os

os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')

# ==============================================================================
# 1. UPGRADE HERO-BANNER
# ==============================================================================
hero_file = 'sections/hero-banner.liquid'
hero_content = open(hero_file, encoding='utf-8').read()

new_hero_html = '''<!-- HERO BANNER PRINCIPAL ROTATIVO DINÁMICO (BLOQUES) -->
<section class="hero-section" id="heroBannerSlider" data-autoplay="true" data-interval="5000" {{ section.shopify_attributes }}>
  <div class="hero-slides-track">
    {%- if section.blocks.size > 0 -%}
      {%- for block in section.blocks -%}
        {% assign s_pc = block.settings.desktop_img | image_url: width: 1920 %}
        {% assign s_mob = block.settings.mobile_img | image_url: width: 800 %}
        {% if block.settings.desktop_img == blank %}
          {% if forloop.index == 1 %}{% assign s_pc = 'banner_hero_melena_pc.png' | asset_url %}
          {% elsif forloop.index == 2 %}{% assign s_pc = 'banner_hero_colasteel_pc.png' | asset_url %}
          {% else %}{% assign s_pc = 'banner_hero_combos_pc.png' | asset_url %}
          {% endif %}
        {% endif %}
        {% if block.settings.mobile_img == blank %}
          {% if forloop.index == 1 %}{% assign s_mob = 'banner_hero_melena_mobile.jpg' | asset_url %}
          {% elsif forloop.index == 2 %}{% assign s_mob = 'banner_hero_colasteel_mobile.png' | asset_url %}
          {% else %}{% assign s_mob = 'banner_hero_combos_mobile.png' | asset_url %}
          {% endif %}
        {% endif %}
        <div class="hero-slide{% if forloop.first %} active{% endif %}" data-slide-index="{{ forloop.index0 }}" {{ block.shopify_attributes }}>
          <div class="hero-slide-bg"
               data-desktop-bg="{{ s_pc }}"
               data-mobile-bg="{{ s_mob }}"
               style="background-image: url('{{ s_pc }}');">
          </div>
          <div class="hero-container">
            <div class="hero-content">
              {% if block.settings.heading_line1 != blank or block.settings.heading_highlight != blank %}
                <h1 class="hero-title"{% if block.settings.text_color != blank %} style="color:{{ block.settings.text_color }} !important;"{% endif %}>
                  {{ block.settings.heading_line1 }}
                  {% if block.settings.heading_highlight != blank %}
                    <span>{{ block.settings.heading_highlight }}</span>
                  {% endif %}
                </h1>
              {% endif %}
              {% if block.settings.btn_label != blank %}
                <div class="hero-ctas">
                  <a href="{{ block.settings.btn_url | default: '/products/melena-de-leon-en-polvo-formula-unica-sabor-a-capuchino' }}" class="hero-btn-simple" style="{% if block.settings.btn_bg != blank %}background:{{ block.settings.btn_bg }} !important;{% endif %}{% if block.settings.btn_color != blank %}color:{{ block.settings.btn_color }} !important;{% endif %}">
                    {{ block.settings.btn_label }}
                  </a>
                </div>
              {% endif %}
            </div>
          </div>
        </div>
      {%- endfor -%}
    {%- else -%}
      <!-- SLIDE 1: MELENA DE LEÓN -->
      {% assign s1_pc = section.settings.slide1_desktop_img | image_url: width: 1920 %}
      {% assign s1_mob = section.settings.slide1_mobile_img | image_url: width: 800 %}
      {% if section.settings.slide1_desktop_img == blank %}{% assign s1_pc = 'banner_hero_melena_pc.png' | asset_url %}{% endif %}
      {% if section.settings.slide1_mobile_img == blank %}{% assign s1_mob = 'banner_hero_melena_mobile.jpg' | asset_url %}{% endif %}
      <div class="hero-slide active" data-slide-index="0">
        <div class="hero-slide-bg" data-desktop-bg="{{ s1_pc }}" data-mobile-bg="{{ s1_mob }}" style="background-image: url('{{ s1_pc }}');"></div>
        <div class="hero-container">
          <div class="hero-content">
            {% if section.settings.heading_line1 != blank or section.settings.heading_highlight != blank %}
              <h1 class="hero-title">
                {{ section.settings.heading_line1 }}
                {% if section.settings.heading_highlight != blank %}
                  <span>{{ section.settings.heading_highlight }}</span>
                {% endif %}
              </h1>
            {% endif %}
            {% if section.settings.primary_btn_label != blank %}
              <div class="hero-ctas">
                <a href="{{ section.settings.primary_btn_url | default: '/products/melena-de-leon-en-polvo-formula-unica-sabor-a-capuchino' }}" class="hero-btn-simple">
                  {{ section.settings.primary_btn_label }}
                </a>
              </div>
            {% endif %}
          </div>
        </div>
      </div>
    {%- endif -%}
  </div>

  <div class="hero-slider-nav">
    <button class="hero-slider-btn prev" id="heroPrevBtn" aria-label="Slide anterior">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="15 18 9 12 15 6"></polyline></svg>
    </button>
    <div class="hero-slider-dots" id="heroDots">
      {%- if section.blocks.size > 0 -%}
        {%- for block in section.blocks -%}
          <button class="hero-dot{% if forloop.first %} active{% endif %}" data-slide-index="{{ forloop.index0 }}" aria-label="Slide {{ forloop.index }}"></button>
        {%- endfor -%}
      {%- else -%}
        <button class="hero-dot active" data-slide-index="0" aria-label="Slide 1"></button>
        <button class="hero-dot" data-slide-index="1" aria-label="Slide 2"></button>
        <button class="hero-dot" data-slide-index="2" aria-label="Slide 3"></button>
      {%- endif -%}
    </div>
    <button class="hero-slider-btn next" id="heroNextBtn" aria-label="Slide siguiente">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
    </button>
  </div>
</section>
'''

hero_schema = {
  "name": "Hero Banner Principal",
  "max_blocks": 10,
  "settings": [
    {"type": "header", "content": "Estilo de la sección (colores y espacios)"},
    {"type": "checkbox", "id": "wtv_hide", "label": "Ocultar esta sección", "default": False},
    {"type": "color", "id": "wtv_bg", "label": "Color de fondo de la sección"},
    {"type": "color", "id": "wtv_heading", "label": "Color de títulos"},
    {"type": "color", "id": "wtv_text", "label": "Color de textos"},
    {"type": "range", "id": "wtv_pad_top", "label": "Espacio superior extra (px)", "min": 0, "max": 200, "step": 4, "default": 0},
    {"type": "range", "id": "wtv_pad_bottom", "label": "Espacio inferior extra (px)", "min": 0, "max": 200, "step": 4, "default": 0},
    {"type": "textarea", "id": "wtv_custom_css", "label": "CSS personalizado (avanzado, opcional)"}
  ],
  "blocks": [
    {
      "type": "slide",
      "name": "Diapositiva / Slide",
      "settings": [
        {"type": "image_picker", "id": "desktop_img", "label": "Imagen Banner PC (1920x600 aprox)"},
        {"type": "image_picker", "id": "mobile_img", "label": "Imagen Banner Móvil (800x800 aprox)"},
        {"type": "text", "id": "heading_line1", "label": "Línea 1 del Título", "default": "Mente sin límites con"},
        {"type": "text", "id": "heading_highlight", "label": "Texto Destacado (en Rojo)", "default": "Melena de León SI100"},
        {"type": "text", "id": "btn_label", "label": "Texto del Botón", "default": "Comprar Ahora"},
        {"type": "url", "id": "btn_url", "label": "Enlace del Botón"},
        {"type": "color", "id": "text_color", "label": "Color del Título"},
        {"type": "color", "id": "btn_bg", "label": "Color de Fondo del Botón"},
        {"type": "color", "id": "btn_color", "label": "Color de Texto del Botón"}
      ]
    }
  ]
}

style_block = re.search(r'{%-?\s*style\s*-?%}.*?{%-?\s*endstyle\s*-?%}', hero_content, re.S).group(0)
open(hero_file, 'w', encoding='utf-8').write(new_hero_html + '\n' + style_block + '\n{% schema %}\n' + json.dumps(hero_schema, ensure_ascii=False, indent=2) + '\n{% endschema %}')

# ==============================================================================
# 2. UPGRADE KITS-COMBOS
# ==============================================================================
kits_file = 'sections/kits-combos.liquid'
kits_content = open(kits_file, encoding='utf-8').read()

new_kits_html = '''<!-- 7. KITS Y COMBOS DINÁMICOS (BLOQUES) -->
{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .kits-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<section class="kits-section" {{ section.shopify_attributes }}>
  <div class="section-header">
    {% if section.settings.title != blank %}
      <h2>{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.subtitle != blank %}
      <p>{{ section.settings.subtitle }}</p>
    {% endif %}
  </div>

  <div class="kits-grid">
    {%- for block in section.blocks -%}
      <div class="kit-card" id="kitCard{{ forloop.index }}" onclick="WTVCart.highlightKitCard('kitCard{{ forloop.index }}')" style="cursor: pointer; position: relative; {% if block.settings.card_bg != blank %}background:{{ block.settings.card_bg }} !important;{% endif %}" {{ block.shopify_attributes }}>
        <div class="kit-image-box">
          {% if block.settings.image != blank %}
            <img src="{{ block.settings.image | image_url: width: 900 }}" alt="{{ block.settings.title }}" width="900" height="600" loading="lazy" decoding="async">
          {% else %}
            {% if forloop.index == 1 %}
              <img src="{{ 'colasteel_melena.jpeg' | asset_url }}" alt="Kit Vitalidad Diaria" width="2528" height="1696" loading="lazy" decoding="async">
            {% else %}
              <img src="{{ 'kit_3_resve_cloruro_melena.jpeg' | asset_url }}" alt="Trilogía Bienestar Total" width="2528" height="1696" loading="lazy" decoding="async">
            {% endif %}
          {% endif %}
        </div>
        <div class="kit-info">
          {% if block.settings.badge != blank %}
            <span class="pill-badge">
              <svg class="inline-icon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>
              {{ block.settings.badge }}
            </span>
          {% endif %}
          {% if block.settings.title != blank %}
            <h3>{{ block.settings.title }}</h3>
          {% endif %}
          {% if block.settings.desc != blank %}
            <p>{{ block.settings.desc }}</p>
          {% endif %}
          <div class="kit-price">
            {% if block.settings.old_price != blank %}
              <del>{{ block.settings.old_price }}</del>
            {% endif %}
            {{ block.settings.price | default: '$179.800 COP' }}
          </div>
          {% if block.settings.btn_text != blank %}
            <a href="{{ block.settings.link | default: '#' }}" class="kit-btn-comprar" style="{% if block.settings.btn_bg != blank %}background:{{ block.settings.btn_bg }} !important;{% endif %}{% if block.settings.btn_color != blank %}color:{{ block.settings.btn_color }} !important;{% endif %}">
              {{ block.settings.btn_text }}
            </a>
          {% endif %}
        </div>
      </div>
    {%- endfor -%}
  </div>
</section>
'''

kits_schema = {
  "name": "Kits y Combos",
  "max_blocks": 12,
  "settings": [
    {"type": "text", "id": "title", "label": "Título de la Sección", "default": "COMBOS Y KITS DE BIENESTAR"},
    {"type": "text", "id": "subtitle", "label": "Subtítulo de la Sección", "default": "Potencia los resultados combinando nuestras fórmulas sinérgicas."},
    {"type": "color", "id": "sec_bg", "label": "Color Fondo Sección"},
    {"type": "header", "content": "Estilo de la sección (colores y espacios)"},
    {"type": "checkbox", "id": "wtv_hide", "label": "Ocultar esta sección", "default": False},
    {"type": "color", "id": "wtv_bg", "label": "Color de fondo de la sección"},
    {"type": "color", "id": "wtv_heading", "label": "Color de títulos"},
    {"type": "color", "id": "wtv_text", "label": "Color de textos"},
    {"type": "range", "id": "wtv_pad_top", "label": "Espacio superior extra (px)", "min": 0, "max": 200, "step": 4, "default": 0},
    {"type": "range", "id": "wtv_pad_bottom", "label": "Espacio inferior extra (px)", "min": 0, "max": 200, "step": 4, "default": 0},
    {"type": "textarea", "id": "wtv_custom_css", "label": "CSS personalizado (avanzado, opcional)"}
  ],
  "blocks": [
    {
      "type": "kit",
      "name": "Kit / Combo",
      "settings": [
        {"type": "image_picker", "id": "image", "label": "Imagen del Kit"},
        {"type": "text", "id": "badge", "label": "Badge Destacado", "default": "MÁS VENDIDO · AHORRA 20%"},
        {"type": "text", "id": "title", "label": "Nombre del Kit", "default": "Kit Vitalidad Diaria (Colasteel + Melena de León)"},
        {"type": "textarea", "id": "desc", "label": "Descripción", "default": "Sinergia completa: Colasteel regenera articulaciones y Melena de León agudiza tu memoria y energía mental."},
        {"type": "text", "id": "old_price", "label": "Precio Anterior Tachado", "default": "$229.800 COP"},
        {"type": "text", "id": "price", "label": "Precio Oferta", "default": "$179.800 COP"},
        {"type": "text", "id": "btn_text", "label": "Texto del Botón", "default": "Comprar Combo"},
        {"type": "url", "id": "link", "label": "Enlace del Botón"},
        {"type": "color", "id": "card_bg", "label": "Color Fondo Tarjeta"},
        {"type": "color", "id": "btn_bg", "label": "Color Fondo Botón"},
        {"type": "color", "id": "btn_color", "label": "Color Texto Botón"}
      ]
    }
  ]
}

style_block = re.search(r'{%-?\s*style\s*-?%}.*?{%-?\s*endstyle\s*-?%}', kits_content, re.S).group(0)
open(kits_file, 'w', encoding='utf-8').write(new_kits_html + '\n' + style_block + '\n{% schema %}\n' + json.dumps(kits_schema, ensure_ascii=False, indent=2) + '\n{% endschema %}')

# ==============================================================================
# 3. UPGRADE OUTLET-BANNER
# ==============================================================================
outlet_file = 'sections/outlet-banner.liquid'
outlet_content = open(outlet_file, encoding='utf-8').read()

new_outlet_html = '''<!-- 8. BANNER OUTLET MOLDEADORAS ROTATIVO (BLOQUES) -->
<section class="outlet-section" {{ section.shopify_attributes }}>
  <div class="outlet-banner" id="outletBannerSlider" data-autoplay="true" data-interval="5000">
    <div class="outlet-slides-track">
      {%- if section.blocks.size > 0 -%}
        {%- for block in section.blocks -%}
          {% assign s_pc = block.settings.desktop_img | image_url: width: 1920 %}
          {% assign s_mob = block.settings.mobile_img | image_url: width: 800 %}
          {% if block.settings.desktop_img == blank %}
            {% if forloop.index == 1 %}{% assign s_pc = 'banner_outlet_slide_1.png' | asset_url %}
            {% else %}{% assign s_pc = 'banner_outlet_slide_2.png' | asset_url %}{% endif %}
          {% endif %}
          {% if block.settings.mobile_img == blank %}
            {% if forloop.index == 1 %}{% assign s_mob = 'banner_outlet_slide_1_mobile.png' | asset_url %}
            {% else %}{% assign s_mob = 'banner_outlet_slide_2_mobile.png' | asset_url %}{% endif %}
          {% endif %}
          <div class="outlet-slide{% if forloop.first %} active{% endif %}" data-slide-index="{{ forloop.index0 }}" {{ block.shopify_attributes }}>
            <div class="outlet-slide-bg" data-desktop-bg="{{ s_pc }}" data-mobile-bg="{{ s_mob }}" style="background-image: url('{{ s_pc }}');"></div>
          </div>
        {%- endfor -%}
      {%- else -%}
        <div class="outlet-slide active" data-slide-index="0">
          <div class="outlet-slide-bg" data-desktop-bg="{{ 'banner_outlet_slide_1.png' | asset_url }}" data-mobile-bg="{{ 'banner_outlet_slide_1_mobile.png' | asset_url }}" style="background-image: url('{{ 'banner_outlet_slide_1.png' | asset_url }}');"></div>
        </div>
      {%- endif -%}
    </div>

    <!-- CONTENIDO SUPERPUESTO (TITULO Y BOTÓN) -->
    <div class="outlet-content-overlay">
      <div class="outlet-content-inner">
        {% if section.settings.title != blank %}
          <h2 class="outlet-title">{{ section.settings.title }}</h2>
        {% endif %}
        {% if section.settings.subtitle != blank %}
          <p style="color: #FFF; font-size: 15px; margin-bottom: 16px;">{{ section.settings.subtitle }}</p>
        {% endif %}
        {% if section.settings.btn_label != blank %}
          <a href="{{ section.settings.btn_url | default: '/collections/outlet-prendas-moldeadoras-y-termicas' }}" class="outlet-btn-primary">
            {{ section.settings.btn_label }}
          </a>
        {% endif %}
      </div>
    </div>

    <div class="outlet-slider-nav">
      <button class="outlet-slider-btn prev" id="outletPrevBtn" aria-label="Slide anterior">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="15 18 9 12 15 6"></polyline></svg>
      </button>
      <div class="outlet-slider-dots" id="outletDots">
        {%- if section.blocks.size > 0 -%}
          {%- for block in section.blocks -%}
            <button class="outlet-dot{% if forloop.first %} active{% endif %}" data-slide-index="{{ forloop.index0 }}" aria-label="Slide {{ forloop.index }}"></button>
          {%- endfor -%}
        {%- else -%}
          <button class="outlet-dot active" data-slide-index="0" aria-label="Slide 1"></button>
          <button class="outlet-dot" data-slide-index="1" aria-label="Slide 2"></button>
        {%- endif -%}
      </div>
      <button class="outlet-slider-btn next" id="outletNextBtn" aria-label="Slide siguiente">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
      </button>
    </div>
  </div>
</section>
'''

outlet_schema = {
  "name": "Outlet Banner Moldeadoras",
  "max_blocks": 8,
  "settings": [
    {"type": "text", "id": "title", "label": "Título Principal", "default": "OUTLET EN PRENDAS TÉRMICAS Y MOLDEADORAS"},
    {"type": "text", "id": "subtitle", "label": "Subtítulo", "default": "Tecnología en Neotex y compresión inteligente para estilizar y potenciar la quema calórica."},
    {"type": "text", "id": "btn_label", "label": "Texto del Botón", "default": "Ver Prendas en Outlet"},
    {"type": "url", "id": "btn_url", "label": "Enlace del Botón"},
    {"type": "header", "content": "Estilo de la sección (colores y espacios)"},
    {"type": "checkbox", "id": "wtv_hide", "label": "Ocultar esta sección", "default": False},
    {"type": "color", "id": "wtv_bg", "label": "Color de fondo de la sección"},
    {"type": "color", "id": "wtv_heading", "label": "Color de títulos"},
    {"type": "color", "id": "wtv_text", "label": "Color de textos"},
    {"type": "range", "id": "wtv_pad_top", "label": "Espacio superior extra (px)", "min": 0, "max": 200, "step": 4, "default": 0},
    {"type": "range", "id": "wtv_pad_bottom", "label": "Espacio inferior extra (px)", "min": 0, "max": 200, "step": 4, "default": 0},
    {"type": "textarea", "id": "wtv_custom_css", "label": "CSS personalizado (avanzado, opcional)"}
  ],
  "blocks": [
    {
      "type": "slide",
      "name": "Diapositiva Banner",
      "settings": [
        {"type": "image_picker", "id": "desktop_img", "label": "Imagen Banner PC"},
        {"type": "image_picker", "id": "mobile_img", "label": "Imagen Banner Móvil"}
      ]
    }
  ]
}

style_block = re.search(r'{%-?\s*style\s*-?%}.*?{%-?\s*endstyle\s*-?%}', outlet_content, re.S).group(0)
open(outlet_file, 'w', encoding='utf-8').write(new_outlet_html + '\n' + style_block + '\n{% schema %}\n' + json.dumps(outlet_schema, ensure_ascii=False, indent=2) + '\n{% endschema %}')

# ==============================================================================
# 4. UPGRADE HEADER TO SUPPORT LINK_LIST MENU
# ==============================================================================
header_file = 'sections/header.liquid'
header_content = open(header_file, encoding='utf-8').read()

header_nav_old = '''    <nav>
      <ul class="nav-links" id="navLinks">
        {% if section.settings.nav_1_label != blank %}
          <li>
            <a href="{{ section.settings.nav_1_url | default: routes.root_url }}" data-wtv-nav="home" {% if template.name == 'index' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
              {{ section.settings.nav_1_label }}
            </a>
          </li>
        {% endif %}
        {% if section.settings.nav_2_label != blank %}
          <li>
            <a href="{{ section.settings.nav_2_url | default: '/collections/bebidas-funcionales-y-suplementos-naturales-para-el-bienestar-diario' }}" data-wtv-nav="nutricion" {% if collection.handle contains 'bebidas' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
              {{ section.settings.nav_2_label }}
            </a>
          </li>
        {% endif %}
        {% if section.settings.nav_3_label != blank %}
          <li>
            <a href="{{ section.settings.nav_3_url | default: '/collections/lentes-para-descanso-visual-y-proteccion-de-pantallas' }}" data-wtv-nav="vision" {% if collection.handle contains 'lentes' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
              {{ section.settings.nav_3_label }}
            </a>
          </li>
        {% endif %}
        {% if section.settings.nav_4_label != blank %}
          <li>
            <a href="{{ section.settings.nav_4_url | default: '/collections/belleza-y-bienestar' }}" data-wtv-nav="belleza" {% if collection.handle contains 'belleza' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
              {{ section.settings.nav_4_label }}
            </a>
          </li>
        {% endif %}
        {% if section.settings.nav_5_label != blank %}
          <li>
            <a href="{{ section.settings.nav_5_url | default: '/collections/outlet-prendas-moldeadoras-y-termicas' }}" data-wtv-nav="outlet" {% if collection.handle contains 'outlet' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
              {{ section.settings.nav_5_label }}
            </a>
          </li>
        {% endif %}
      </ul>
    </nav>'''

header_nav_new = '''    <nav>
      <ul class="nav-links" id="navLinks">
        {%- if section.settings.menu != blank and section.settings.menu.links.size > 0 -%}
          {%- for link in section.settings.menu.links -%}
            <li>
              <a href="{{ link.url }}" {% if link.active %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
                {{ link.title }}
              </a>
            </li>
          {%- endfor -%}
        {%- else -%}
          {% if section.settings.nav_1_label != blank %}
            <li>
              <a href="{{ section.settings.nav_1_url | default: routes.root_url }}" data-wtv-nav="home" {% if template.name == 'index' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
                {{ section.settings.nav_1_label }}
              </a>
            </li>
          {% endif %}
          {% if section.settings.nav_2_label != blank %}
            <li>
              <a href="{{ section.settings.nav_2_url | default: '/collections/bebidas-funcionales-y-suplementos-naturales-para-el-bienestar-diario' }}" data-wtv-nav="nutricion" {% if collection.handle contains 'bebidas' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
                {{ section.settings.nav_2_label }}
              </a>
            </li>
          {% endif %}
          {% if section.settings.nav_3_label != blank %}
            <li>
              <a href="{{ section.settings.nav_3_url | default: '/collections/lentes-para-descanso-visual-y-proteccion-de-pantallas' }}" data-wtv-nav="vision" {% if collection.handle contains 'lentes' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
                {{ section.settings.nav_3_label }}
              </a>
            </li>
          {% endif %}
          {% if section.settings.nav_4_label != blank %}
            <li>
              <a href="{{ section.settings.nav_4_url | default: '/collections/belleza-y-bienestar' }}" data-wtv-nav="belleza" {% if collection.handle contains 'belleza' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
                {{ section.settings.nav_4_label }}
              </a>
            </li>
          {% endif %}
          {% if section.settings.nav_5_label != blank %}
            <li>
              <a href="{{ section.settings.nav_5_url | default: '/collections/outlet-prendas-moldeadoras-y-termicas' }}" data-wtv-nav="outlet" {% if collection.handle contains 'outlet' %}style="color: var(--brand-red); font-weight:700;"{% endif %}>
                {{ section.settings.nav_5_label }}
              </a>
            </li>
          {% endif %}
        {%- endif -%}
      </ul>
    </nav>'''

if header_nav_old in header_content:
    header_content = header_content.replace(header_nav_old, header_nav_new)

# Add menu setting to header schema
m_header = re.search(r'{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema', header_content, re.S)
if m_header:
    sch = json.loads(m_header.group(1))
    sch['settings'].insert(1, {
      "type": "link_list",
      "id": "menu",
      "label": "Menú de Navegación Oficial de Shopify (Opcional)",
      "info": "Si seleccionas un menú aquí, reemplaza automáticamente los enlaces manuales y te permite añadir, borrar y reordenar desde Navegación de Shopify."
    })
    header_content = header_content[:m_header.start(1)] + json.dumps(sch, ensure_ascii=False, indent=2) + header_content[m_header.end(1):]
    open(header_file, 'w', encoding='utf-8').write(header_content)

# ==============================================================================
# 5. POPULATE INDEX.JSON WITH THE DEFAULT BLOCKS
# ==============================================================================
index_file = 'templates/index.json'
idx_data = json.load(open(index_file, encoding='utf-8'))

# Populate hero_banner blocks
idx_data['sections']['hero_banner']['blocks'] = {
  "slide_1": {
    "type": "slide",
    "settings": {
      "heading_line1": "Mente sin límites con",
      "heading_highlight": "Melena de León SI100",
      "btn_label": "Comprar Melena de León",
      "btn_url": "/products/melena-de-leon-en-polvo-formula-unica-sabor-a-capuchino"
    }
  },
  "slide_2": {
    "type": "slide",
    "settings": {
      "heading_line1": "Vitalidad y movimiento con",
      "heading_highlight": "Colasteel Cloruro de Magnesio",
      "btn_label": "Comprar Colasteel",
      "btn_url": "/products/colasteel-cloruro-de-magnesio-con-colageno-y-vitaminas-c-y-b"
    }
  },
  "slide_3": {
    "type": "slide",
    "settings": {
      "heading_line1": "Equilibrio, descanso y belleza con",
      "heading_highlight": "Inositol & Colágeno Marino",
      "btn_label": "Ver Productos",
      "btn_url": "/collections/bebidas-funcionales-y-suplementos-naturales-para-el-bienestar-diario"
    }
  }
}
idx_data['sections']['hero_banner']['block_order'] = ["slide_1", "slide_2", "slide_3"]

# Clean hero_banner settings that are now blocks
for k in list(idx_data['sections']['hero_banner']['settings'].keys()):
    if k.startswith('slide') or k in ('heading_line1', 'heading_highlight', 'primary_btn_label', 'primary_btn_url'):
        del idx_data['sections']['hero_banner']['settings'][k]

# Populate kits_combos blocks
idx_data['sections']['kits_combos']['blocks'] = {
  "kit_1": {
    "type": "kit",
    "settings": {
      "badge": "MÁS VENDIDO · AHORRA 20%",
      "title": "Kit Vitalidad Diaria (Colasteel + Melena de León)",
      "desc": "Sinergia completa: Colasteel regenera articulaciones y Melena de León agudiza tu memoria y energía mental.",
      "old_price": "$229.800 COP",
      "price": "$179.800 COP",
      "btn_text": "Comprar Combo",
      "link": "/products/colasteel-cloruro-de-magnesio-con-colageno-y-vitaminas-c-y-b"
    }
  },
  "kit_2": {
    "type": "kit",
    "settings": {
      "badge": "TRIPLE ACCIÓN · AHORRA 30%",
      "title": "Trilogía Bienestar Total (Colasteel + Melena + Resveratrol)",
      "desc": "El trío definitivo para articulaciones flexibles, concentración superior y protección celular antiedad.",
      "old_price": "$339.700 COP",
      "price": "$239.900 COP",
      "btn_text": "Comprar Trilogía",
      "link": "/products/melena-de-leon-en-polvo-formula-unica-sabor-a-capuchino"
    }
  }
}
idx_data['sections']['kits_combos']['block_order'] = ["kit_1", "kit_2"]
for k in list(idx_data['sections']['kits_combos']['settings'].keys()):
    if k.startswith('kit_'):
        del idx_data['sections']['kits_combos']['settings'][k]

# Populate outlet_banner blocks
idx_data['sections']['outlet_banner']['blocks'] = {
  "slide_1": {
    "type": "slide",
    "settings": {}
  },
  "slide_2": {
    "type": "slide",
    "settings": {}
  }
}
idx_data['sections']['outlet_banner']['block_order'] = ["slide_1", "slide_2"]

json.dump(idx_data, open(index_file, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print("Hero banner, kits-combos, outlet-banner and header upgraded successfully!")

