import os

SECTIONS = {}

# 1. ama-header.liquid
SECTIONS['ama-header.liquid'] = '''{%- style -%}
  {% if section.settings.nav_bg != blank %}
    #shopify-section-{{ section.id }} .ama-landing-nav { background-color: {{ section.settings.nav_bg }} !important; }
  {% endif %}
  {% if section.settings.ticker_bg != blank %}
    #shopify-section-{{ section.id }} .ama-marquee-strip { background: {{ section.settings.ticker_bg }} !important; }
  {% endif %}
  {% if section.settings.ticker_text_color != blank %}
    #shopify-section-{{ section.id }} .ama-marquee-strip { color: {{ section.settings.ticker_text_color }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ama-nav-cta-btn { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_color != blank %}
    #shopify-section-{{ section.id }} .ama-nav-cta-btn { color: {{ section.settings.btn_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 1. BARRA SUPERIOR DE ANUNCIO CON TICKER CONTINUO -->
<div class="ama-marquee-strip ama-amalaki-section" {{ section.shopify_attributes }}>
  <div class="ama-marquee-track">
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
      <span>{{ section.settings.ticker_1 | default: 'DESPACHO PRIORITARIO HOY EN 24-48H' }}</span>
    </div>
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <span>{{ section.settings.ticker_2 | default: 'REGISTRO SANITARIO INVIMA OFICIAL' }}</span>
    </div>
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
      <span>{{ section.settings.ticker_3 | default: 'ENVÍO 100% GRATIS A TODA COLOMBIA' }}</span>
    </div>
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="2.5"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      <span>{{ section.settings.ticker_4 | default: 'PAGAS AL RECIBIR EN EFECTIVO EN CASA' }}</span>
    </div>

    <!-- Duplicado para loop infinito fluido -->
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
      <span>{{ section.settings.ticker_1 | default: 'DESPACHO PRIORITARIO HOY EN 24-48H' }}</span>
    </div>
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <span>{{ section.settings.ticker_2 | default: 'REGISTRO SANITARIO INVIMA OFICIAL' }}</span>
    </div>
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
      <span>{{ section.settings.ticker_3 | default: 'ENVÍO 100% GRATIS A TODA COLOMBIA' }}</span>
    </div>
    <div class="ama-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="2.5"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      <span>{{ section.settings.ticker_4 | default: 'PAGAS AL RECIBIR EN EFECTIVO EN CASA' }}</span>
    </div>
  </div>
</div>

<!-- NAVEGACIÓN PRINCIPAL LANDING -->
<nav class="ama-landing-nav ama-amalaki-section" {{ section.shopify_attributes }}>
  <a href="/amalaki" class="ama-nav-logo" aria-label="World TV Colombia">
    {% if section.settings.logo != blank %}
      <img src="{{ section.settings.logo | image_url: width: 300 }}" alt="{{ shop.name }}" width="150" height="42" loading="eager">
    {% else %}
      <img src="{{ 'logo-white-text.png' | asset_url }}" alt="World TV Colombia" width="150" height="42" loading="eager">
    {% endif %}
  </a>

  <div class="ama-nav-trust-pill">
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
    <span>{{ section.settings.trust_badge | default: 'Fórmula Antioxidante Certificada' }}</span>
  </div>

  <button type="button" class="ama-nav-cta-btn" onclick="openAmalakiModal('46348453642414', 74900, '1 Frasco (500g)')">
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
      "type": "color",
      "id": "ticker_bg",
      "label": "Fondo Ticker",
      "default": "#061A12"
    },
    {
      "type": "color",
      "id": "ticker_text_color",
      "label": "Color Texto Ticker",
      "default": "#10B981"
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
      "label": "Texto Badge Central",
      "default": "Fórmula Antioxidante Certificada"
    },
    {
      "type": "text",
      "id": "cta_text",
      "label": "Texto Botón CTA",
      "default": "PEDIR CONTRAENTREGA"
    },
    {
      "type": "color",
      "id": "nav_bg",
      "label": "Fondo Navegación",
      "default": "#0B1411"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón CTA",
      "default": "#F59E0B"
    },
    {
      "type": "color",
      "id": "btn_color",
      "label": "Color Texto Botón",
      "default": "#0B1411"
    }
  ]
}
{% endschema %}
'''

# 2. ama-hero.liquid
SECTIONS['ama-hero.liquid'] = '''{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .ama-hero-section { background-color: {{ section.settings.hero_bg }} !important; }
  {% endif %}
  {% if section.settings.headline_color != blank %}
    #shopify-section-{{ section.id }} .ama-hero-headline { color: {{ section.settings.headline_color }} !important; }
  {% endif %}
  {% if section.settings.accent_color != blank %}
    #shopify-section-{{ section.id }} .ama-hero-headline span.ama-accent-gold { color: {{ section.settings.accent_color }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .ama-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .ama-btn-cta-master { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="ama-hero-section ama-amalaki-section" {{ section.shopify_attributes }}>
  <div class="ama-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="ama-hero-visual">
      <div class="ama-visual-glow"></div>
      
      <div class="ama-badge-floating top-left">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
        <span>{{ section.settings.hero_badge_left | default: 'Bebida Funcional · 500g' }}</span>
      </div>

      {% if section.settings.hero_image != blank %}
        <img id="amaHeroImg" class="ama-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Amalaki Bebida Funcional con Colágeno' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="amaHeroImg" class="ama-main-product-img" src="{{ 'amalaki_x1.png' | asset_url }}" alt="Amalaki Bebida Funcional con Colágeno" width="823" height="823" loading="eager">
      {% endif %}

      <div class="ama-badge-floating bottom-right">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        <span>{{ section.settings.hero_badge_right | default: 'Pagas Solo al Recibir' }}</span>
      </div>
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="ama-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      <div class="ama-rating-pill">
        <div class="ama-stars">★★★★★</div>
        <span class="ama-rating-text">{{ section.settings.rating_text | default: '4.9/5 · Más de 10.200 clientes satisfechos' }}</span>
        <span class="ama-tag-verified">VERIFICADO</span>
      </div>

      <!-- TITULAR DE IMPACTO -->
      <h1 class="ama-hero-headline">
        {{ section.settings.headline_part1 | default: 'Frena la oxidación celular, renueva tu energía y ' }}
        <span class="ama-accent-gold">{{ section.settings.headline_accent | default: 'dale vida a tu piel y cabello' }}</span>
      </h1>

      <!-- SUBTITULAR / DESCRIPCIÓN -->
      <p class="ama-hero-subheadline">
        {{ section.settings.subheadline | default: 'Elixir líquido con extracto puro de Phyllanthus emblica (Amalaki), Colágeno Hidrolizado, Té Verde, Biotina y Vitaminas B. Máxima absorción celular y protección antioxidante diaria sin azúcares añadidos.' }}
      </p>

      <!-- TARJETA DE OFERTA RÁPIDA -->
      <div class="ama-hero-price-box">
        <div class="ama-price-row">
          <div class="ama-price-main">
            <span class="ama-price-current">{{ section.settings.price_display | default: '$74.900' }}</span>
            <span class="ama-price-currency">COP</span>
            <span class="ama-price-old">{{ section.settings.price_old | default: '$95.000' }}</span>
          </div>
          <span class="ama-discount-pill">{{ section.settings.discount_pill | default: 'AHORRA $20.100 · 1 FRASCO' }}</span>
        </div>

        <div class="ama-shipping-note">
          <span>✓ Envío Gratis a Colombia</span>
          <span>✓ Pagas al recibir en casa</span>
        </div>

        <!-- BOTÓN PRINCIPAL DE COMPRA -->
        <button type="button" class="ama-btn-cta-master" onclick="openAmalakiModal('46348453642414', 74900, '1 Frasco (500g)')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
          <span>{{ section.settings.btn_cta_text | default: 'PEDIR AHORA · PAGO CONTRAENTREGA' }}</span>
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
      "type": "image_picker",
      "id": "hero_image",
      "label": "Imagen Principal del Hero"
    },
    {
      "type": "text",
      "id": "hero_badge_left",
      "label": "Badge Flotante Izquierdo",
      "default": "Bebida Funcional · 500g"
    },
    {
      "type": "text",
      "id": "hero_badge_right",
      "label": "Badge Flotante Derecho",
      "default": "Pagas Solo al Recibir"
    },
    {
      "type": "text",
      "id": "rating_text",
      "label": "Texto Calificación",
      "default": "4.9/5 · Más de 10.200 clientes satisfechos"
    },
    {
      "type": "text",
      "id": "headline_part1",
      "label": "Titular (Parte 1)",
      "default": "Frena la oxidación celular, renueva tu energía y "
    },
    {
      "type": "text",
      "id": "headline_accent",
      "label": "Titular (Parte Destacada)",
      "default": "dale vida a tu piel y cabello"
    },
    {
      "type": "textarea",
      "id": "subheadline",
      "label": "Subtitular Persuasivo",
      "default": "Elixir líquido con extracto puro de Phyllanthus emblica (Amalaki), Colágeno Hidrolizado, Té Verde, Biotina y Vitaminas B. Máxima absorción celular y protección antioxidante diaria sin azúcares añadidos."
    },
    {
      "type": "text",
      "id": "price_display",
      "label": "Precio Actual",
      "default": "$74.900"
    },
    {
      "type": "text",
      "id": "price_old",
      "label": "Precio Tachado",
      "default": "$95.000"
    },
    {
      "type": "text",
      "id": "discount_pill",
      "label": "Etiqueta Descuento",
      "default": "AHORRA $20.100 · 1 FRASCO"
    },
    {
      "type": "text",
      "id": "btn_cta_text",
      "label": "Texto Botón Principal",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "color",
      "id": "hero_bg",
      "label": "Fondo Hero",
      "default": "#0B1411"
    },
    {
      "type": "color",
      "id": "headline_color",
      "label": "Color Titular",
      "default": "#FFFFFF"
    },
    {
      "type": "color",
      "id": "accent_color",
      "label": "Color Acento Destacado",
      "default": "#FBBF24"
    },
    {
      "type": "color",
      "id": "price_color",
      "label": "Color Precio",
      "default": "#FBBF24"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón",
      "default": "#F59E0B"
    }
  ]
}
{% endschema %}
'''

# 3. ama-credentials.liquid
SECTIONS['ama-credentials.liquid'] = '''<!-- 3. BARRA DE CONFIANZA Y CERTIFICACIONES -->
<section class="ama-trust-bar-section ama-amalaki-section" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-trust-grid">
      
      <div class="ama-trust-card">
        <div class="ama-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        </div>
        <div class="ama-trust-text">
          <h4>{{ section.settings.t1_title | default: 'Registro Sanitario INVIMA' }}</h4>
          <p>{{ section.settings.t1_sub | default: 'Fórmula 100% legal y avalada en Colombia' }}</p>
        </div>
      </div>

      <div class="ama-trust-card">
        <div class="ama-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><path d="M12 6v6l4 2"></path></svg>
        </div>
        <div class="ama-trust-text">
          <h4>{{ section.settings.t2_title | default: '20x Más Vitamina C' }}</h4>
          <p>{{ section.settings.t2_sub | default: 'Poder antioxidante superior a los cítricos' }}</p>
        </div>
      </div>

      <div class="ama-trust-card">
        <div class="ama-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
        </div>
        <div class="ama-trust-text">
          <h4>{{ section.settings.t3_title | default: 'Colágeno + Biotina' }}</h4>
          <p>{{ section.settings.t3_sub | default: 'Nutrición dérmica y vitalidad capilar' }}</p>
        </div>
      </div>

      <div class="ama-trust-card">
        <div class="ama-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
        </div>
        <div class="ama-trust-text">
          <h4>{{ section.settings.t4_title | default: 'Pago Contraentrega' }}</h4>
          <p>{{ section.settings.t4_sub | default: 'Pagas al repartidor en la puerta de tu casa' }}</p>
        </div>
      </div>

    </div>
  </div>
</section>

{% schema %}
{
  "name": "3. Credenciales y Confianza",
  "settings": [
    {
      "type": "text",
      "id": "t1_title",
      "label": "Título 1",
      "default": "Registro Sanitario INVIMA"
    },
    {
      "type": "text",
      "id": "t1_sub",
      "label": "Subtítulo 1",
      "default": "Fórmula 100% legal y avalada en Colombia"
    },
    {
      "type": "text",
      "id": "t2_title",
      "label": "Título 2",
      "default": "20x Más Vitamina C"
    },
    {
      "type": "text",
      "id": "t2_sub",
      "label": "Subtítulo 2",
      "default": "Poder antioxidante superior a los cítricos"
    },
    {
      "type": "text",
      "id": "t3_title",
      "label": "Título 3",
      "default": "Colágeno + Biotina"
    },
    {
      "type": "text",
      "id": "t3_sub",
      "label": "Subtítulo 3",
      "default": "Nutrición dérmica y vitalidad capilar"
    },
    {
      "type": "text",
      "id": "t4_title",
      "label": "Título 4",
      "default": "Pago Contraentrega"
    },
    {
      "type": "text",
      "id": "t4_sub",
      "label": "Subtítulo 4",
      "default": "Pagas al repartidor en la puerta de tu casa"
    }
  ]
}
{% endschema %}
'''

# 4. ama-benefits.liquid
SECTIONS['ama-benefits.liquid'] = '''<!-- 4. BENEFICIOS Y CIENCIA ANTIOXIDANTE -->
<section class="ama-benefits-section ama-amalaki-section" id="beneficios" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.badge | default: 'BIENESTAR Y LONGEVIDAD CELULAR' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: '¿Por qué Amalaki transforma tu cuerpo de adentro hacia afuera?' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'El Amalaki es la fruta de la eterna juventud en la medicina ayurvédica. Su combinación con colágeno hidrolizado y vitaminas ofrece beneficios visibles desde las primeras semanas.' }}</p>
    </div>

    <div class="ama-benefits-grid">
      
      <div class="ama-benefit-card">
        <div class="ama-b-icon emerald">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v8M8 12h8"></path></svg>
        </div>
        <h3>Regeneración Celular Profunda</h3>
        <p>Neutraliza los radicales libres generados por el estrés, la contaminación y la mala alimentación, frenando el desgaste prematuro de tus células.</p>
      </div>

      <div class="ama-benefit-card">
        <div class="ama-b-icon ruby">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
        </div>
        <h3>Piel Firme, Hidratada y Luminosa</h3>
        <p>Los péptidos de colágeno hidrolizado junto con la vitamina C natural estimulan la síntesis de elastina, reduciendo líneas de expresión y sequedad.</p>
      </div>

      <div class="ama-benefit-card">
        <div class="ama-b-icon gold">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
        </div>
        <h3>Cabello Fuerte y Uñas Irrompibles</h3>
        <p>La biotina y el complejo B nutren el folículo piloso desde la raíz, frenando la caída excesiva y aportando grosor, brillo y resistencia.</p>
      </div>

      <div class="ama-benefit-card">
        <div class="ama-b-icon teal">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#14B8A6" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
        </div>
        <h3>Energía Limpia y Metabolismo Activo</h3>
        <p>El extracto de té verde aporta vitalidad constante sin alterar tu sistema nervioso, ayudando al cuerpo a quemar energía de forma equilibrada.</p>
      </div>

      <div class="ama-benefit-card">
        <div class="ama-b-icon green">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        </div>
        <h3>Escudo Inmunológico Reforzado</h3>
        <p>Su altísima concentración de bioflavonoides y ácido ascórbico biodisponible fortalece tus defensas naturales ante cambios de clima y fatiga.</p>
      </div>

      <div class="ama-benefit-card">
        <div class="ama-b-icon amber">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2.2"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"></path></svg>
        </div>
        <h3>Alta Biodisponibilidad Líquida</h3>
        <p>Al ser una bebida funcional líquida, tu organismo absorbe los nutrientes de forma inmediata, sin digestiones pesadas ni pastillas gigantes.</p>
      </div>

    </div>

  </div>
</section>

{% schema %}
{
  "name": "4. Beneficios y Ciencia",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "BIENESTAR Y LONGEVIDAD CELULAR"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "¿Por qué Amalaki transforma tu cuerpo de adentro hacia afuera?"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "El Amalaki es la fruta de la eterna juventud en la medicina ayurvédica. Su combinación con colágeno hidrolizado y vitaminas ofrece beneficios visibles desde las primeras semanas."
    }
  ]
}
{% endschema %}
'''

# 5. ama-ingredients.liquid
SECTIONS['ama-ingredients.liquid'] = '''<!-- 5. INGREDIENTES ACTIVOS Y FÓRMULA -->
<section class="ama-ingredients-section ama-amalaki-section" id="ingredientes" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.badge | default: 'FÓRMULA SINÉRGICA COMPROBADA' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: 'La sinergia botánica más potente para tu vitalidad' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'Cada porción de Amalaki combina los superalimentos antioxidantes más investigados por la ciencia nutricional.' }}</p>
    </div>

    <div class="ama-ing-grid">
      
      <div class="ama-ing-card">
        <div class="ama-ing-badge">Superfruta Sagrada</div>
        <h3>Extracto de Amalaki Puro</h3>
        <p>Fruto de <em>Phyllanthus emblica</em> con la mayor densidad de polifenoles y vitamina C biodisponible de la naturaleza. Frena el envejecimiento dérmico y protege el ADN celular.</p>
      </div>

      <div class="ama-ing-card">
        <div class="ama-ing-badge">Elasticidad y Firmeza</div>
        <h3>Colágeno Hidrolizado</h3>
        <p>Péptidos bioactivos de colágeno de rápida asimilación que nutren la matriz extracelular de la piel, cartílagos y articulaciones, aportando turgencia y lozanía.</p>
      </div>

      <div class="ama-ing-card">
        <div class="ama-ing-badge">Metabolismo y Energía</div>
        <h3>Extracto de Té Verde</h3>
        <p>Rico en galato de epigalocatequina (EGCG), un antioxidante maestro que apoya el metabolismo digestivo y aporta energía constante libre de nerviosismo.</p>
      </div>

      <div class="ama-ing-card">
        <div class="ama-ing-badge">Nutrición Capilar</div>
        <h3>Biotina + Vitaminas B</h3>
        <p>Complejo esencial de micronutrientes que reactiva los folículos dormidos, reduce el quiebre capilar y acelera el crecimiento de uñas saludables.</p>
      </div>

    </div>

    <!-- IMÁGENES DE APOYO BOTÁNICO Y MODO DE USO -->
    <div class="ama-lifestyle-banner">
      <div class="ama-lifestyle-item">
        <img src="{{ 'amalaki_frutas.jpg' | asset_url }}" alt="Frutas de Amalaki y Té Verde" width="500" height="350" loading="lazy">
        <div class="ama-lifestyle-caption">
          <strong>100% Extractos Naturales</strong>
          <span>Sin colorantes artificiales ni azúcares añadidos</span>
        </div>
      </div>
      <div class="ama-lifestyle-item">
        <img src="{{ 'amalakimujer.jpg' | asset_url }}" alt="Vitalidad y Bienestar con Amalaki" width="500" height="350" loading="lazy">
        <div class="ama-lifestyle-caption">
          <strong>Piel Radiante y Salud Integral</strong>
          <span>Resultados visibles con una toma diaria</span>
        </div>
      </div>
    </div>

  </div>
</section>

{% schema %}
{
  "name": "5. Ingredientes y Fórmula",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "FÓRMULA SINÉRGICA COMPROBADA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "La sinergia botánica más potente para tu vitalidad"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Cada porción de Amalaki combina los superalimentos antioxidantes más investigados por la ciencia nutricional."
    }
  ]
}
{% endschema %}
'''

# 6. ama-pricing.liquid
SECTIONS['ama-pricing.liquid'] = '''<!-- 6. TABLA DE PAQUETES Y PRECIOS PROMOCIONALES -->
<section class="ama-pricing-section ama-amalaki-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.badge | default: 'PROMOCIONES EXCLUSIVAS DE HOY' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: 'Mientras más llevas, menos pagas por frasco' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'Elige tu tratamiento de renovación antioxidante y colágeno. Envío 100% gratis a toda Colombia y pagas solo cuando el repartidor te entregue en casa.' }}</p>
    </div>

    <div class="ama-bundles-grid">
      
      <!-- PAQUETE 1: 1 FRASCO -->
      <div class="ama-bundle-card" onclick="openAmalakiModal('46348453642414', 74900, '1 Frasco (500g)')">
        <div class="ama-bundle-top">
          <h3>Lleva 1 Frasco</h3>
          <p class="ama-bundle-subtitle">Tratamiento inicial de 25-30 días</p>
        </div>
        <img class="ama-bundle-img" src="{{ 'amalaki_x1.png' | asset_url }}" alt="1 Frasco Amalaki" width="150" height="150" loading="lazy">
        <div class="ama-bundle-pricing">
          <span class="ama-b-old">$95.000</span>
          <div class="ama-b-current">$74.900 <small>COP</small></div>
          <span class="ama-b-tag green">AHORRAS $20.100</span>
        </div>
        <ul class="ama-bundle-perks">
          <li>✓ 1 Frasco de 500 gramos</li>
          <li>✓ Envío Gratis a Toda Colombia</li>
          <li>✓ Pagas al recibir en casa</li>
        </ul>
        <button type="button" class="ama-bundle-btn secondary">ELEGIR ESTE PAQUETE</button>
      </div>

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      <div class="ama-bundle-card featured" onclick="openAmalakiModal('46348451905710', 124900, 'Paquete x 2 (Más Vendido)')">
        <div class="ama-bundle-ribbon">★ MÁS VENDIDO · RECOMENDADO</div>
        <div class="ama-bundle-top">
          <h3>Lleva 2 Frascos</h3>
          <p class="ama-bundle-subtitle">Tratamiento continuo de 60 días</p>
        </div>
        <img class="ama-bundle-img" src="{{ 'amalaki_x2.png' | asset_url }}" alt="2 Frascos Amalaki" width="160" height="150" loading="lazy">
        <div class="ama-bundle-pricing">
          <span class="ama-b-old">$190.000</span>
          <div class="ama-b-current">$124.900 <small>COP</small></div>
          <span class="ama-b-unit">Solo $62.450 por frasco</span>
          <span class="ama-b-tag gold">AHORRAS $65.100 · EL MÁS POPULAR</span>
        </div>
        <ul class="ama-bundle-perks">
          <li>⭐ Tratamiento Completo 1.000 gramos</li>
          <li>✓ 2 Frascos de 500 g</li>
          <li>✓ Envío Prioritario 100% Gratis</li>
          <li>✓ Pago Contraentrega en casa</li>
        </ul>
        <button type="button" class="ama-bundle-btn primary">ELEGIR ESTE PAQUETE</button>
      </div>

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      <div class="ama-bundle-card" onclick="openAmalakiModal('46348451938478', 164900, 'Paquete x 3 (Mayor Ahorro)')">
        <div class="ama-bundle-badge-top">MÁXIMO AHORRO</div>
        <div class="ama-bundle-top">
          <h3>Lleva 3 Frascos</h3>
          <p class="ama-bundle-subtitle">Renovación antioxidante de 90 días</p>
        </div>
        <img class="ama-bundle-img" src="{{ 'amalaki_x3.png' | asset_url }}" alt="3 Frascos Amalaki" width="170" height="150" loading="lazy">
        <div class="ama-bundle-pricing">
          <span class="ama-b-old">$285.000</span>
          <div class="ama-b-current">$164.900 <small>COP</small></div>
          <span class="ama-b-unit">Solo $54.966 por frasco</span>
          <span class="ama-b-tag ruby">AHORRO MASIVO DE $120.100</span>
        </div>
        <ul class="ama-bundle-perks">
          <li>✓ 3 Frascos de 500 g (1.500 g total)</li>
          <li>✓ Envío Prioritario 100% Gratis</li>
          <li>✓ Pago Contraentrega en casa</li>
        </ul>
        <button type="button" class="ama-bundle-btn secondary">ELEGIR ESTE PAQUETE</button>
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
      "label": "Badge Sección",
      "default": "PROMOCIONES EXCLUSIVAS DE HOY"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Mientras más llevas, menos pagas por frasco"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Elige tu tratamiento de renovación antioxidante y colágeno. Envío 100% gratis a toda Colombia y pagas solo cuando el repartidor te entregue en casa."
    }
  ]
}
{% endschema %}
'''

# 7. ama-cod-steps.liquid
SECTIONS['ama-cod-steps.liquid'] = '''<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="ama-steps-section ama-amalaki-section" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.badge | default: 'CERO RIESGOS · 100% SEGURO' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: '¿Cómo funciona tu pedido contraentrega?' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'Comprar en World TV es tan fácil y confiable como recibir a un amigo en casa.' }}</p>
    </div>

    <div class="ama-steps-grid">
      
      <div class="ama-step-card">
        <div class="ama-step-num">1</div>
        <h3>Pides en 30 Segundos</h3>
        <p>Completas el formulario con tu dirección y teléfono. No te pedimos tarjetas de crédito ni transferencias previas.</p>
      </div>

      <div class="ama-step-card">
        <div class="ama-step-num">2</div>
        <h3>Despacho Exprés Gratis</h3>
        <p>Preparamos tu paquete y lo enviamos con transportadoras aliadas (Envía, Coordinadora o Servientrega) con código de guía.</p>
      </div>

      <div class="ama-step-card">
        <div class="ama-step-num">3</div>
        <h3>Pagas al Recibir en Casa</h3>
        <p>El repartidor llega a tu puerta, revisas tu pedido y pagas el valor exacto en efectivo. ¡Sin sorpresas ni cobros ocultos!</p>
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
      "label": "Badge Sección",
      "default": "CERO RIESGOS · 100% SEGURO"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "¿Cómo funciona tu pedido contraentrega?"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Comprar en World TV es tan fácil y confiable como recibir a un amigo en casa."
    }
  ]
}
{% endschema %}
'''

# 8. ama-order-form.liquid
SECTIONS['ama-order-form.liquid'] = '''<!-- 8. FORMULARIO DIRECTO INLINE EN LA PÁGINA -->
<section class="ama-order-form-section ama-amalaki-section" id="pedido-directo" {{ section.shopify_attributes }}>
  <div class="ama-section-container small">
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.tag | default: 'PEDIDO RÁPIDO SIN TARJETAS' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: 'Diligencia tus datos de entrega' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'Envío prioritario gratis a toda Colombia. Pagas en efectivo al recibir.' }}</p>
    </div>

    <form class="ama-order-card" id="amaInlineOrderForm" onsubmit="submitAmalakiInlineOrder(event)">
      
      <!-- Selector de Paquete Integrado -->
      <div class="ama-form-packages-block">
        <label class="ama-form-label">Selecciona tu Paquete:</label>
        <div class="ama-modal-packages" id="amaInlinePackages">
          
          <label class="ama-modal-pkg-item" onclick="selectAmalakiInlinePkg('46348453642414', 74900, '1 Frasco (500g)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="ama_inline_pack" value="46348453642414">
              <div class="ama-modal-pkg-info">
                <strong>1 Frasco (500g) · Tratamiento 30 días</strong>
                <span>Envío 100% Gratis a Colombia</span>
              </div>
            </div>
            <div class="ama-modal-pkg-price">$74.900</div>
          </label>

          <label class="ama-modal-pkg-item active" onclick="selectAmalakiInlinePkg('46348451905710', 124900, 'Paquete x 2 (Más Vendido)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="ama_inline_pack" value="46348451905710" checked>
              <div class="ama-modal-pkg-info">
                <strong>2 Frascos (1.000g) · MÁS POPULAR</strong>
                <span>Tratamiento 60 días · Ahorras $65.100</span>
              </div>
            </div>
            <div class="ama-modal-pkg-price">$124.900</div>
          </label>

          <label class="ama-modal-pkg-item" onclick="selectAmalakiInlinePkg('46348451938478', 164900, 'Paquete x 3 (Mayor Ahorro)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="ama_inline_pack" value="46348451938478">
              <div class="ama-modal-pkg-info">
                <strong>3 Frascos (1.500g) · MÁXIMO AHORRO</strong>
                <span>Tratamiento 90 días · Ahorras $120.100</span>
              </div>
            </div>
            <div class="ama-modal-pkg-price">$164.900</div>
          </label>

        </div>
      </div>

      <!-- Campos de Entrega -->
      <div class="ama-form-group">
        <label for="amaInlineNombre">Nombre y Apellido Completo *</label>
        <input type="text" id="amaInlineNombre" required placeholder="Ej: Marcela Gómez Restrepo">
      </div>

      <div class="ama-form-group">
        <label for="amaInlineTelefono">Teléfono Celular (WhatsApp) *</label>
        <input type="tel" id="amaInlineTelefono" required placeholder="Ej: 310 123 4567">
      </div>

      <div class="ama-form-row">
        <div class="ama-form-group">
          <label for="amaInlineDepto">Departamento *</label>
          <select id="amaInlineDepto" required onchange="updateAmalakiInlineCities()">
            <option value="">Selecciona tu departamento...</option>
            <option value="Antioquia">Antioquia</option>
            <option value="Bogotá D.C.">Bogotá D.C.</option>
            <option value="Valle del Cauca">Valle del Cauca</option>
            <option value="Cundinamarca">Cundinamarca</option>
            <option value="Atlántico">Atlántico</option>
            <option value="Santander">Santander</option>
            <option value="Bolívar">Bolívar</option>
            <option value="Tolima">Tolima</option>
            <option value="Caldas">Caldas</option>
            <option value="Risaralda">Risaralda</option>
            <option value="Huila">Huila</option>
            <option value="Boyacá">Boyacá</option>
            <option value="Meta">Meta</option>
            <option value="Norte de Santander">Norte de Santander</option>
            <option value="Quindío">Quindío</option>
            <option value="Cesar">Cesar</option>
            <option value="Córdoba">Córdoba</option>
            <option value="Cauca">Cauca</option>
            <option value="Nariño">Nariño</option>
            <option value="Magdalena">Magdalena</option>
            <option value="Sucre">Sucre</option>
            <option value="La Guajira">La Guajira</option>
            <option value="Casanare">Casanare</option>
            <option value="Caquetá">Caquetá</option>
            <option value="Chocó">Chocó</option>
            <option value="Putumayo">Putumayo</option>
            <option value="Arauca">Arauca</option>
            <option value="Amazonas">Amazonas</option>
            <option value="Guaviare">Guaviare</option>
            <option value="San Andrés">San Andrés y Providencia</option>
            <option value="Vichada">Vichada</option>
            <option value="Vaupés">Vaupés</option>
            <option value="Guainía">Guainía</option>
          </select>
        </div>

        <div class="ama-form-group">
          <label for="amaInlineCiudad">Ciudad / Municipio *</label>
          <input type="text" id="amaInlineCiudad" required placeholder="Ej: Medellín / Envigado">
        </div>
      </div>

      <div class="ama-form-group">
        <label for="amaInlineDireccion">Dirección Completa de Entrega *</label>
        <input type="text" id="amaInlineDireccion" required placeholder="Ej: Calle 45 # 12-34 Apto 302 / Barrio El Poblado">
      </div>

      <div class="ama-form-group">
        <label for="amaInlineNotas">Instrucciones de Entrega (Opcional)</label>
        <input type="text" id="amaInlineNotas" placeholder="Ej: Dejar en portería o llamar antes de entregar">
      </div>

      <!-- Resumen del Pedido -->
      <div class="ama-order-summary">
        <div class="ama-sum-row">
          <span>Producto:</span>
          <strong id="amaInlineSumTitle">Paquete x 2 (Más Vendido)</strong>
        </div>
        <div class="ama-sum-row">
          <span>Envío a Colombia:</span>
          <strong class="ama-free-shipping">¡GRATIS! ($0)</strong>
        </div>
        <div class="ama-sum-row total">
          <span>Total a Pagar en Efectivo:</span>
          <strong id="amaInlineSumTotal">$124.900 COP</strong>
        </div>
      </div>

      <!-- Botón de Confirmación -->
      <button type="submit" class="ama-form-submit-btn">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
        <span>CONFIRMAR PEDIDO CONTRAENTREGA</span>
      </button>

      <p class="ama-form-security-note">
        🔒 Tus datos están protegidos. Te contactaremos por WhatsApp para enviarte el número de guía de tu despacho.
      </p>

    </form>
  </div>
</section>

{% schema %}
{
  "name": "8. Formulario de Pedido",
  "settings": [
    {
      "type": "text",
      "id": "tag",
      "label": "Tag Superior",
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
      "label": "Texto Introductorio",
      "default": "Envío prioritario gratis a toda Colombia. Pagas en efectivo al recibir."
    }
  ]
}
{% endschema %}
'''

# 9. ama-reviews.liquid
SECTIONS['ama-reviews.liquid'] = '''<!-- 9. OPINIONES DE CLIENTES REALES -->
<section class="ama-reviews-section ama-amalaki-section" id="testimonios" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.badge | default: 'TESTIMONIOS REALES' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: 'Lo que dicen quienes ya toman Amalaki a diario' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'Más de 10.200 colombianos han recuperado su vitalidad, salud dérmica y bienestar digestivo.' }}</p>
    </div>

    <div class="ama-reviews-grid">
      
      <div class="ama-review-card">
        <div class="ama-rev-top">
          <div class="ama-rev-avatar">CC</div>
          <div>
            <h4>Claudia Patricia Cardona</h4>
            <span class="ama-rev-city">Medellín, Antioquia</span>
          </div>
          <span class="ama-verified-badge">✓ Verificado</span>
        </div>
        <div class="ama-rev-stars">★★★★★</div>
        <p class="ama-rev-text">"Llevaba meses sintiéndome agotada y con la piel muy opaca. Desde la segunda semana de tomar Amalaki noté un cambio gigante en mi energía y el cabello se me cae muchísimo menos. Además el sabor es delicioso, no parece medicina. Recomendadísimo."</p>
      </div>

      <div class="ama-review-card">
        <div class="ama-rev-top">
          <div class="ama-rev-avatar">AL</div>
          <div>
            <h4>Andrés Felipe Lozano</h4>
            <span class="ama-rev-city">Bogotá D.C.</span>
          </div>
          <span class="ama-verified-badge">✓ Verificado</span>
        </div>
        <div class="ama-rev-stars">★★★★★</div>
        <p class="ama-rev-text">"Pedí el paquete de 2 frascos para mi esposa y para mí. Llegó súper rápido a Suba en 2 días y le pagué al repartidor en efectivo. El té verde con colágeno y amalaki nos sienta de maravilla todas las mañanas. Excelente producto de World TV."</p>
      </div>

      <div class="ama-review-card">
        <div class="ama-rev-top">
          <div class="ama-rev-avatar">MR</div>
          <div>
            <h4>Martha Lucía Ramírez</h4>
            <span class="ama-rev-city">Cali, Valle del Cauca</span>
          </div>
          <span class="ama-verified-badge">✓ Verificado</span>
        </div>
        <div class="ama-rev-stars">★★★★★</div>
        <p class="ama-rev-text">"Mis uñas se quebraban de la nada y las líneas de expresión me preocupaban bastante a mis 48 años. Con Amalaki siento la piel más elástica, hidratada y las uñas durísimas. Es mi nuevo infaltable todas las mañanas."</p>
      </div>

    </div>
  </div>
</section>

{% schema %}
{
  "name": "9. Opiniones y Reseñas",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "TESTIMONIOS REALES"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Lo que dicen quienes ya toman Amalaki a diario"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Más de 10.200 colombianos han recuperado su vitalidad, salud dérmica y bienestar digestivo."
    }
  ]
}
{% endschema %}
'''

# 10. ama-faq.liquid
SECTIONS['ama-faq.liquid'] = '''<!-- 10. PREGUNTAS FRECUENTES -->
<section class="ama-faq-section ama-amalaki-section" id="faq" {{ section.shopify_attributes }}>
  <div class="ama-section-container small">
    <div class="ama-section-header">
      <span class="ama-section-badge">{{ section.settings.badge | default: 'RESOLVEMOS TUS DUDAS' }}</span>
      <h2 class="ama-section-title">{{ section.settings.title | default: 'Preguntas Frecuentes sobre Amalaki' }}</h2>
      <p class="ama-section-lead">{{ section.settings.lead | default: 'Todo lo que necesitas saber antes de iniciar tu tratamiento.' }}</p>
    </div>

    <div class="ama-faq-list">
      
      <details class="ama-faq-item">
        <summary>¿Cómo se debe tomar Amalaki y cuánto dura cada frasco?</summary>
        <div class="ama-faq-answer">
          <p>Se recomienda tomar una porción (2 cucharadas soperas o 15-20 ml) diluida en un vaso de agua o tu bebida favorita una o dos veces al día, preferiblemente en la mañana antes del desayuno. Cada frasco de 500 gramos rinde aproximadamente entre 25 a 30 días de tratamiento continuo.</p>
        </div>
      </details>

      <details class="ama-faq-item">
        <summary>¿Tiene Registro Sanitario Oficial INVIMA?</summary>
        <div class="ama-faq-answer">
          <p>Sí, por supuesto. Amalaki cuenta con Registro Sanitario oficial INVIMA para alimentos y bebidas funcionales en Colombia, garantizando su inocuidad, pureza botánica y altos estándares de fabricación.</p>
        </div>
      </details>

      <details class="ama-faq-item">
        <summary>¿En cuánto tiempo se comienzan a notar los resultados?</summary>
        <div class="ama-faq-answer">
          <p>Los efectos sobre la energía celular, vitalidad y digestión se sienten desde la primera semana. Para beneficios estructurales como elasticidad en la piel, fortalecimiento capilar y firmeza en las uñas, los mayores resultados se consolidan entre los 30 y 60 días de uso continuo.</p>
        </div>
      </details>

      <details class="ama-faq-item">
        <summary>¿Tiene azúcares añadidos o calorías vacías?</summary>
        <div class="ama-faq-answer">
          <p>No. Nuestra fórmula está completamente libre de azúcares refinados añadidos, siendo apta para personas que cuidan sus niveles de glucosa o llevan estilos de vida saludables.</p>
        </div>
      </details>

      <details class="ama-faq-item">
        <summary>¿Cómo es el proceso de entrega y pago en casa?</summary>
        <div class="ama-faq-answer">
          <p>Diligencias el formulario con tus datos. Nosotros despachamos inmediatamente por transportadora oficial (Envía, Coordinadora o Servientrega). En un plazo de 24 a 48 horas en ciudades principales (3 a 5 días en otros municipios) recibes tu producto y le pagas en efectivo al repartidor.</p>
        </div>
      </details>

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
      "label": "Badge Sección",
      "default": "RESOLVEMOS TUS DUDAS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Preguntas Frecuentes sobre Amalaki"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Todo lo que necesitas saber antes de iniciar tu tratamiento."
    }
  ]
}
{% endschema %}
'''

# 11. ama-sticky-bar.liquid
SECTIONS['ama-sticky-bar.liquid'] = '''<!-- 11. BARRA FLOTANTE CTA EN MÓVIL -->
<div class="ama-sticky-bottom-bar ama-amalaki-section" id="amaStickyBar" {{ section.shopify_attributes }}>
  <div class="ama-sticky-content">
    <div class="ama-sticky-info">
      <span class="ama-sticky-label">Paquete Recomendado:</span>
      <span class="ama-sticky-price" id="amaStickyPrice">$124.900 COP</span>
    </div>
    <button type="button" class="ama-sticky-btn" onclick="openAmalakiModal('46348451905710', 124900, 'Paquete x 2 (Más Vendido)')">
      <span>PEDIR AHORA</span>
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
    </button>
  </div>
</div>

{% schema %}
{
  "name": "11. Barra Flotante Móvil",
  "settings": []
}
{% endschema %}
'''

# Escribir todos los archivos de sección en shopify-theme/sections/
for filename, code in SECTIONS.items():
    path = os.path.join("shopify-theme/sections", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(code.strip() + "\n")
    print(f"Created section: {path}")

print("All 11 Amalaki sections created successfully!")
