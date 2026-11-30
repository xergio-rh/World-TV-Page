import os

def create_inositol_sections():
    # 1. ino-header.liquid
    ino_header = '''{%- style -%}
  {% if section.settings.nav_bg != blank %}
    #shopify-section-{{ section.id }} .ino-landing-nav { background-color: {{ section.settings.nav_bg }} !important; }
  {% endif %}
  {% if section.settings.ticker_bg != blank %}
    #shopify-section-{{ section.id }} .ino-marquee-strip { background: {{ section.settings.ticker_bg }} !important; }
  {% endif %}
  {% if section.settings.ticker_text_color != blank %}
    #shopify-section-{{ section.id }} .ino-marquee-strip { color: {{ section.settings.ticker_text_color }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ino-nav-cta-btn { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_color != blank %}
    #shopify-section-{{ section.id }} .ino-nav-cta-btn { color: {{ section.settings.btn_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 1. BARRA SUPERIOR DE ANUNCIO CON TICKER CONTINUO -->
<div class="ino-marquee-strip ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-marquee-track">
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
      <span>{{ section.settings.ticker_1 | default: 'DESPACHO PRIORITARIO HOY EN 24-48H' }}</span>
    </div>
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <span>{{ section.settings.ticker_2 | default: 'REGISTRO SANITARIO INVIMA OFICIAL' }}</span>
    </div>
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
      <span>{{ section.settings.ticker_3 | default: 'ENVÍO 100% GRATIS A TODA COLOMBIA' }}</span>
    </div>
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      <span>{{ section.settings.ticker_4 | default: 'PAGAS AL RECIBIR EN EFECTIVO EN CASA' }}</span>
    </div>

    <!-- Duplicado para loop infinito fluido -->
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
      <span>{{ section.settings.ticker_1 | default: 'DESPACHO PRIORITARIO HOY EN 24-48H' }}</span>
    </div>
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <span>{{ section.settings.ticker_2 | default: 'REGISTRO SANITARIO INVIMA OFICIAL' }}</span>
    </div>
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
      <span>{{ section.settings.ticker_3 | default: 'ENVÍO 100% GRATIS A TODA COLOMBIA' }}</span>
    </div>
    <div class="ino-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      <span>{{ section.settings.ticker_4 | default: 'PAGAS AL RECIBIR EN EFECTIVO EN CASA' }}</span>
    </div>
  </div>
</div>

<!-- NAVEGACIÓN PRINCIPAL LANDING -->
<nav class="ino-landing-nav ino-inositol-section" {{ section.shopify_attributes }}>
  <a href="/" class="ino-nav-logo" aria-label="World TV Colombia">
    {% if section.settings.logo != blank %}
      <img src="{{ section.settings.logo | image_url: width: 300 }}" alt="{{ shop.name }}" width="150" height="42" loading="eager">
    {% else %}
      <img src="{{ 'logo-white-text.png' | asset_url }}" alt="World TV Colombia" width="150" height="42" loading="eager">
    {% endif %}
  </a>

  <div class="ino-nav-trust-pill">
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
    <span>{{ section.settings.trust_badge | default: 'Fórmula Hormonal Certificada' }}</span>
  </div>

  <button type="button" class="ino-nav-cta-btn" onclick="openInositolModal('47972060758190', 94900, '1 Frasco (450g)')">
    <span>{{ section.settings.cta_text | default: 'PEDIR CONTRAENTREGA' }}</span>
  </button>
</nav>

{% schema %}
{
  "name": "1. Header y Ticker",
  "settings": [
    {
      "type": "header",
      "content": "📢 Ticker Superior"
    },
    {
      "type": "text",
      "id": "ticker_1",
      "label": "Mensaje 1",
      "default": "DESPACHO PRIORITARIO HOY EN 24-48H"
    },
    {
      "type": "text",
      "id": "ticker_2",
      "label": "Mensaje 2",
      "default": "REGISTRO SANITARIO INVIMA OFICIAL"
    },
    {
      "type": "text",
      "id": "ticker_3",
      "label": "Mensaje 3",
      "default": "ENVÍO 100% GRATIS A TODA COLOMBIA"
    },
    {
      "type": "text",
      "id": "ticker_4",
      "label": "Mensaje 4",
      "default": "PAGAS AL RECIBIR EN EFECTIVO EN CASA"
    },
    {
      "type": "header",
      "content": "🧭 Barra de Navegación"
    },
    {
      "type": "image_picker",
      "id": "logo",
      "label": "Logo Personalizado"
    },
    {
      "type": "text",
      "id": "trust_badge",
      "label": "Sello de Confianza",
      "default": "Fórmula Hormonal Certificada"
    },
    {
      "type": "text",
      "id": "cta_text",
      "label": "Texto Botón CTA",
      "default": "PEDIR CONTRAENTREGA"
    },
    {
      "type": "header",
      "content": "🎨 Colores"
    },
    {
      "type": "color",
      "id": "ticker_bg",
      "label": "Color Fondo Ticker"
    },
    {
      "type": "color",
      "id": "ticker_text_color",
      "label": "Color Texto Ticker"
    },
    {
      "type": "color",
      "id": "nav_bg",
      "label": "Color Fondo Navegación"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón CTA"
    },
    {
      "type": "color",
      "id": "btn_color",
      "label": "Color Texto Botón CTA"
    }
  ],
  "presets": [
    {
      "name": "1. Header y Ticker"
    }
  ]
}
{% endschema %}
'''

    # 2. ino-hero.liquid
    ino_hero = '''{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .ino-hero-section { background-color: {{ section.settings.hero_bg }} !important; }
  {% endif %}
  {% if section.settings.headline_color != blank %}
    #shopify-section-{{ section.id }} .ino-hero-headline { color: {{ section.settings.headline_color }} !important; }
  {% endif %}
  {% if section.settings.accent_rose_color != blank %}
    #shopify-section-{{ section.id }} .ino-hero-headline span.ino-accent-rose { color: {{ section.settings.accent_rose_color }} !important; }
  {% endif %}
  {% if section.settings.headline_size != blank %}
    #shopify-section-{{ section.id }} .ino-hero-headline { font-size: {{ section.settings.headline_size }}px !important; }
  {% endif %}
  {% if section.settings.subheadline_size != blank %}
    #shopify-section-{{ section.id }} .ino-hero-subheadline { font-size: {{ section.settings.subheadline_size }}px !important; }
  {% endif %}
  {% if section.settings.subheadline_color != blank %}
    #shopify-section-{{ section.id }} .ino-hero-subheadline { color: {{ section.settings.subheadline_color }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .ino-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
  {% if section.settings.hero_img_max_width != blank %}
    #shopify-section-{{ section.id }} .ino-main-product-img { max-width: {{ section.settings.hero_img_max_width }}px !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ino-btn-cta-master { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_text_color != blank %}
    #shopify-section-{{ section.id }} .ino-btn-cta-master { color: {{ section.settings.btn_text_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="ino-hero-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="ino-hero-visual">
      <div class="ino-visual-glow"></div>
      
      <div class="ino-badge-floating top-left">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
        <span>{{ section.settings.hero_badge_left | default: 'Fórmula en Polvo · 450g' }}</span>
      </div>

      {% if section.settings.hero_image != blank %}
        <img id="inoHeroImg" class="ino-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Inositol en Polvo Orebitol' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="inoHeroImg" class="ino-main-product-img" src="{{ 'inositol_x1.png' | asset_url }}" alt="Inositol en Polvo Orebitol" width="823" height="823" loading="eager">
      {% endif %}

      <div class="ino-badge-floating bottom-right">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        <span>{{ section.settings.hero_badge_right | default: 'Pagas Solo al Recibir' }}</span>
      </div>
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="ino-hero-copy">
      <div class="ino-rating-proof">
        <div class="ino-stars-svg-row">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </div>
        <span class="ino-rating-text">{{ section.settings.hero_rating_text | default: '4.9/5 · Más de 6.700 mujeres satisfechas' }}</span>
        <span class="ino-verified-pill">{{ section.settings.hero_verified_tag | default: 'Verificado' }}</span>
      </div>

      <h1 class="ino-hero-headline">
        {{ section.settings.hero_headline | default: 'Equilibra tus hormonas, calma la ansiedad y <span class="ino-accent-rose">frena los antojos de azúcar</span>' }}
      </h1>

      <p class="ino-hero-subheadline">
        {{ section.settings.hero_subheadline | default: 'Fórmula micro-pulverizada con <strong>Inositol puro, Biotina, Ácido Fólico y Vitamina B12</strong>. Diseñado para regular tu ciclo, mejorar la sensibilidad a la insulina y devolverte la serenidad natural.' }}
      </p>

      <!-- CAJA DE OFERTA DE LANZAMIENTO (PRECIO BASE: 1 UNIDAD $94.900) -->
      <div class="ino-offer-launch-box">
        <div class="ino-price-row">
          <span class="ino-price-current">
            {{ section.settings.hero_price | default: '$94.900' }}
            <small>COP</small>
          </span>
          <span class="ino-price-old">{{ section.settings.hero_old_price | default: '$118.000' }}</span>
          <span class="ino-discount-tag">{{ section.settings.hero_discount_tag | default: 'AHORRA $23.100 · 1 FRASCO' }}</span>
        </div>

        <div class="ino-offer-meta-row">
          <span class="ino-meta-item">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
            {{ section.settings.hero_meta_shipping | default: 'Envío Gratis a Colombia' }}
          </span>
          <span class="ino-meta-item">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
            {{ section.settings.hero_meta_cod | default: 'Pagas al Recibir en Casa' }}
          </span>
        </div>

        <button type="button" class="ino-btn-cta-master" onclick="openInositolModal('{{ section.settings.default_variant_id | default: '47972060758190' }}', 94900, '1 Frasco (450g)')">
          <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
          <span>{{ section.settings.hero_cta_text | default: 'PEDIR AHORA · PAGO CONTRAENTREGA' }}</span>
        </button>
      </div>

    </div>

  </div>
</section>

{% schema %}
{
  "name": "2. Hero Principal",
  "settings": [
    {
      "type": "header",
      "content": "🖼️ Imagen y Badges"
    },
    {
      "type": "image_picker",
      "id": "hero_image",
      "label": "Imagen Principal del Producto"
    },
    {
      "type": "range",
      "id": "hero_img_max_width",
      "min": 250,
      "max": 500,
      "step": 10,
      "unit": "px",
      "label": "Ancho Máximo Imagen PC",
      "default": 380
    },
    {
      "type": "text",
      "id": "hero_badge_left",
      "label": "Badge Flotante Izquierdo",
      "default": "Fórmula en Polvo · 450g"
    },
    {
      "type": "text",
      "id": "hero_badge_right",
      "label": "Badge Flotante Derecho",
      "default": "Pagas Solo al Recibir"
    },
    {
      "type": "header",
      "content": "✍️ Textos y Titulares"
    },
    {
      "type": "text",
      "id": "hero_rating_text",
      "label": "Texto de Reseñas",
      "default": "4.9/5 · Más de 6.700 mujeres satisfechas"
    },
    {
      "type": "text",
      "id": "hero_verified_tag",
      "label": "Etiqueta Verificado",
      "default": "Verificado"
    },
    {
      "type": "text",
      "id": "hero_headline",
      "label": "Titular Principal (HTML)",
      "default": "Equilibra tus hormonas, calma la ansiedad y <span class=\"ino-accent-rose\">frena los antojos de azúcar</span>"
    },
    {
      "type": "textarea",
      "id": "hero_subheadline",
      "label": "Subtitular Descriptivo",
      "default": "Fórmula micro-pulverizada con <strong>Inositol puro, Biotina, Ácido Fólico y Vitamina B12</strong>. Diseñado para regular tu ciclo, mejorar la sensibilidad a la insulina y devolverte la serenidad natural."
    },
    {
      "type": "header",
      "content": "🏷️ Oferta y Precios Base"
    },
    {
      "type": "text",
      "id": "hero_price",
      "label": "Precio Actual (1 Frasco)",
      "default": "$94.900"
    },
    {
      "type": "text",
      "id": "hero_old_price",
      "label": "Precio Anterior Tachado",
      "default": "$118.000"
    },
    {
      "type": "text",
      "id": "hero_discount_tag",
      "label": "Etiqueta Descuento",
      "default": "AHORRA $23.100 · 1 FRASCO"
    },
    {
      "type": "text",
      "id": "hero_meta_shipping",
      "label": "Texto Envío",
      "default": "Envío Gratis a Colombia"
    },
    {
      "type": "text",
      "id": "hero_meta_cod",
      "label": "Texto Pago",
      "default": "Pagas al Recibir en Casa"
    },
    {
      "type": "text",
      "id": "hero_cta_text",
      "label": "Texto Botón Principal",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "text",
      "id": "default_variant_id",
      "label": "ID Variante por Defecto (1 Frasco)",
      "default": "47972060758190"
    },
    {
      "type": "header",
      "content": "🎨 Colores y Tamaños"
    },
    {
      "type": "color",
      "id": "hero_bg",
      "label": "Color Fondo Sección"
    },
    {
      "type": "color",
      "id": "headline_color",
      "label": "Color Titular Principal"
    },
    {
      "type": "color",
      "id": "accent_rose_color",
      "label": "Color Resaltado Rosa"
    },
    {
      "type": "range",
      "id": "headline_size",
      "min": 24,
      "max": 50,
      "step": 2,
      "unit": "px",
      "label": "Tamaño Titular PC",
      "default": 34
    },
    {
      "type": "color",
      "id": "subheadline_color",
      "label": "Color Subtitular"
    },
    {
      "type": "range",
      "id": "subheadline_size",
      "min": 12,
      "max": 20,
      "step": 1,
      "unit": "px",
      "label": "Tamaño Subtitular",
      "default": 14
    },
    {
      "type": "color",
      "id": "price_color",
      "label": "Color Precio Actual"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Fondo Botón CTA"
    },
    {
      "type": "color",
      "id": "btn_text_color",
      "label": "Color Texto Botón CTA"
    }
  ],
  "presets": [
    {
      "name": "2. Hero Principal"
    }
  ]
}
{% endschema %}
'''

    # 3. ino-credentials.liquid
    ino_credentials = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-trust-bar-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
  {% if section.settings.card_bg != blank %}
    #shopify-section-{{ section.id }} .ino-trust-badge-card { background-color: {{ section.settings.card_bg }} !important; }
  {% endif %}
  {% if section.settings.card_border != blank %}
    #shopify-section-{{ section.id }} .ino-trust-badge-card { border-color: {{ section.settings.card_border }} !important; }
  {% endif %}
  {% if section.settings.title_color != blank %}
    #shopify-section-{{ section.id }} .ino-trust-badge-info strong { color: {{ section.settings.title_color }} !important; }
  {% endif %}
  {% if section.settings.desc_color != blank %}
    #shopify-section-{{ section.id }} .ino-trust-badge-info span { color: {{ section.settings.desc_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 3. BARRA DE CONFIANZA Y CERTIFICACIONES -->
<section class="ino-trust-bar-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-trust-bar-grid">
    <div class="ino-trust-badge-card">
      <div class="ino-trust-badge-icon">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
      </div>
      <div class="ino-trust-badge-info">
        <strong>{{ section.settings.trust1_title | default: 'Equilibrio Hormonal & SOP' }}</strong>
        <span>{{ section.settings.trust1_desc | default: 'Regula tus ciclos y alivia el estrés ovárico' }}</span>
      </div>
    </div>

    <div class="ino-trust-badge-card">
      <div class="ino-trust-badge-icon">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><polyline points="9 12 11 14 15 10"></polyline></svg>
      </div>
      <div class="ino-trust-badge-info">
        <strong>{{ section.settings.trust2_title | default: 'Registro Sanitario INVIMA' }}</strong>
        <span>{{ section.settings.trust2_desc | default: 'Fórmula legal y avalada en Colombia' }}</span>
      </div>
    </div>

    <div class="ino-trust-badge-card">
      <div class="ino-trust-badge-icon">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2"><circle cx="12" cy="12" r="8"></circle><line x1="12" y1="2" x2="12" y2="4"></line><line x1="12" y1="20" x2="12" y2="22"></line><line x1="4.93" y1="4.93" x2="6.34" y2="6.34"></line><line x1="17.66" y1="17.66" x2="19.07" y2="19.07"></line><line x1="2" y1="12" x2="4" y2="12"></line><line x1="20" y1="12" x2="22" y2="12"></line></svg>
      </div>
      <div class="ino-trust-badge-info">
        <strong>{{ section.settings.trust3_title | default: 'Cero Antojos por Azúcar' }}</strong>
        <span>{{ section.settings.trust3_desc | default: 'Sensibilidad a la insulina y control de peso' }}</span>
      </div>
    </div>

    <div class="ino-trust-badge-card">
      <div class="ino-trust-badge-icon">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      </div>
      <div class="ino-trust-badge-info">
        <strong>{{ section.settings.trust4_title | default: 'Pago Contraentrega' }}</strong>
        <span>{{ section.settings.trust4_desc | default: 'Pagas en efectivo al recibir en casa' }}</span>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "3. Barra de Sellos",
  "settings": [
    {
      "type": "text",
      "id": "trust1_title",
      "label": "Título Sello 1",
      "default": "Equilibrio Hormonal & SOP"
    },
    {
      "type": "text",
      "id": "trust1_desc",
      "label": "Descripción Sello 1",
      "default": "Regula tus ciclos y alivia el estrés ovárico"
    },
    {
      "type": "text",
      "id": "trust2_title",
      "label": "Título Sello 2",
      "default": "Registro Sanitario INVIMA"
    },
    {
      "type": "text",
      "id": "trust2_desc",
      "label": "Descripción Sello 2",
      "default": "Fórmula legal y avalada en Colombia"
    },
    {
      "type": "text",
      "id": "trust3_title",
      "label": "Título Sello 3",
      "default": "Cero Antojos por Azúcar"
    },
    {
      "type": "text",
      "id": "trust3_desc",
      "label": "Descripción Sello 3",
      "default": "Sensibilidad a la insulina y control de peso"
    },
    {
      "type": "text",
      "id": "trust4_title",
      "label": "Título Sello 4",
      "default": "Pago Contraentrega"
    },
    {
      "type": "text",
      "id": "trust4_desc",
      "label": "Descripción Sello 4",
      "default": "Pagas en efectivo al recibir en casa"
    },
    {
      "type": "header",
      "content": "🎨 Colores"
    },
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
      "type": "color",
      "id": "title_color",
      "label": "Color Títulos"
    },
    {
      "type": "color",
      "id": "desc_color",
      "label": "Color Descripciones"
    }
  ],
  "presets": [
    {
      "name": "3. Barra de Sellos"
    }
  ]
}
{% endschema %}
'''

    # 4. ino-benefits.liquid
    ino_benefits = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-benefits-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
  {% if section.settings.title_color != blank %}
    #shopify-section-{{ section.id }} .ino-section-title { color: {{ section.settings.title_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 4. BENEFICIOS Y MECANISMO DE ACCIÓN -->
<section class="ino-benefits-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.badge | default: 'BIENESTAR METABÓLICO & HORMONAL' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: '¿Por qué el Inositol en Polvo transforma tu equilibrio diario?' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'El Inositol actúa como segundo mensajero celular indispensable para que tu cuerpo responda adecuadamente a la insulina y regule los neurotransmisores de la tranquilidad.' }}</p>
    </div>

    <div class="ino-benefits-grid">
      <!-- Tarjeta 1: El problema común -->
      <div class="ino-benefit-card problem">
        <div class="ino-benefit-icon-box danger">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F43F5E" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><line x1="15" y1="9" x2="9" y2="15"></line><line x1="9" y1="9" x2="15" y2="15"></line></svg>
        </div>
        <h3>Desbalance Hormonal & Ansiedad</h3>
        <p>Ciclos menstruales irregulares, cambios bruscos de humor, caída excesiva de cabello, brotes en la piel y antojos irresistibles de azúcar provocados por resistencia a la insulina.</p>
      </div>

      <!-- Tarjeta 2: La Solución Ganadora -->
      <div class="ino-benefit-card featured">
        <div class="ino-card-badge-top">FÓRMULA SINÉRGICA SUPERIOR</div>
        <div class="ino-benefit-icon-box star">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2.2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </div>
        <h3>Inositol Puro + Biotina + B12</h3>
        <p>Absorción rápida que restablece la señalización de insulina celular, promueve la ovulación regular, estimula el crecimiento capilar y apoya la síntesis de serotonina para una mente en calma.</p>
      </div>

      <!-- Tarjeta 3: Suplementos convencionales -->
      <div class="ino-benefit-card neutral">
        <div class="ino-benefit-icon-box muted">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#A78BFA" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="2"></rect><line x1="9" y1="9" x2="15" y2="15"></line><line x1="15" y1="9" x2="9" y2="15"></line></svg>
        </div>
        <h3>Pastillas Secas o Dosis Aisladas</h3>
        <p>Cápsulas con aglutinantes que dificultan su asimilación digestiva (menos del 20% biodisponible), sin la co-presencia de Biotina y Ácido Fólico necesarios para el balance integral.</p>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "4. Beneficios y Acción",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "BIENESTAR METABÓLICO & HORMONAL"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título de la Sección",
      "default": "¿Por qué el Inositol en Polvo transforma tu equilibrio diario?"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo de la Sección",
      "default": "El Inositol actúa como segundo mensajero celular indispensable para que tu cuerpo responda adecuadamente a la insulina y regule los neurotransmisores de la tranquilidad."
    },
    {
      "type": "header",
      "content": "🎨 Colores"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    },
    {
      "type": "color",
      "id": "title_color",
      "label": "Color Título"
    }
  ],
  "presets": [
    {
      "name": "4. Beneficios y Acción"
    }
  ]
}
{% endschema %}
'''

    # 5. ino-ingredients.liquid
    ino_ingredients = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-ingredients-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 5. INGREDIENTES ACTIVOS CLINICAMENTE COMPROBADOS -->
<section class="ino-ingredients-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.badge | default: 'COMPOSICIÓN DE GRADO NUTRICIONAL' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: '4 Activos que potencian tu metabolismo y vitalidad' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'Cada cucharada de Inositol World TV combina nutrientes sinérgicos libres de rellenos sintéticos o azúcares ocultos.' }}</p>
    </div>

    <div class="ino-ingredients-grid">
      <div class="ino-ing-card">
        <div class="ino-ing-img-wrap">
          <img src="{{ 'inositol_ing_inositol.png' | asset_url }}" alt="Inositol Puro" width="90" height="90" loading="lazy">
        </div>
        <div class="ino-ing-content">
          <h4>Myo-Inositol Puro</h4>
          <span class="ino-ing-role">Sensibilizador de Insulina & Ovulación</span>
          <p>Mejora la respuesta a la glucosa en sangre, modula hormonas reproductivas y alivia los síntomas del Síndrome de Ovario Poliquístico (SOP).</p>
        </div>
      </div>

      <div class="ino-ing-card">
        <div class="ino-ing-img-wrap">
          <img src="{{ 'inositol_ing_biotina.png' | asset_url }}" alt="Biotina Vitamina B7" width="90" height="90" loading="lazy">
        </div>
        <div class="ino-ing-content">
          <h4>Biotina (Vitamina B7)</h4>
          <span class="ino-ing-role">Fuerza Capilar & Piel Luminosa</span>
          <p>Nutre los folículos pilosos desde la raíz para frenar la caída del cabello, fortalecer uñas quebradizas y devolver tersura al cutis.</p>
        </div>
      </div>

      <div class="ino-ing-card">
        <div class="ino-ing-img-wrap">
          <img src="{{ 'inositol_ing_folico.png' | asset_url }}" alt="Ácido Fólico B9" width="90" height="90" loading="lazy">
        </div>
        <div class="ino-ing-content">
          <h4>Ácido Fólico (Vitamina B9)</h4>
          <span class="ino-ing-role">Regeneración Celular & Ciclo</span>
          <p>Fundamental para la síntesis de ADN, la maduración ovocitaria y la regularidad del ciclo menstrual femenino.</p>
        </div>
      </div>

      <div class="ino-ing-card">
        <div class="ino-ing-img-wrap">
          <img src="{{ 'inositol_ing_b12.png' | asset_url }}" alt="Vitamina B12" width="90" height="90" loading="lazy">
        </div>
        <div class="ino-ing-content">
          <h4>Vitamina B12</h4>
          <span class="ino-ing-role">Energía Celular & Mente Serena</span>
          <p>Combate el cansancio crónico, protege las fibras nerviosas y participa en la producción de neurotransmisores del buen humor.</p>
        </div>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "5. Ingredientes Clave",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "COMPOSICIÓN DE GRADO NUTRICIONAL"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "4 Activos que potencian tu metabolismo y vitalidad"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo",
      "default": "Cada cucharada de Inositol World TV combina nutrientes sinérgicos libres de rellenos sintéticos o azúcares ocultos."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "5. Ingredientes Clave"
    }
  ]
}
{% endschema %}
'''

    # 6. ino-pricing.liquid
    ino_pricing = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-pricing-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 6. TABLA DE PAQUETES Y PRECIOS PROMOCIONALES -->
<section class="ino-pricing-section ino-inositol-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.badge | default: 'PROMOCIONES EXCLUSIVAS DE HOY' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: 'Mientras más llevas, menos pagas por frasco' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'Elige tu tratamiento de equilibrio hormonal y metabólico. Envío 100% gratis a toda Colombia y pagas solo cuando el repartidor te entregue en casa.' }}</p>
    </div>

    <div class="ino-bundles-grid">
      
      <!-- PAQUETE 1: 1 FRASCO -->
      <div class="ino-bundle-card" onclick="openInositolModal('47972060758190', 94900, '1 Frasco (450g)')">
        <div class="ino-bundle-top">
          <h3>Lleva 1 Frasco</h3>
          <p class="ino-bundle-subtitle">Tratamiento inicial de 30 días</p>
        </div>
        <img class="ino-bundle-img" src="{{ 'inositol_x1.png' | asset_url }}" alt="1 Frasco Inositol" width="150" height="150" loading="lazy">
        <div class="ino-bundle-pricing">
          <span class="ino-b-old">$118.000</span>
          <div class="ino-b-current">$94.900 <small>COP</small></div>
          <span class="ino-b-tag green">AHORRAS $23.100</span>
        </div>
        <ul class="ino-bundle-perks">
          <li>✓ 1 Frasco de 450 gramos</li>
          <li>✓ Envío Gratis a Toda Colombia</li>
          <li>✓ Pagas al recibir en casa</li>
        </ul>
        <button type="button" class="ino-bundle-btn secondary">ELEGIR ESTE PAQUETE</button>
      </div>

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      <div class="ino-bundle-card featured" onclick="openInositolModal('47972060790958', 164900, 'Paquete x 2 (Más Vendido)')">
        <div class="ino-bundle-ribbon">★ MÁS VENDIDO · RECOMENDADO</div>
        <div class="ino-bundle-top">
          <h3>Lleva 2 Frascos</h3>
          <p class="ino-bundle-subtitle">Tratamiento continuo de 60 días</p>
        </div>
        <img class="ino-bundle-img" src="{{ 'inositol_x2.png' | asset_url }}" alt="2 Frascos Inositol" width="160" height="150" loading="lazy">
        <div class="ino-bundle-pricing">
          <span class="ino-b-old">$236.000</span>
          <div class="ino-b-current">$164.900 <small>COP</small></div>
          <span class="ino-b-unit">Solo $82.450 por frasco</span>
          <span class="ino-b-tag gold">AHORRAS $71.100 · EL MÁS POPULAR</span>
        </div>
        <ul class="ino-bundle-perks">
          <li>⭐ Tratamiento Completo 900 gramos</li>
          <li>✓ 2 Frascos de 450 ml</li>
          <li>✓ Envío Prioritario 100% Gratis</li>
          <li>✓ Pago Contraentrega en casa</li>
        </ul>
        <button type="button" class="ino-bundle-btn primary">ELEGIR ESTE PAQUETE</button>
      </div>

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      <div class="ino-bundle-card" onclick="openInositolModal('47972060823726', 214900, 'Paquete x 3 (Mayor Ahorro)')">
        <div class="ino-bundle-badge-top">MÁXIMO AHORRO</div>
        <div class="ino-bundle-top">
          <h3>Lleva 3 Frascos</h3>
          <p class="ino-bundle-subtitle">Renovación metabólica de 90 días</p>
        </div>
        <img class="ino-bundle-img" src="{{ 'inositol_x3.png' | asset_url }}" alt="3 Frascos Inositol" width="170" height="150" loading="lazy">
        <div class="ino-bundle-pricing">
          <span class="ino-b-old">$354.000</span>
          <div class="ino-b-current">$214.900 <small>COP</small></div>
          <span class="ino-b-unit">Solo $71.633 por frasco</span>
          <span class="ino-b-tag purple">AHORRO MASIVO DE $139.100</span>
        </div>
        <ul class="ino-bundle-perks">
          <li>✓ 3 Frascos de 450 g (1.350 g total)</li>
          <li>✓ Envío Prioritario 100% Gratis</li>
          <li>✓ Pago Contraentrega en casa</li>
        </ul>
        <button type="button" class="ino-bundle-btn secondary">ELEGIR ESTE PAQUETE</button>
      </div>

    </div>
  </div>
</section>

{% schema %}
{
  "name": "6. Paquetes y Precios",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "PROMOCIONES EXCLUSIVAS DE HOY"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "Mientras más llevas, menos pagas por frasco"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo",
      "default": "Elige tu tratamiento de equilibrio hormonal y metabólico. Envío 100% gratis a toda Colombia y pagas solo cuando el repartidor te entregue en casa."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "6. Paquetes y Precios"
    }
  ]
}
{% endschema %}
'''

    # 7. ino-cod-steps.liquid
    ino_cod_steps = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-cod-steps-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="ino-cod-steps-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.badge | default: 'MÁXIMA SEGURIDAD Y CONFIANZA' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: 'Pide hoy en 3 pasos y paga cuando llegue a tu casa' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'Sin ingresar tarjetas de crédito ni transferencias anticipadas. Tu tranquilidad es nuestra prioridad.' }}</p>
    </div>

    <div class="ino-steps-grid">
      <div class="ino-step-card">
        <div class="ino-step-number">1</div>
        <h4>Eliges tu Paquete</h4>
        <p>Selecciona la cantidad de frascos que deseas y haz clic en pedir contraentrega.</p>
      </div>

      <div class="ino-step-card">
        <div class="ino-step-number">2</div>
        <h4>Ingresas tus Datos de Envío</h4>
        <p>Diligencias tu dirección, ciudad y celular en nuestro formulario rápido en 30 segundos.</p>
      </div>

      <div class="ino-step-card">
        <div class="ino-step-number">3</div>
        <h4>Pagas en Efectivo al Recibir</h4>
        <p>El transportador (Servientrega, Coordinadora o Envía) te entrega en tu puerta y le pagas en efectivo.</p>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "7. Pasos Contraentrega",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "MÁXIMA SEGURIDAD Y CONFIANZA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "Pide hoy en 3 pasos y paga cuando llegue a tu casa"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo",
      "default": "Sin ingresar tarjetas de crédito ni transferencias anticipadas. Tu tranquilidad es nuestra prioridad."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "7. Pasos Contraentrega"
    }
  ]
}
{% endschema %}
'''

    # 8. ino-order-form.liquid
    ino_order_form = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-order-form-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
  {% if section.settings.form_bg != blank %}
    #shopify-section-{{ section.id }} .ino-order-card { background: {{ section.settings.form_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ino-form-submit-btn { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 8. FORMULARIO DIRECTO INLINE EN LA PÁGINA -->
<section class="ino-order-form-section ino-inositol-section" id="pedido-directo" {{ section.shopify_attributes }}>
  <div class="ino-section-container small">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.tag | default: 'PEDIDO RÁPIDO SIN TARJETAS' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: 'Diligencia tus datos de entrega' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'Envío prioritario gratis a toda Colombia. Pagas en efectivo al recibir.' }}</p>
    </div>

    <form class="ino-order-card" id="inoInlineOrderForm" onsubmit="submitInositolInlineOrder(event)">
      
      <!-- Selector de Paquete Integrado -->
      <div class="ino-form-packages-block">
        <label class="ino-form-label">Selecciona tu Paquete:</label>
        <div class="ino-modal-packages" id="inoInlinePackages">
          
          <label class="ino-modal-pkg-item active" onclick="selectInositolInlinePkg('47972060758190', 94900, '1 Frasco (450g)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="ino_inline_pack" value="47972060758190" checked>
              <div class="ino-modal-pkg-info">
                <strong>1 Frasco (450g) · Tratamiento 30 días</strong>
                <span>Envío 100% Gratis a Colombia</span>
              </div>
            </div>
            <div class="ino-modal-pkg-price">$94.900</div>
          </label>

          <label class="ino-modal-pkg-item" onclick="selectInositolInlinePkg('47972060790958', 164900, 'Paquete x 2 (Más Vendido)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="ino_inline_pack" value="47972060790958">
              <div class="ino-modal-pkg-info">
                <strong>2 Frascos (900g) · MÁS POPULAR</strong>
                <span>Tratamiento 60 días · Ahorras $71.100</span>
              </div>
            </div>
            <div class="ino-modal-pkg-price">$164.900</div>
          </label>

          <label class="ino-modal-pkg-item" onclick="selectInositolInlinePkg('47972060823726', 214900, 'Paquete x 3 (Mayor Ahorro)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="ino_inline_pack" value="47972060823726">
              <div class="ino-modal-pkg-info">
                <strong>3 Frascos (1.350g) · MÁXIMO AHORRO</strong>
                <span>Tratamiento 90 días · Ahorras $139.100</span>
              </div>
            </div>
            <div class="ino-modal-pkg-price">$214.900</div>
          </label>

        </div>
      </div>

      <!-- Campos de Entrega -->
      <div class="ino-form-group">
        <label for="inoInlineNombre">Nombre y Apellido Completo *</label>
        <input type="text" id="inoInlineNombre" required placeholder="Ej: María Camila González">
      </div>

      <div class="ino-form-row-2">
        <div class="ino-form-group">
          <label for="inoInlineCelular">Número de Celular / WhatsApp *</label>
          <input type="tel" id="inoInlineCelular" required placeholder="Ej: 310 123 4567">
        </div>
        <div class="ino-form-group">
          <label for="inoInlineDepto">Departamento *</label>
          <select id="inoInlineDepto" required onchange="updateInositolCities(this.value, 'inoInlineCiudad')">
            <option value="">Seleccionar...</option>
            <option value="Antioquia">Antioquia</option>
            <option value="Bogotá D.C.">Bogotá D.C.</option>
            <option value="Valle del Cauca">Valle del Cauca</option>
            <option value="Cundinamarca">Cundinamarca</option>
            <option value="Atlántico">Atlántico</option>
            <option value="Santander">Santander</option>
            <option value="Bolívar">Bolívar</option>
            <option value="Caldas">Caldas</option>
            <option value="Risaralda">Risaralda</option>
            <option value="Tolima">Tolima</option>
            <option value="Huila">Huila</option>
            <option value="Boyacá">Boyacá</option>
            <option value="Meta">Meta</option>
            <option value="Nariño">Nariño</option>
            <option value="Norte de Santander">Norte de Santander</option>
            <option value="Quindío">Quindío</option>
            <option value="Cesar">Cesar</option>
            <option value="Córdoba">Córdoba</option>
            <option value="Magdalena">Magdalena</option>
            <option value="Cauca">Cauca</option>
            <option value="Sucre">Sucre</option>
          </select>
        </div>
      </div>

      <div class="ino-form-row-2">
        <div class="ino-form-group">
          <label for="inoInlineCiudad">Ciudad / Municipio *</label>
          <input type="text" id="inoInlineCiudad" required placeholder="Ej: Medellín / Bogotá">
        </div>
        <div class="ino-form-group">
          <label for="inoInlineBarrio">Barrio</label>
          <input type="text" id="inoInlineBarrio" placeholder="Ej: Poblado / Chapinero">
        </div>
      </div>

      <div class="ino-form-group">
        <label for="inoInlineDireccion">Dirección Completa de Entrega *</label>
        <input type="text" id="inoInlineDireccion" required placeholder="Ej: Calle 45 # 18-24 Apto 302">
      </div>

      <button type="submit" class="ino-form-submit-btn" id="inoInlineConfirmBtn">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
        <span>CONFIRMAR PEDIDO CONTRAENTREGA · $94.900 COP</span>
      </button>

      <button type="button" onclick="sendInositolToWhatsApp()" style="width: 100%; background: #25D366; color: #FFFFFF; font-weight: 800; font-size: 13.5px; padding: 11px; border-radius: 9px; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; margin-top: 8px;">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.297-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.462-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.151-.172.2-.296.3-.495.099-.198.05-.372-.025-.521-.075-.148-.669-1.611-.916-2.206-.242-.579-.487-.501-.669-.51l-.57-.01c-.198 0-.52.074-.792.372s-1.04 1.016-1.04 2.479 1.065 2.876 1.213 3.074c.149.198 2.095 3.2 5.076 4.487.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.695.248-1.29.173-1.414z"/></svg>
        <span>Pedir por WhatsApp Directo</span>
      </button>

      <p style="text-align: center; font-size: 11px; color: var(--ino-lavender-dim); margin-top: 10px;">
        🔒 Tus datos están protegidos. No cobramos nada por adelantado.
      </p>
    </form>
  </div>
</section>

{% schema %}
{
  "name": "8. Formulario Directo",
  "settings": [
    {
      "type": "text",
      "id": "tag",
      "label": "Etiqueta",
      "default": "PEDIDO RÁPIDO SIN TARJETAS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Formulario",
      "default": "Diligencia tus datos de entrega"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo Formulario",
      "default": "Envío prioritario gratis a toda Colombia. Pagas en efectivo al recibir."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    },
    {
      "type": "color",
      "id": "form_bg",
      "label": "Color Tarjeta Formulario"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón de Envío"
    }
  ],
  "presets": [
    {
      "name": "8. Formulario Directo"
    }
  ]
}
{% endschema %}
'''

    # 9. ino-reviews.liquid
    ino_reviews = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-reviews-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 9. OPINIONES DE CLIENTAS REALES -->
<section class="ino-reviews-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.badge | default: 'RESULTADOS COMPROBADOS' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: 'Lo que dicen quienes ya recuperaron su balance' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'Más de 6.700 mujeres en toda Colombia han transformado su ciclo, su piel y su serenidad.' }}</p>
    </div>

    <div class="ino-reviews-grid">
      <div class="ino-review-card">
        <div class="ino-review-top">
          <div class="ino-stars-svg-row">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          </div>
          <span class="ino-rev-verified">Compra Verificada</span>
        </div>
        <p class="ino-rev-text">"Tengo SOP desde hace 4 años y mis periodos eran un caos. A las tres semanas de tomar este Inositol me bajó puntual y sin los dolores horribles de antes. Además se me quitaron las ganas desesperadas de comer dulce en las tardes."</p>
        <div class="ino-rev-author">
          <strong>Valentina M.</strong>
          <span>Medellín, Antioquia</span>
        </div>
      </div>

      <div class="ino-review-card">
        <div class="ino-review-top">
          <div class="ino-stars-svg-row">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          </div>
          <span class="ino-rev-verified">Compra Verificada</span>
        </div>
        <p class="ino-rev-text">"La combinación con Biotina y B12 hace una diferencia enorme. Se me caía el pelo a mechones por el desbalance hormonal y ahora se siente tupido y brillante. Me encanta que no sabe feo y se disuelve rapidísimo."</p>
        <div class="ino-rev-author">
          <strong>Daniela R.</strong>
          <span>Bogotá D.C.</span>
        </div>
      </div>

      <div class="ino-review-card">
        <div class="ino-review-top">
          <div class="ino-stars-svg-row">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="#FBBF24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          </div>
          <span class="ino-rev-verified">Compra Verificada</span>
        </div>
        <p class="ino-rev-text">"Súper recomendado. Me llegó a Cali en dos días y pagué en efectivo en mi puerta sin problemas. Me siento con mucha más energía y la mente despejada, ya no tengo esa pesadez después de comer."</p>
        <div class="ino-rev-author">
          <strong>Lorena P.</strong>
          <span>Cali, Valle</span>
        </div>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "9. Reseñas de Clientes",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "RESULTADOS COMPROBADOS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "Lo que dicen quienes ya recuperaron su balance"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo",
      "default": "Más de 6.700 mujeres en toda Colombia han transformado su ciclo, su piel y su serenidad."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "9. Reseñas de Clientes"
    }
  ]
}
{% endschema %}
'''

    # 10. ino-faq.liquid
    ino_faq = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-faq-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 10. PREGUNTAS FRECUENTES (FAQ) -->
<section class="ino-faq-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container small">
    <div class="ino-section-header">
      <span class="ino-section-badge">{{ section.settings.badge | default: 'RESUELVE TUS DUDAS' }}</span>
      <h2 class="ino-section-title">{{ section.settings.title | default: 'Preguntas Frecuentes sobre Inositol' }}</h2>
      <p class="ino-section-lead">{{ section.settings.lead | default: 'Todo lo que necesitas saber antes de iniciar tu tratamiento.' }}</p>
    </div>

    <div class="ino-faq-accordion">
      <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
        <div class="ino-faq-question">
          <span>¿Cómo se debe tomar el Inositol y en qué momento?</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        <div class="ino-faq-answer">
          <p>Disuelve 1 porción dosificada en un vaso con 200 ml de agua, jugo natural o infusión. Se recomienda tomarlo diariamente por la mañana con el desayuno o junto a una comida principal para maximizar la absorción y el control glucémico.</p>
        </div>
      </div>

      <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
        <div class="ino-faq-question">
          <span>¿Sirve para el Síndrome de Ovario Poliquístico (SOP)?</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        <div class="ino-faq-answer">
          <p>Sí, el Myo-Inositol es uno de los suplementos naturales más recomendados a nivel mundial para el SOP, ya que actúa sobre la resistencia a la insulina, promueve la regularidad en la ovulación y ayuda a equilibrar los niveles de andrógenos que causan acné y caída del cabello.</p>
        </div>
      </div>

      <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
        <div class="ino-faq-question">
          <span>¿Tiene azúcar añadida o engorda?</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        <div class="ino-faq-answer">
          <p>No contiene azúcar añadida ni calorías significativas. De hecho, al mejorar la respuesta insulínica de las células, ayuda a reducir los antojos descontrolados por carbohidratos refinados, facilitando el mantenimiento o pérdida de peso saludable.</p>
        </div>
      </div>

      <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
        <div class="ino-faq-question">
          <span>¿Cómo funciona el envío y el pago contraentrega?</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        <div class="ino-faq-answer">
          <p>El envío es 100% gratuito a cualquier ciudad o municipio de Colombia. Diligencias tu pedido en la página, te lo despachamos por Coordinadora, Servientrega o Envía en 24 a 48 horas, y pagas en efectivo únicamente cuando lo recibas en la puerta de tu casa.</p>
        </div>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "10. Preguntas Frecuentes",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "RESUELVE TUS DUDAS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "Preguntas Frecuentes sobre Inositol"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo",
      "default": "Todo lo que necesitas saber antes de iniciar tu tratamiento."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ],
  "presets": [
    {
      "name": "10. Preguntas Frecuentes"
    }
  ]
}
{% endschema %}
'''

    # 11. ino-footer.liquid
    ino_footer = '''{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-landing-footer { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 11. FOOTER MINIMALISTA Y SEGURO -->
<footer class="ino-landing-footer ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container text-center">
    <div class="ino-footer-logo">
      <img src="{{ 'logo-white-text.png' | asset_url }}" alt="World TV Colombia" width="130" height="38" loading="lazy">
    </div>
    <p class="ino-footer-copy">World TV Colombia • Todos los derechos reservados © {{ 'now' | date: '%Y' }}</p>
    <p class="ino-footer-disclaimer">Suplemento dietario en polvo. No es un medicamento y no reemplaza una alimentación balanceada. Consulte a su médico ante cualquier duda.</p>
  </div>
</footer>

{% schema %}
{
  "name": "11. Pie de Página",
  "settings": [
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Footer"
    }
  ],
  "presets": [
    {
      "name": "11. Pie de Página"
    }
  ]
}
{% endschema %}
'''

    # 12. ino-sticky-bar.liquid
    ino_sticky_bar = '''{%- style -%}
  {% if section.settings.bar_bg != blank %}
    #shopify-section-{{ section.id }} .ino-sticky-bar { background: {{ section.settings.bar_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ino-sticky-btn { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_text_color != blank %}
    #shopify-section-{{ section.id }} .ino-sticky-btn { color: {{ section.settings.btn_text_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 12. BARRA FLOTANTE MÓVIL (STICKY BUY BAR) -->
<div class="ino-sticky-bar ino-inositol-section" id="inoStickyBar" {{ section.shopify_attributes }}>
  <div class="ino-sticky-info">
    <strong id="inoStickyPriceText">{{ section.settings.price | default: '$94.900 COP' }}</strong>
    <span>{{ section.settings.subtext | default: '1 Frasco (450g) · Envío Gratis' }}</span>
  </div>
  <button type="button" class="ino-sticky-btn" onclick="openInositolModal('47972060758190', 94900, '1 Frasco (450g)')">
    {{ section.settings.btn_text | default: 'PEDIR AHORA' }}
  </button>
</div>

{% schema %}
{
  "name": "12. Barra Flotante",
  "settings": [
    {
      "type": "text",
      "id": "price",
      "label": "Precio Destacado",
      "default": "$94.900 COP"
    },
    {
      "type": "text",
      "id": "subtext",
      "label": "Subtítulo",
      "default": "1 Frasco (450g) · Envío Gratis"
    },
    {
      "type": "text",
      "id": "btn_text",
      "label": "Texto Botón Sticky",
      "default": "PEDIR AHORA"
    },
    {
      "type": "color",
      "id": "bar_bg",
      "label": "Color Fondo Barra"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Fondo Botón"
    },
    {
      "type": "color",
      "id": "btn_text_color",
      "label": "Color Texto Botón"
    }
  ],
  "presets": [
    {
      "name": "12. Barra Flotante"
    }
  ]
}
{% endschema %}
'''

    sections = {
        'ino-header.liquid': ino_header,
        'ino-hero.liquid': ino_hero,
        'ino-credentials.liquid': ino_credentials,
        'ino-benefits.liquid': ino_benefits,
        'ino-ingredients.liquid': ino_ingredients,
        'ino-pricing.liquid': ino_pricing,
        'ino-cod-steps.liquid': ino_cod_steps,
        'ino-order-form.liquid': ino_order_form,
        'ino-reviews.liquid': ino_reviews,
        'ino-faq.liquid': ino_faq,
        'ino-footer.liquid': ino_footer,
        'ino-sticky-bar.liquid': ino_sticky_bar
    }

    for filename, content in sections.items():
        path = os.path.join('shopify-theme/sections', filename)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content.strip() + '\n')
        # Also copy to root sections/
        root_path = os.path.join('sections', filename)
        with open(root_path, 'w', encoding='utf-8') as f:
            f.write(content.strip() + '\n')
        print(f"Created section: {filename}")

if __name__ == '__main__':
    create_inositol_sections()

