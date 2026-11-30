import os

def upgrade_trust_badges():
    content = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .trust-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
  {% if section.settings.card_bg != blank %}
    #shopify-section-{{ section.id }} .trust-card { background-color: {{ section.settings.card_bg }} !important; }
  {% endif %}
  {% if section.settings.card_border != blank %}
    #shopify-section-{{ section.id }} .trust-card { border-color: {{ section.settings.card_border }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- TRUST BADGES -->
<section class="trust-section" {{ section.shopify_attributes }}>
  {% if section.settings.b1_title != blank %}
    <div class="trust-card">
      <div class="trust-icon">
        {% if section.settings.b1_icon != blank %}
          <img src="{{ section.settings.b1_icon | image_url: width: 60 }}" alt="{{ section.settings.b1_title }}" width="24" height="24" loading="lazy">
        {% else %}
          <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M5 18H3c-.6 0-1-.4-1-1V9c0-.6.4-1 1-1h2m14 10h2c.6 0 1-.4 1-1v-4c0-.5-.2-1-.5-1.4l-3-4c-.3-.4-.8-.6-1.3-.6H15v6m-10 4h10m-10 0a2 2 0 1 0 4 0m6 0a2 2 0 1 0 4 0M7 8h8v6H7V8z"></path></svg>
        {% endif %}
      </div>
      <div class="trust-text">
        <h4>{{ section.settings.b1_title }}</h4>
        {% if section.settings.b1_desc != blank %}
          <p>{{ section.settings.b1_desc }}</p>
        {% endif %}
      </div>
    </div>
  {% endif %}

  {% if section.settings.b2_title != blank %}
    <div class="trust-card">
      <div class="trust-icon">
        {% if section.settings.b2_icon != blank %}
          <img src="{{ section.settings.b2_icon | image_url: width: 60 }}" alt="{{ section.settings.b2_title }}" width="24" height="24" loading="lazy">
        {% else %}
          <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        {% endif %}
      </div>
      <div class="trust-text">
        <h4>{{ section.settings.b2_title }}</h4>
        {% if section.settings.b2_desc != blank %}
          <p>{{ section.settings.b2_desc }}</p>
        {% endif %}
      </div>
    </div>
  {% endif %}

  {% if section.settings.b3_title != blank %}
    <div class="trust-card">
      <div class="trust-icon">
        {% if section.settings.b3_icon != blank %}
          <img src="{{ section.settings.b3_icon | image_url: width: 60 }}" alt="{{ section.settings.b3_title }}" width="24" height="24" loading="lazy">
        {% else %}
          <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M12 22C6.5 22 2 17.5 2 12S6.5 2 12 2s10 4.5 10 10-4.5 10-10 10z"></path><path d="M12 6v6l4 2"></path></svg>
        {% endif %}
      </div>
      <div class="trust-text">
        <h4>{{ section.settings.b3_title }}</h4>
        {% if section.settings.b3_desc != blank %}
          <p>{{ section.settings.b3_desc }}</p>
        {% endif %}
      </div>
    </div>
  {% endif %}

  {% if section.settings.b4_title != blank %}
    <div class="trust-card">
      <div class="trust-icon">
        {% if section.settings.b4_icon != blank %}
          <img src="{{ section.settings.b4_icon | image_url: width: 60 }}" alt="{{ section.settings.b4_title }}" width="24" height="24" loading="lazy">
        {% else %}
          <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"></polyline></svg>
        {% endif %}
      </div>
      <div class="trust-text">
        <h4>{{ section.settings.b4_title }}</h4>
        {% if section.settings.b4_desc != blank %}
          <p>{{ section.settings.b4_desc }}</p>
        {% endif %}
      </div>
    </div>
  {% endif %}
</section>

{% schema %}
{
  "name": "Sellos de Confianza",
  "settings": [
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    },
    {
      "type": "color",
      "id": "card_bg",
      "label": "Color Fondo Tarjetas"
    },
    {
      "type": "color",
      "id": "card_border",
      "label": "Color Borde Tarjetas"
    },
    {
      "type": "header",
      "content": "Sello 1"
    },
    {
      "type": "text",
      "id": "b1_title",
      "label": "Título Sello 1",
      "default": "Envíos a Toda Colombia"
    },
    {
      "type": "text",
      "id": "b1_desc",
      "label": "Descripción Sello 1",
      "default": "Despachos rápidos y asegurados en 24-48h"
    },
    {
      "type": "image_picker",
      "id": "b1_icon",
      "label": "Icono Personalizado Sello 1 (Opcional)"
    },
    {
      "type": "header",
      "content": "Sello 2"
    },
    {
      "type": "text",
      "id": "b2_title",
      "label": "Título Sello 2",
      "default": "Registro INVIMA"
    },
    {
      "type": "text",
      "id": "b2_desc",
      "label": "Descripción Sello 2",
      "default": "Garantía oficial y respaldo sanitario"
    },
    {
      "type": "image_picker",
      "id": "b2_icon",
      "label": "Icono Personalizado Sello 2 (Opcional)"
    },
    {
      "type": "header",
      "content": "Sello 3"
    },
    {
      "type": "text",
      "id": "b3_title",
      "label": "Título Sello 3",
      "default": "100% Naturales"
    },
    {
      "type": "text",
      "id": "b3_desc",
      "label": "Descripción Sello 3",
      "default": "Ingredientes seleccionados para tu bienestar"
    },
    {
      "type": "image_picker",
      "id": "b3_icon",
      "label": "Icono Personalizado Sello 3 (Opcional)"
    },
    {
      "type": "header",
      "content": "Sello 4 (Opcional)"
    },
    {
      "type": "text",
      "id": "b4_title",
      "label": "Título Sello 4"
    },
    {
      "type": "text",
      "id": "b4_desc",
      "label": "Descripción Sello 4"
    },
    {
      "type": "image_picker",
      "id": "b4_icon",
      "label": "Icono Personalizado Sello 4 (Opcional)"
    }
  ],
  "presets": [
    {
      "name": "Sellos de Confianza"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/trust-badges.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated trust-badges.liquid")

def upgrade_hero_banner():
    content = """<!-- HERO BANNER PRINCIPAL ROTATIVO (3 SLIDES) -->
<section class="hero-section" id="heroBannerSlider" data-autoplay="true" data-interval="5000" {{ section.shopify_attributes }}>
  <div class="hero-slides-track">
    <!-- SLIDE 1: MELENA DE LEÓN -->
    {% assign s1_pc = section.settings.slide1_desktop_img | image_url: width: 1920 %}
    {% assign s1_mob = section.settings.slide1_mobile_img | image_url: width: 800 %}
    {% if section.settings.slide1_desktop_img == blank %}{% assign s1_pc = 'banner_hero_melena_pc.png' | asset_url %}{% endif %}
    {% if section.settings.slide1_mobile_img == blank %}{% assign s1_mob = 'banner_hero_melena_mobile.jpg' | asset_url %}{% endif %}
    <div class="hero-slide active" data-slide-index="0">
      <div class="hero-slide-bg"
           data-desktop-bg="{{ s1_pc }}"
           data-mobile-bg="{{ s1_mob }}"
           style="background-image: url('{{ s1_pc }}');">
      </div>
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

    <!-- SLIDE 2: COLASTEEL -->
    {% assign s2_pc = section.settings.slide2_desktop_img | image_url: width: 1920 %}
    {% assign s2_mob = section.settings.slide2_mobile_img | image_url: width: 800 %}
    {% if section.settings.slide2_desktop_img == blank %}{% assign s2_pc = 'banner_hero_colasteel_pc.png' | asset_url %}{% endif %}
    {% if section.settings.slide2_mobile_img == blank %}{% assign s2_mob = 'banner_hero_colasteel_mobile.png' | asset_url %}{% endif %}
    <div class="hero-slide" data-slide-index="1">
      <div class="hero-slide-bg"
           data-desktop-bg="{{ s2_pc }}"
           data-mobile-bg="{{ s2_mob }}"
           style="background-image: url('{{ s2_pc }}');">
      </div>
      <div class="hero-container">
        <div class="hero-content">
          {% if section.settings.slide2_heading_line1 != blank or section.settings.slide2_heading_highlight != blank %}
            <h1 class="hero-title">
              {{ section.settings.slide2_heading_line1 }}
              {% if section.settings.slide2_heading_highlight != blank %}
                <span>{{ section.settings.slide2_heading_highlight }}</span>
              {% endif %}
            </h1>
          {% endif %}
          {% if section.settings.slide2_btn_label != blank %}
            <div class="hero-ctas">
              <a href="{{ section.settings.slide2_btn_url | default: '/products/cloruro-500-gr-formula-unica' }}" class="hero-btn-simple">
                {{ section.settings.slide2_btn_label }}
              </a>
            </div>
          {% endif %}
        </div>
      </div>
    </div>

    <!-- SLIDE 3: INOSITOL & COLÁGENO MARINO -->
    {% assign s3_pc = section.settings.slide3_desktop_img | image_url: width: 1920 %}
    {% assign s3_mob = section.settings.slide3_mobile_img | image_url: width: 800 %}
    {% if section.settings.slide3_desktop_img == blank %}{% assign s3_pc = 'banner_hero_combos_pc.png' | asset_url %}{% endif %}
    {% if section.settings.slide3_mobile_img == blank %}{% assign s3_mob = 'banner_hero_combos_mobile.png' | asset_url %}{% endif %}
    <div class="hero-slide hero-slide-combos" data-slide-index="2">
      <div class="hero-slide-bg"
           data-desktop-bg="{{ s3_pc }}"
           data-mobile-bg="{{ s3_mob }}"
           style="background-image: url('{{ s3_pc }}');">
      </div>
      <div class="hero-container">
        <div class="hero-content">
          {% if section.settings.slide3_heading_line1 != blank or section.settings.slide3_heading_highlight != blank %}
            <h1 class="hero-title">
              {{ section.settings.slide3_heading_line1 }}
              {% if section.settings.slide3_heading_highlight != blank %}
                <span>{{ section.settings.slide3_heading_highlight }}</span>
              {% endif %}
            </h1>
          {% endif %}
          {% if section.settings.slide3_btn_label != blank %}
            <div class="hero-ctas">
              <a href="{{ section.settings.slide3_btn_url | default: '/collections/bebidas-funcionales-y-suplementos-naturales-para-el-bienestar-diario' }}" class="hero-btn-simple" onclick="if(window.navigateToWorldTV){window.navigateToWorldTV('nutricion'); return false;}">
                {{ section.settings.slide3_btn_label }}
              </a>
            </div>
          {% endif %}
        </div>
      </div>
    </div>
  </div>

  <!-- INDICADORES (DOTS) EN DESKTOP -->
  <div class="hero-dots" aria-label="Navegación del banner principal">
    <button type="button" class="hero-dot active" data-slide="0" aria-label="Ir al banner 1"></button>
    <button type="button" class="hero-dot" data-slide="1" aria-label="Ir al banner 2"></button>
    <button type="button" class="hero-dot" data-slide="2" aria-label="Ir al banner 3"></button>
  </div>

  <!-- FLECHAS DE NAVEGACIÓN LATERALES (SOLO MÓVIL) -->
  <button type="button" class="hero-arrow hero-arrow-prev" aria-label="Ver banner anterior">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
      <polyline points="15 18 9 12 15 6"></polyline>
    </svg>
  </button>
  <button type="button" class="hero-arrow hero-arrow-next" aria-label="Ver banner siguiente">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
      <polyline points="9 18 15 12 9 6"></polyline>
    </svg>
  </button>
</section>

{% schema %}
{
  "name": "Hero Banner Principal",
  "settings": [
    {
      "type": "header",
      "content": "Diapositiva 1 (Melena de León)"
    },
    {
      "type": "image_picker",
      "id": "slide1_desktop_img",
      "label": "Imagen Computador (Desktop) Slide 1"
    },
    {
      "type": "image_picker",
      "id": "slide1_mobile_img",
      "label": "Imagen Celular (Mobile) Slide 1"
    },
    {
      "type": "text",
      "id": "heading_line1",
      "label": "Slide 1 - Título línea 1",
      "default": "Mente sin límites con"
    },
    {
      "type": "text",
      "id": "heading_highlight",
      "label": "Slide 1 - Título destacado",
      "default": "Melena de León SI100"
    },
    {
      "type": "text",
      "id": "primary_btn_label",
      "label": "Slide 1 - Texto botón",
      "default": "Comprar Melena de León"
    },
    {
      "type": "url",
      "id": "primary_btn_url",
      "label": "Slide 1 - Enlace botón"
    },
    {
      "type": "header",
      "content": "Diapositiva 2 (Colasteel)"
    },
    {
      "type": "image_picker",
      "id": "slide2_desktop_img",
      "label": "Imagen Computador (Desktop) Slide 2"
    },
    {
      "type": "image_picker",
      "id": "slide2_mobile_img",
      "label": "Imagen Celular (Mobile) Slide 2"
    },
    {
      "type": "text",
      "id": "slide2_heading_line1",
      "label": "Slide 2 - Título línea 1",
      "default": "Vitalidad y movimiento con"
    },
    {
      "type": "text",
      "id": "slide2_heading_highlight",
      "label": "Slide 2 - Título destacado",
      "default": "Colasteel Cloruro de Magnesio"
    },
    {
      "type": "text",
      "id": "slide2_btn_label",
      "label": "Slide 2 - Texto botón",
      "default": "Comprar Colasteel"
    },
    {
      "type": "url",
      "id": "slide2_btn_url",
      "label": "Slide 2 - Enlace botón"
    },
    {
      "type": "header",
      "content": "Diapositiva 3 (Combos / Inositol & Colágeno)"
    },
    {
      "type": "image_picker",
      "id": "slide3_desktop_img",
      "label": "Imagen Computador (Desktop) Slide 3"
    },
    {
      "type": "image_picker",
      "id": "slide3_mobile_img",
      "label": "Imagen Celular (Mobile) Slide 3"
    },
    {
      "type": "text",
      "id": "slide3_heading_line1",
      "label": "Slide 3 - Título línea 1",
      "default": "Equilibrio, descanso y belleza con"
    },
    {
      "type": "text",
      "id": "slide3_heading_highlight",
      "label": "Slide 3 - Título destacado",
      "default": "Inositol & Colágeno Marino"
    },
    {
      "type": "text",
      "id": "slide3_btn_label",
      "label": "Slide 3 - Texto botón",
      "default": "Ver Productos"
    },
    {
      "type": "url",
      "id": "slide3_btn_url",
      "label": "Slide 3 - Enlace botón"
    }
  ],
  "presets": [
    {
      "name": "Hero Banner Principal"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/hero-banner.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated hero-banner.liquid")

def upgrade_featured_collection():
    content = """<!-- LO MÁS VENDIDO -->
{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .bestsellers-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<section class="bestsellers-section" {{ section.shopify_attributes }}>
  <div class="section-header">
    {% if section.settings.heading != blank %}
      <h2>{{ section.settings.heading }}</h2>
    {% endif %}
    {% if section.settings.subheading != blank %}
      <p>{{ section.settings.subheading }}</p>
    {% endif %}
  </div>

  <div class="products-grid">
    {% assign target_collection = collections[section.settings.collection] %}
    {% if target_collection == blank or target_collection.products_count == 0 %}
      {% assign target_collection = collections['promociones'] %}
    {% endif %}
    {% if target_collection == blank or target_collection.products_count == 0 %}
      {% assign target_collection = collections['bebidas-funcionales-y-suplementos-naturales-para-el-bienestar-diario'] %}
    {% endif %}

    {% if target_collection != blank and target_collection.products_count > 0 %}
      {% for product in target_collection.products limit: section.settings.products_to_show %}
        {% assign first_var = product.selected_or_first_available_variant %}
        {% assign v_raw = first_var.price | divided_by: 100 %}
        {% assign v_old_raw = first_var.compare_at_price | default: 0 | divided_by: 100 %}
        {% if product.handle contains 'cannabi' or product.handle contains 'canabi' %}
          {% assign prod_price_cop = 77231 %}
          {% assign prod_old_cop = 85000 %}
        {% elsif product.handle contains 'serum' %}
          {% assign prod_price_cop = 118405 %}
          {% assign prod_old_cop = 130000 %}
        {% elsif product.handle contains 'cloruro' or product.handle contains 'colasteel' or product.handle contains 'colageno' or product.handle contains 'citrato' %}
          {% assign prod_price_cop = 101031 %}
          {% assign prod_old_cop = 127500 %}
        {% elsif first_var.taxable %}
          {% assign prod_price_cop = v_raw | times: 119 | divided_by: 100 %}
          {% assign prod_old_cop = v_old_raw | times: 119 | divided_by: 100 %}
        {% else %}
          {% assign prod_price_cop = v_raw %}
          {% assign prod_old_cop = v_old_raw %}
        {% endif %}
        <article class="product-card" onclick="window.location.href='{{ product.url }}'" style="cursor: pointer;">
          <div class="product-img-box">
            {% if product.featured_image %}
              <img src="{{ product.featured_image | image_url: width: 500 }}" alt="{{ product.title | escape }}" width="500" height="500" loading="lazy" decoding="async">
            {% else %}
              <img src="{{ 'melena_x_1_IA-removebg-preview.png' | asset_url }}" alt="{{ product.title | escape }}" width="1080" height="1080" loading="lazy" decoding="async">
            {% endif %}
          </div>
          <h3 class="product-title">{{ product.title }}</h3>
          <p class="product-subtitle">{{ product.type | default: 'Fórmula Exclusiva World TV' }}</p>
          <div class="product-bottom">
            <div class="product-price">{{ prod_price_cop | times: 100 | money }}</div>
            <button class="add-btn" type="button"
                    onclick="event.stopPropagation(); WTVCart.addItem({
                      id: '{{ product.handle }}-{{ first_var.id }}',
                      variantId: {{ first_var.id }},
                      title: {{ product.title | json | escape }},
                      packTitle: {{ first_var.title | json | escape }},
                      price: {{ prod_price_cop }},
                      oldPrice: {{ prod_old_cop | default: 0 }},
                      image: '{% if product.featured_image %}{{ product.featured_image | image_url: width: 300 }}{% else %}{{ 'melena_x_1_IA-removebg-preview.png' | asset_url }}{% endif %}'
                    }, true);">
              {{ section.settings.btn_text | default: 'Añadir +' }}
            </button>
          </div>
        </article>
      {% endfor %}
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Lo Más Vendido",
  "settings": [
    {
      "type": "text",
      "id": "heading",
      "label": "Título de la Sección",
      "default": "LO MÁS VENDIDO"
    },
    {
      "type": "text",
      "id": "subheading",
      "label": "Subtítulo de la Sección",
      "default": "Fórmulas seleccionadas por miles de colombianos para su bienestar diario."
    },
    {
      "type": "collection",
      "id": "collection",
      "label": "Colección de Productos"
    },
    {
      "type": "range",
      "id": "products_to_show",
      "min": 2,
      "max": 12,
      "step": 1,
      "default": 4,
      "label": "Cantidad de productos a mostrar"
    },
    {
      "type": "text",
      "id": "btn_text",
      "label": "Texto del Botón",
      "default": "Añadir +"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "Lo Más Vendido"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/featured-collection.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated featured-collection.liquid")

def upgrade_relax_vision():
    content = """<!-- COLECCIÓN RELAX VISION -->
{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .vision-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<section class="vision-section" {{ section.shopify_attributes }}>
  <div class="vision-container">
    <div>
      {% if section.settings.tag != blank %}
        <span class="pill-badge" style="margin-bottom:12px; display:inline-block;">{{ section.settings.tag }}</span>
      {% endif %}
      {% if section.settings.heading != blank %}
        <h2 class="vision-title">{{ section.settings.heading }}</h2>
      {% endif %}
      {% if section.settings.description != blank %}
        <p style="color: var(--text-muted); margin-bottom: 20px; line-height: 1.6;">{{ section.settings.description }}</p>
      {% endif %}

      <div class="models-label">{{ section.settings.models_label | default: 'MODELOS DISPONIBLES EN LA COLECCIÓN:' }}</div>

      <div class="models-box">
        {% if section.settings.m1_name != blank %}
          {% assign m1_img = section.settings.m1_thumb | image_url: width: 300 %}
          {% if section.settings.m1_thumb == blank %}{% assign m1_img = 'gafas_premium.png' | asset_url %}{% endif %}
          <div class="model-item active"
               data-img="{% if section.settings.m1_full_img != blank %}{{ section.settings.m1_full_img | image_url: width: 900 }}{% else %}{{ 'realx_vision_premuim_uso.webp' | asset_url }}{% endif %}"
               data-title="{{ section.settings.m1_name }}"
               data-desc="{{ section.settings.m1_desc }}"
               data-price="{{ section.settings.m1_price_val | default: 217651 }}"
               data-url="{{ section.settings.m1_url | default: '/products/relax-vision-premium-gafas-con-filtro-uv-400-antirreflejo-y-proteccion-visual-world-tv-copia' }}">
            <div class="model-img-thumb">
              <img src="{{ m1_img }}" alt="{{ section.settings.m1_name }}" width="500" height="500" loading="lazy" decoding="async">
            </div>
            <span>{{ section.settings.m1_name }}</span>
          </div>
        {% endif %}

        {% if section.settings.m2_name != blank %}
          {% assign m2_img = section.settings.m2_thumb | image_url: width: 300 %}
          {% if section.settings.m2_thumb == blank %}{% assign m2_img = 'gafas_clasicas.png' | asset_url %}{% endif %}
          <div class="model-item"
               data-img="{% if section.settings.m2_full_img != blank %}{{ section.settings.m2_full_img | image_url: width: 900 }}{% else %}{{ 'clasicas_en_uso.webp' | asset_url }}{% endif %}"
               data-title="{{ section.settings.m2_name }}"
               data-desc="{{ section.settings.m2_desc }}"
               data-price="{{ section.settings.m2_price_val | default: 202181 }}"
               data-url="{{ section.settings.m2_url | default: '/products/relax-vision-clasicas-lentes-de-proteccion-visual' }}">
            <div class="model-img-thumb">
              <img src="{{ m2_img }}" alt="{{ section.settings.m2_name }}" width="500" height="500" loading="lazy" decoding="async">
            </div>
            <span>{{ section.settings.m2_name }}</span>
          </div>
        {% endif %}

        {% if section.settings.m3_name != blank %}
          {% assign m3_img = section.settings.m3_thumb | image_url: width: 300 %}
          {% if section.settings.m3_thumb == blank %}{% assign m3_img = 'gafas_chromax.png' | asset_url %}{% endif %}
          <div class="model-item"
               data-img="{% if section.settings.m3_full_img != blank %}{{ section.settings.m3_full_img | image_url: width: 900 }}{% else %}{{ 'cromax_uso_pareja.webp' | asset_url }}{% endif %}"
               data-title="{{ section.settings.m3_name }}"
               data-desc="{{ section.settings.m3_desc }}"
               data-price="{{ section.settings.m3_price_val | default: 231931 }}"
               data-url="{{ section.settings.m3_url | default: '/products/relax-vision-premium-gafas-con-filtro-azul-uv-400-y-antirreflejo-world-tv-copia' }}">
            <div class="model-img-thumb">
              <img src="{{ m3_img }}" alt="{{ section.settings.m3_name }}" width="500" height="500" loading="lazy" decoding="async">
            </div>
            <span>{{ section.settings.m3_name }}</span>
          </div>
        {% endif %}

        {% if section.settings.m4_name != blank %}
          {% assign m4_img = section.settings.m4_thumb | image_url: width: 300 %}
          {% if section.settings.m4_thumb == blank %}{% assign m4_img = 'gafas_sky.png' | asset_url %}{% endif %}
          <div class="model-item"
               data-img="{% if section.settings.m4_full_img != blank %}{{ section.settings.m4_full_img | image_url: width: 900 }}{% else %}{{ 'SKY_uso.webp' | asset_url }}{% endif %}"
               data-title="{{ section.settings.m4_name }}"
               data-desc="{{ section.settings.m4_desc }}"
               data-price="{{ section.settings.m4_price_val | default: 206900 }}"
               data-url="{{ section.settings.m4_url | default: '/products/relax-vision-sky-gafas-con-filtro-azul-uv-400-y-antirreflejo-world-tv' }}">
            <div class="model-img-thumb">
              <img src="{{ m4_img }}" alt="{{ section.settings.m4_name }}" width="500" height="500" loading="lazy" decoding="async">
            </div>
            <span>{{ section.settings.m4_name }}</span>
          </div>
        {% endif %}
      </div>

      <div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center;">
        {% if section.settings.buy_btn_label != blank %}
          <button type="button" class="btn-primary" style="border: none; cursor: pointer;" onclick="WTVCart.addSelectedVisionModel()">
            {{ section.settings.buy_btn_label }}
          </button>
        {% endif %}
        {% if section.settings.btn_label != blank %}
          <a href="{{ section.settings.btn_url | default: '/collections/lentes-para-descanso-visual-y-proteccion-de-pantallas' }}" class="btn-dark" style="margin-top: 0;">
            {{ section.settings.btn_label }}
          </a>
        {% endif %}
      </div>
    </div>

    <div class="vision-image-card">
      {% assign main_vis_img = section.settings.showcase_img | image_url: width: 1080 %}
      {% if section.settings.showcase_img == blank %}{% assign main_vis_img = 'realx_vision_premuim_uso_hombre.webp' | asset_url %}{% endif %}
      <img id="mainVisionImg" src="{{ main_vis_img }}" alt="Modelo Gafas Relax Vision" width="1080" height="1080" loading="lazy" decoding="async">
      <div class="vision-img-caption">
        <strong id="mainVisionTitle">{{ section.settings.showcase_title | default: 'Relax Vision Premium' }}</strong>
        <span id="mainVisionDesc">{{ section.settings.showcase_desc | default: 'Filtro Luz Azul + Protección UV400 Avanzada' }}</span>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "Colección Relax Vision",
  "settings": [
    {
      "type": "text",
      "id": "tag",
      "label": "Etiqueta Superior",
      "default": "COLECCIÓN RELAX VISION"
    },
    {
      "type": "text",
      "id": "heading",
      "label": "Título Principal",
      "default": "Protección Total para tu Visión y Descanso"
    },
    {
      "type": "textarea",
      "id": "description",
      "label": "Descripción",
      "default": "Lentes especializados con filtro azul, protección UV 400 y tecnología antirreflejo diseñados para aliviar la fatiga ocular frente a pantallas."
    },
    {
      "type": "text",
      "id": "models_label",
      "label": "Etiqueta Lista de Modelos",
      "default": "MODELOS DISPONIBLES EN LA COLECCIÓN:"
    },
    {
      "type": "header",
      "content": "Modelo 1 (Premium)"
    },
    {
      "type": "text",
      "id": "m1_name",
      "label": "Nombre Modelo 1",
      "default": "Premium"
    },
    {
      "type": "text",
      "id": "m1_desc",
      "label": "Descripción Modelo 1",
      "default": "Filtro Luz Azul + Protección UV400 Avanzada • $217.651 COP"
    },
    {
      "type": "text",
      "id": "m1_price_val",
      "label": "Precio Numérico COP Modelo 1",
      "default": "217651"
    },
    {
      "type": "image_picker",
      "id": "m1_thumb",
      "label": "Miniatura Modelo 1"
    },
    {
      "type": "image_picker",
      "id": "m1_full_img",
      "label": "Foto en Uso Modelo 1"
    },
    {
      "type": "url",
      "id": "m1_url",
      "label": "Enlace Producto Modelo 1"
    },
    {
      "type": "header",
      "content": "Modelo 2 (Clásicas)"
    },
    {
      "type": "text",
      "id": "m2_name",
      "label": "Nombre Modelo 2",
      "default": "Clásicas"
    },
    {
      "type": "text",
      "id": "m2_desc",
      "label": "Descripción Modelo 2",
      "default": "Filtro Antirreflejo + Luz Azul • $202.181 COP"
    },
    {
      "type": "text",
      "id": "m2_price_val",
      "label": "Precio Numérico COP Modelo 2",
      "default": "202181"
    },
    {
      "type": "image_picker",
      "id": "m2_thumb",
      "label": "Miniatura Modelo 2"
    },
    {
      "type": "image_picker",
      "id": "m2_full_img",
      "label": "Foto en Uso Modelo 2"
    },
    {
      "type": "url",
      "id": "m2_url",
      "label": "Enlace Producto Modelo 2"
    },
    {
      "type": "header",
      "content": "Modelo 3 (Chromax)"
    },
    {
      "type": "text",
      "id": "m3_name",
      "label": "Nombre Modelo 3",
      "default": "Chromax"
    },
    {
      "type": "text",
      "id": "m3_desc",
      "label": "Descripción Modelo 3",
      "default": "Protección UV400 y Contraste Mejorado • $231.931 COP"
    },
    {
      "type": "text",
      "id": "m3_price_val",
      "label": "Precio Numérico COP Modelo 3",
      "default": "231931"
    },
    {
      "type": "image_picker",
      "id": "m3_thumb",
      "label": "Miniatura Modelo 3"
    },
    {
      "type": "image_picker",
      "id": "m3_full_img",
      "label": "Foto en Uso Modelo 3"
    },
    {
      "type": "url",
      "id": "m3_url",
      "label": "Enlace Producto Modelo 3"
    },
    {
      "type": "header",
      "content": "Modelo 4 (Sky)"
    },
    {
      "type": "text",
      "id": "m4_name",
      "label": "Nombre Modelo 4",
      "default": "Sky"
    },
    {
      "type": "text",
      "id": "m4_desc",
      "label": "Descripción Modelo 4",
      "default": "Filtro Azul y Diseño Liviano • $206.900 COP"
    },
    {
      "type": "text",
      "id": "m4_price_val",
      "label": "Precio Numérico COP Modelo 4",
      "default": "206900"
    },
    {
      "type": "image_picker",
      "id": "m4_thumb",
      "label": "Miniatura Modelo 4"
    },
    {
      "type": "image_picker",
      "id": "m4_full_img",
      "label": "Foto en Uso Modelo 4"
    },
    {
      "type": "url",
      "id": "m4_url",
      "label": "Enlace Producto Modelo 4"
    },
    {
      "type": "header",
      "content": "Foto Destacada Lateral"
    },
    {
      "type": "image_picker",
      "id": "showcase_img",
      "label": "Imagen Destacada Inicial"
    },
    {
      "type": "text",
      "id": "showcase_title",
      "label": "Título Imagen Inicial",
      "default": "Relax Vision Premium"
    },
    {
      "type": "text",
      "id": "showcase_desc",
      "label": "Subtítulo Imagen Inicial",
      "default": "Filtro Luz Azul + Protección UV400 Avanzada"
    },
    {
      "type": "header",
      "content": "Botones de Acción"
    },
    {
      "type": "text",
      "id": "buy_btn_label",
      "label": "Texto Botón Comprar Modelo",
      "default": "COMPRAR MODELO SELECCIONADO"
    },
    {
      "type": "text",
      "id": "btn_label",
      "label": "Texto Botón Explorar Todo",
      "default": "VER LOS 5 MODELOS"
    },
    {
      "type": "url",
      "id": "btn_url",
      "label": "Enlace Botón Explorar Todo"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "Colección Relax Vision"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/relax-vision.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated relax-vision.liquid")

def upgrade_kits_combos():
    content = """<!-- 7. KITS Y COMBOS -->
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
    <!-- KIT 1 -->
    {% if section.settings.kit_1_title != blank %}
      <div class="kit-card" id="kitCard1" onclick="WTVCart.highlightKitCard('kitCard1')" style="cursor: pointer; position: relative;">
        <div class="kit-image-box">
          {% if section.settings.kit_1_image != blank %}
            <img src="{{ section.settings.kit_1_image | image_url: width: 900 }}" alt="{{ section.settings.kit_1_title }}" width="900" height="600" loading="lazy" decoding="async">
          {% else %}
            <img src="{{ 'colasteel_melena.jpeg' | asset_url }}" alt="Kit Vitalidad Diaria" width="2528" height="1696" loading="lazy" decoding="async">
          {% endif %}
        </div>
        <div class="kit-info">
          {% if section.settings.kit_1_badge != blank %}
            <span class="pill-badge">
              <svg class="inline-icon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>
              {{ section.settings.kit_1_badge }}
            </span>
          {% endif %}
          <h3>{{ section.settings.kit_1_title }}</h3>
          {% if section.settings.kit_1_desc != blank %}
            <p>{{ section.settings.kit_1_desc }}</p>
          {% endif %}
          <div class="kit-price">
            {% if section.settings.kit_1_old_price != blank %}
              <del>{{ section.settings.kit_1_old_price }}</del>
            {% endif %}
            {{ section.settings.kit_1_price | default: '$179.800 COP' }}
          </div>
          <div class="kit-actions">
            <button type="button" class="btn-primary btn-pay-now-main kit-buy-btn"
                    onclick="event.stopPropagation(); WTVCart.selectAndAddKit('kitCard1', {
                      id: 'kit-vitalidad-diaria',
                      variantId: 46782984552686,
                      extraVariantId: 46764428198062,
                      title: 'Kit Vitalidad Diaria (Colasteel + Melena de León)',
                      packTitle: 'Pack Bienestar Total',
                      price: 179800,
                      oldPrice: 227000,
                      image: '{% if section.settings.kit_1_image != blank %}{{ section.settings.kit_1_image | image_url: width: 300 }}{% else %}{{ 'colasteel_melena.jpeg' | asset_url }}{% endif %}'
                    }, true, 'online')">
              {{ section.settings.kit_1_btn_text | default: 'COMPRAR AHORA' }}
            </button>
            <button type="button" class="btn-secondary kit-cart-btn" aria-label="Agregar al carrito" title="Agregar al carrito"
                    onclick="event.stopPropagation(); WTVCart.selectAndAddKit('kitCard1', {
                      id: 'kit-vitalidad-diaria',
                      variantId: 46782984552686,
                      extraVariantId: 46764428198062,
                      title: 'Kit Vitalidad Diaria (Colasteel + Melena de León)',
                      packTitle: 'Pack Bienestar Total',
                      price: 179800,
                      oldPrice: 227000,
                      image: '{% if section.settings.kit_1_image != blank %}{{ section.settings.kit_1_image | image_url: width: 300 }}{% else %}{{ 'colasteel_melena.jpeg' | asset_url }}{% endif %}'
                    }, false)">
              <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24" aria-hidden="true">
                <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path>
                <line x1="3" y1="6" x2="21" y2="6"></line>
                <path d="M16 10a4 4 0 0 1-8 0"></path>
              </svg>
            </button>
          </div>
        </div>
      </div>
    {% endif %}

    <!-- KIT 2 -->
    {% if section.settings.kit_2_title != blank %}
      <div class="kit-card" id="kitCard2" onclick="WTVCart.highlightKitCard('kitCard2')" style="cursor: pointer; position: relative;">
        <div class="kit-image-box">
          {% if section.settings.kit_2_image != blank %}
            <img src="{{ section.settings.kit_2_image | image_url: width: 900 }}" alt="{{ section.settings.kit_2_title }}" width="900" height="600" loading="lazy" decoding="async">
          {% else %}
            <img src="{{ 'inositol_clasicas.jpeg' | asset_url }}" alt="Kit Descanso y Claridad" width="2528" height="1696" loading="lazy" decoding="async">
          {% endif %}
        </div>
        <div class="kit-info">
          {% if section.settings.kit_2_badge != blank %}
            <span class="pill-badge">
              <svg class="inline-icon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>
              {{ section.settings.kit_2_badge }}
            </span>
          {% endif %}
          <h3>{{ section.settings.kit_2_title }}</h3>
          {% if section.settings.kit_2_desc != blank %}
            <p>{{ section.settings.kit_2_desc }}</p>
          {% endif %}
          <div class="kit-price">
            {% if section.settings.kit_2_old_price != blank %}
              <del>{{ section.settings.kit_2_old_price }}</del>
            {% endif %}
            {{ section.settings.kit_2_price | default: '$219.800 COP' }}
          </div>
          <div class="kit-actions">
            <button type="button" class="btn-primary btn-pay-now-main kit-buy-btn"
                    onclick="event.stopPropagation(); WTVCart.selectAndAddKit('kitCard2', {
                      id: 'kit-descanso-claridad',
                      variantId: 47972060758190,
                      extraVariantId: 46410573086894,
                      title: 'Kit Descanso & Claridad (Inositol + Gafas Clásicas)',
                      packTitle: 'Pack Visión y Mente',
                      price: 219800,
                      oldPrice: 264800,
                      image: '{% if section.settings.kit_2_image != blank %}{{ section.settings.kit_2_image | image_url: width: 300 }}{% else %}{{ 'inositol_clasicas.jpeg' | asset_url }}{% endif %}'
                    }, true, 'online')">
              {{ section.settings.kit_2_btn_text | default: 'COMPRAR AHORA' }}
            </button>
            <button type="button" class="btn-secondary kit-cart-btn" aria-label="Agregar al carrito" title="Agregar al carrito"
                    onclick="event.stopPropagation(); WTVCart.selectAndAddKit('kitCard2', {
                      id: 'kit-descanso-claridad',
                      variantId: 47972060758190,
                      extraVariantId: 46410573086894,
                      title: 'Kit Descanso & Claridad (Inositol + Gafas Clásicas)',
                      packTitle: 'Pack Visión y Mente',
                      price: 219800,
                      oldPrice: 264800,
                      image: '{% if section.settings.kit_2_image != blank %}{{ section.settings.kit_2_image | image_url: width: 300 }}{% else %}{{ 'inositol_clasicas.jpeg' | asset_url }}{% endif %}'
                    }, false)">
              <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24" aria-hidden="true">
                <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path>
                <line x1="3" y1="6" x2="21" y2="6"></line>
                <path d="M16 10a4 4 0 0 1-8 0"></path>
              </svg>
            </button>
          </div>
        </div>
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Kits y Combos Ahorro",
  "settings": [
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "ARMA TU TRATAMIENTO Y AHORRA"
    },
    {
      "type": "text",
      "id": "subtitle",
      "label": "Subtítulo Sección",
      "default": "Combina nuestras mejores fórmulas y asegura tu bienestar al mejor precio."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    },
    {
      "type": "header",
      "content": "Kit 1"
    },
    {
      "type": "text",
      "id": "kit_1_badge",
      "label": "Badge Kit 1",
      "default": "Pack Vitalidad Total • Envío Gratis"
    },
    {
      "type": "text",
      "id": "kit_1_title",
      "label": "Título Kit 1",
      "default": "Kit Vitalidad Diaria"
    },
    {
      "type": "textarea",
      "id": "kit_1_desc",
      "label": "Descripción Kit 1",
      "default": "1x Melena de León SI100 + 1x Colasteel Cloruro de Magnesio para un soporte físico y mental completo."
    },
    {
      "type": "image_picker",
      "id": "kit_1_image",
      "label": "Imagen Kit 1"
    },
    {
      "type": "text",
      "id": "kit_1_old_price",
      "label": "Precio Anterior Kit 1",
      "default": "$227.000"
    },
    {
      "type": "text",
      "id": "kit_1_price",
      "label": "Precio Actual Kit 1",
      "default": "$179.800 COP"
    },
    {
      "type": "text",
      "id": "kit_1_btn_text",
      "label": "Texto Botón Kit 1",
      "default": "COMPRAR AHORA"
    },
    {
      "type": "url",
      "id": "kit_1_link",
      "label": "Enlace Kit 1"
    },
    {
      "type": "header",
      "content": "Kit 2"
    },
    {
      "type": "text",
      "id": "kit_2_badge",
      "label": "Badge Kit 2",
      "default": "Pack Enfoque Total • Envío Gratis"
    },
    {
      "type": "text",
      "id": "kit_2_title",
      "label": "Título Kit 2",
      "default": "Kit Descanso & Claridad"
    },
    {
      "type": "textarea",
      "id": "kit_2_desc",
      "label": "Descripción Kit 2",
      "default": "1x Inositol en Polvo + 1x Gafas Relax Vision Clásicas para cuidar tu mente y tus ojos."
    },
    {
      "type": "image_picker",
      "id": "kit_2_image",
      "label": "Imagen Kit 2"
    },
    {
      "type": "text",
      "id": "kit_2_old_price",
      "label": "Precio Anterior Kit 2",
      "default": "$264.800"
    },
    {
      "type": "text",
      "id": "kit_2_price",
      "label": "Precio Actual Kit 2",
      "default": "$219.800 COP"
    },
    {
      "type": "text",
      "id": "kit_2_btn_text",
      "label": "Texto Botón Kit 2",
      "default": "COMPRAR AHORA"
    },
    {
      "type": "url",
      "id": "kit_2_link",
      "label": "Enlace Kit 2"
    }
  ],
  "presets": [
    {
      "name": "Kits y Combos Ahorro"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/kits-combos.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated kits-combos.liquid")

def upgrade_outlet_banner():
    content = """<!-- 8. BANNER OUTLET MOLDEADORAS ROTATIVO -->
<section class="outlet-section" {{ section.shopify_attributes }}>
  {% assign s1_pc = section.settings.slide1_desktop_img | image_url: width: 1920 %}
  {% assign s1_mob = section.settings.slide1_mobile_img | image_url: width: 800 %}
  {% if section.settings.slide1_desktop_img == blank %}{% assign s1_pc = 'banner_outlet_slide_1.png' | asset_url %}{% endif %}
  {% if section.settings.slide1_mobile_img == blank %}{% assign s1_mob = 'banner_outlet_slide_1_mobile.png' | asset_url %}{% endif %}

  {% assign s2_pc = section.settings.slide2_desktop_img | image_url: width: 1920 %}
  {% assign s2_mob = section.settings.slide2_mobile_img | image_url: width: 800 %}
  {% if section.settings.slide2_desktop_img == blank %}{% assign s2_pc = 'banner_outlet_slide_2.png' | asset_url %}{% endif %}
  {% if section.settings.slide2_mobile_img == blank %}{% assign s2_mob = 'banner_outlet_slide_2_mobile.png' | asset_url %}{% endif %}

  <div class="outlet-banner" id="outletBannerSlider" data-autoplay="true" data-interval="5000">
    <div class="outlet-slides-track">
      <!-- SLIDE 1 -->
      <div class="outlet-slide active" data-slide-index="0">
        <div class="outlet-slide-bg"
             data-desktop-bg="{{ s1_pc }}"
             data-mobile-bg="{{ s1_mob }}"
             style="background-image: url('{{ s1_pc }}');">
        </div>
      </div>
      <!-- SLIDE 2 -->
      <div class="outlet-slide" data-slide-index="1">
        <div class="outlet-slide-bg"
             data-desktop-bg="{{ s2_pc }}"
             data-mobile-bg="{{ s2_mob }}"
             style="background-image: url('{{ s2_pc }}');">
        </div>
      </div>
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
        {% if section.settings.button_text != blank %}
          <a href="{{ section.settings.button_link | default: '/collections/outlet-prendas-moldeadoras-y-termicas' }}" class="outlet-btn">
            <span>{{ section.settings.button_text }}</span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
              <line x1="5" y1="12" x2="19" y2="12"></line>
              <polyline points="12 5 19 12 12 19"></polyline>
            </svg>
          </a>
        {% endif %}
      </div>
    </div>

    <!-- INDICADORES (DOTS) EN DESKTOP -->
    <div class="outlet-dots" aria-label="Navegación de diapositivas">
      <button type="button" class="outlet-dot active" data-slide="0" aria-label="Ir a diapositiva 1"></button>
      <button type="button" class="outlet-dot" data-slide="1" aria-label="Ir a diapositiva 2"></button>
    </div>

    <!-- FLECHAS DE NAVEGACIÓN LATERALES (SOLO MÓVIL) -->
    <button type="button" class="outlet-arrow outlet-arrow-prev" aria-label="Ver imagen anterior">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="15 18 9 12 15 6"></polyline>
      </svg>
    </button>
    <button type="button" class="outlet-arrow outlet-arrow-next" aria-label="Ver imagen siguiente">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="9 18 15 12 9 6"></polyline>
      </svg>
    </button>
  </div>
</section>

{% schema %}
{
  "name": "Banner Outlet Rotativo",
  "settings": [
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "OUTLET"
    },
    {
      "type": "text",
      "id": "subtitle",
      "label": "Subtítulo Opcional",
      "default": "Prendas moldeadoras y térmicas con descuento exclusivo"
    },
    {
      "type": "text",
      "id": "button_text",
      "label": "Texto del botón",
      "default": "Ver prendas"
    },
    {
      "type": "url",
      "id": "button_link",
      "label": "Enlace del botón"
    },
    {
      "type": "header",
      "content": "Diapositiva 1"
    },
    {
      "type": "image_picker",
      "id": "slide1_desktop_img",
      "label": "Imagen Computador Slide 1"
    },
    {
      "type": "image_picker",
      "id": "slide1_mobile_img",
      "label": "Imagen Celular Slide 1"
    },
    {
      "type": "header",
      "content": "Diapositiva 2"
    },
    {
      "type": "image_picker",
      "id": "slide2_desktop_img",
      "label": "Imagen Computador Slide 2"
    },
    {
      "type": "image_picker",
      "id": "slide2_mobile_img",
      "label": "Imagen Celular Slide 2"
    }
  ],
  "presets": [
    {
      "name": "Banner Outlet Rotativo"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/outlet-banner.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated outlet-banner.liquid")

def upgrade_testimonials():
    content = """<!-- 9. TESTIMONIOS -->
{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .reviews-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<section class="reviews-section" {{ section.shopify_attributes }}>
  <div class="section-header">
    {% if section.settings.title != blank %}
      <h2>{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.subtitle != blank %}
      <p>{{ section.settings.subtitle }}</p>
    {% endif %}
  </div>

  <div class="reviews-grid">
    {% if section.settings.r1_author != blank or section.settings.r1_text != blank %}
      <div class="review-card">
        <div class="review-stars">★★★★★</div>
        {% if section.settings.r1_text != blank %}
          <p class="review-text">"{{ section.settings.r1_text }}"</p>
        {% endif %}
        <div class="review-author">
          {{ section.settings.r1_author }}
          {% if section.settings.r1_city != blank %}
            <span>{{ section.settings.r1_city }} • Compra Verificada <svg class="verified-icon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg></span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.r2_author != blank or section.settings.r2_text != blank %}
      <div class="review-card">
        <div class="review-stars">★★★★★</div>
        {% if section.settings.r2_text != blank %}
          <p class="review-text">"{{ section.settings.r2_text }}"</p>
        {% endif %}
        <div class="review-author">
          {{ section.settings.r2_author }}
          {% if section.settings.r2_city != blank %}
            <span>{{ section.settings.r2_city }} • Compra Verificada <svg class="verified-icon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg></span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.r3_author != blank or section.settings.r3_text != blank %}
      <div class="review-card">
        <div class="review-stars">★★★★★</div>
        {% if section.settings.r3_text != blank %}
          <p class="review-text">"{{ section.settings.r3_text }}"</p>
        {% endif %}
        <div class="review-author">
          {{ section.settings.r3_author }}
          {% if section.settings.r3_city != blank %}
            <span>{{ section.settings.r3_city }} • Compra Verificada <svg class="verified-icon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg></span>
          {% endif %}
        </div>
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Testimonios",
  "settings": [
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "LO QUE DICEN NUESTROS CLIENTES"
    },
    {
      "type": "text",
      "id": "subtitle",
      "label": "Subtítulo",
      "default": "Miles de colombianos transformando su día a día con World TV."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    },
    {
      "type": "header",
      "content": "Testimonio 1"
    },
    {
      "type": "text",
      "id": "r1_author",
      "label": "Autor 1",
      "default": "Andrés R."
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad 1",
      "default": "Bucaramanga"
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Texto Testimonio 1",
      "default": "La Melena de León me cambió las mañanas en la oficina. Cero brain fog y un enfoque brutal."
    },
    {
      "type": "header",
      "content": "Testimonio 2"
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Autor 2",
      "default": "Camila M."
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad 2",
      "default": "Bogotá"
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Texto Testimonio 2",
      "default": "Las gafas Relax Vision me quitaron el dolor de cabeza frente al computador. El diseño se ve súper elegante."
    },
    {
      "type": "header",
      "content": "Testimonio 3"
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Autor 3",
      "default": "Esteban P."
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad 3",
      "default": "Medellín"
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Texto Testimonio 3",
      "default": "El cloruro de magnesio sabe delicioso y se nota la calidad. Lo mejor es que pude pagar contraentrega."
    }
  ],
  "presets": [
    {
      "name": "Testimonios"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/testimonials.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated testimonials.liquid")

upgrade_trust_badges()
upgrade_hero_banner()
upgrade_featured_collection()
upgrade_relax_vision()
upgrade_kits_combos()
upgrade_outlet_banner()
upgrade_testimonials()

