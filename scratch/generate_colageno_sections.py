import os

SECTIONS = {}

# 1. cm-header.liquid
SECTIONS['cm-header.liquid'] = '''{%- style -%}
  {% if section.settings.nav_bg != blank %}
    #shopify-section-{{ section.id }} .cm-landing-nav { background-color: {{ section.settings.nav_bg }} !important; }
  {% endif %}
  {% if section.settings.ticker_bg != blank %}
    #shopify-section-{{ section.id }} .cm-marquee-strip { background: {{ section.settings.ticker_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .cm-nav-cta-btn { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 1. BARRA SUPERIOR DE ANUNCIO CON TICKER CONTINUO -->
<div class="cm-marquee-strip cm-colageno-section" {{ section.shopify_attributes }}>
  <div class="cm-marquee-track">
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
      <span>{{ section.settings.ticker_1 | default: 'DESPACHO PRIORITARIO HOY EN 24-48H' }}</span>
    </div>
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <span>{{ section.settings.ticker_2 | default: 'REGISTRO SANITARIO INVIMA OFICIAL' }}</span>
    </div>
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
      <span>{{ section.settings.ticker_3 | default: 'ENVÍO 100% GRATIS A TODA COLOMBIA' }}</span>
    </div>
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      <span>{{ section.settings.ticker_4 | default: 'PAGAS AL RECIBIR EN EFECTIVO EN CASA' }}</span>
    </div>

    <!-- Duplicado loop -->
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
      <span>{{ section.settings.ticker_1 | default: 'DESPACHO PRIORITARIO HOY EN 24-48H' }}</span>
    </div>
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <span>{{ section.settings.ticker_2 | default: 'REGISTRO SANITARIO INVIMA OFICIAL' }}</span>
    </div>
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
      <span>{{ section.settings.ticker_3 | default: 'ENVÍO 100% GRATIS A TODA COLOMBIA' }}</span>
    </div>
    <div class="cm-marquee-item">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
      <span>{{ section.settings.ticker_4 | default: 'PAGAS AL RECIBIR EN EFECTIVO EN CASA' }}</span>
    </div>
  </div>
</div>

<!-- NAVEGACIÓN PRINCIPAL LANDING -->
<nav class="cm-landing-nav cm-colageno-section" {{ section.shopify_attributes }}>
  <a href="/colageno-marino" class="cm-nav-logo" aria-label="World TV Colombia">
    {% if section.settings.logo != blank %}
      <img src="{{ section.settings.logo | image_url: width: 300 }}" alt="{{ shop.name }}" width="150" height="42" loading="eager">
    {% else %}
      <img src="{{ 'logo-white-text.png' | asset_url }}" alt="World TV Colombia" width="150" height="42" loading="eager">
    {% endif %}
  </a>

  <div class="cm-nav-trust-pill">
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
    <span>{{ section.settings.trust_badge | default: 'Fórmula Articular y Dérmica' }}</span>
  </div>

  <button type="button" class="cm-nav-cta-btn" onclick="openColagenoModal('47991856267438', 84900, '1 Frasco (500 ml)')">
    <span>{{ section.settings.cta_text | default: 'PEDIR CONTRAENTREGA' }}</span>
  </button>
</nav>

{% schema %}
{
  "name": "1. Header y Ticker",
  "settings": [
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
      "type": "image_picker",
      "id": "logo",
      "label": "Logo Personalizado"
    },
    {
      "type": "text",
      "id": "trust_badge",
      "label": "Badge Central",
      "default": "Fórmula Articular y Dérmica"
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
      "default": "#081214"
    },
    {
      "type": "color",
      "id": "ticker_bg",
      "label": "Fondo Ticker",
      "default": "#050C0E"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón CTA",
      "default": "#F59E0B"
    }
  ]
}
{% endschema %}
'''

# 2. cm-hero.liquid
SECTIONS['cm-hero.liquid'] = '''{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .cm-hero-section { background-color: {{ section.settings.hero_bg }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .cm-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .cm-btn-cta-master { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="cm-hero-section cm-colageno-section" {{ section.shopify_attributes }}>
  <div class="cm-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="cm-hero-visual">
      <div class="cm-visual-glow"></div>
      
      <div class="cm-badge-floating top-left">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
        <span>{{ section.settings.hero_badge_left | default: 'Fórmula Líquida · 500ml' }}</span>
      </div>

      {% if section.settings.hero_image != blank %}
        <img id="cmHeroImg" class="cm-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Colágeno Marino con Cúrcuma y Jengibre' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="cmHeroImg" class="cm-main-product-img" src="{{ 'colageno_x1.png' | asset_url }}" alt="Colágeno Marino con Cúrcuma y Jengibre" width="823" height="823" loading="eager">
      {% endif %}

      <div class="cm-badge-floating bottom-right">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        <span>{{ section.settings.hero_badge_right | default: 'Pagas Solo al Recibir' }}</span>
      </div>
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="cm-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      <div class="cm-rating-pill">
        <div class="cm-stars">★★★★★</div>
        <span class="cm-rating-text">{{ section.settings.rating_text | default: '4.9/5 · Más de 11.400 clientes satisfechos' }}</span>
        <span class="cm-tag-verified">VERIFICADO</span>
      </div>

      <!-- TITULAR DE IMPACTO -->
      <h1 class="cm-hero-headline">
        {{ section.settings.headline_part1 | default: 'Regenera tus articulaciones, rejuvenece tu piel y ' }}
        <span class="cm-accent-cyan">{{ section.settings.headline_accent | default: 'muévete sin dolor ni rigidez' }}</span>
      </h1>

      <!-- SUBTITULAR / DESCRIPCIÓN -->
      <p class="cm-hero-subheadline">
        {{ section.settings.subheadline | default: 'Bebida funcional líquida con péptidos puros de Colágeno Marino, Cúrcuma antiinflamatoria, Ajonjolí rico en calcio y Jengibre. Absorción celular inmediata para cartílagos, huesos, piel y músculos.' }}
      </p>

      <!-- TARJETA DE OFERTA RÁPIDA -->
      <div class="cm-hero-price-box">
        <div class="cm-price-row">
          <div class="cm-price-main">
            <span class="cm-price-current">{{ section.settings.price_display | default: '$84.900' }}</span>
            <span class="cm-price-currency">COP</span>
            <span class="cm-price-old">{{ section.settings.price_old | default: '$110.000' }}</span>
          </div>
          <span class="cm-discount-pill">{{ section.settings.discount_pill | default: 'AHORRA $25.100 · 1 FRASCO' }}</span>
        </div>

        <div class="cm-shipping-note">
          <span>✓ Envío Gratis a Colombia</span>
          <span>✓ Pagas al recibir en casa</span>
        </div>

        <!-- BOTÓN PRINCIPAL DE COMPRA -->
        <button type="button" class="cm-btn-cta-master" onclick="openColagenoModal('47991856267438', 84900, '1 Frasco (500 ml)')">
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
      "label": "Imagen del Hero"
    },
    {
      "type": "text",
      "id": "hero_badge_left",
      "label": "Badge Flotante Izquierdo",
      "default": "Fórmula Líquida · 500ml"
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
      "default": "4.9/5 · Más de 11.400 clientes satisfechos"
    },
    {
      "type": "text",
      "id": "headline_part1",
      "label": "Titular (Parte 1)",
      "default": "Regenera tus articulaciones, rejuvenece tu piel y "
    },
    {
      "type": "text",
      "id": "headline_accent",
      "label": "Titular (Parte Destacada)",
      "default": "muévete sin dolor ni rigidez"
    },
    {
      "type": "textarea",
      "id": "subheadline",
      "label": "Subtitular",
      "default": "Bebida funcional líquida con péptidos puros de Colágeno Marino, Cúrcuma antiinflamatoria, Ajonjolí rico en calcio y Jengibre. Absorción celular inmediata para cartílagos, huesos, piel y músculos."
    },
    {
      "type": "text",
      "id": "price_display",
      "label": "Precio Actual",
      "default": "$84.900"
    },
    {
      "type": "text",
      "id": "price_old",
      "label": "Precio Tachado",
      "default": "$110.000"
    },
    {
      "type": "text",
      "id": "discount_pill",
      "label": "Etiqueta Descuento",
      "default": "AHORRA $25.100 · 1 FRASCO"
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
      "default": "#081214"
    },
    {
      "type": "color",
      "id": "price_color",
      "label": "Color Precio",
      "default": "#00E5FF"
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

# 3. cm-credentials.liquid
SECTIONS['cm-credentials.liquid'] = '''<!-- 3. BARRA DE CONFIANZA Y CERTIFICACIONES -->
<section class="cm-trust-bar-section cm-colageno-section" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-trust-grid">
      
      <div class="cm-trust-card">
        <div class="cm-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        </div>
        <div class="cm-trust-text">
          <h4>{{ section.settings.t1_title | default: 'Registro Sanitario INVIMA' }}</h4>
          <p>{{ section.settings.t1_sub | default: 'Fórmula 100% legal y segura en Colombia' }}</p>
        </div>
      </div>

      <div class="cm-trust-card">
        <div class="cm-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><path d="M12 6v6l4 2"></path></svg>
        </div>
        <div class="cm-trust-text">
          <h4>{{ section.settings.t2_title | default: 'Péptidos Marinos Puros' }}</h4>
          <p>{{ section.settings.t2_sub | default: 'Mayor absorción que el colágeno bovino' }}</p>
        </div>
      </div>

      <div class="cm-trust-card">
        <div class="cm-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#06B6D4" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
        </div>
        <div class="cm-trust-text">
          <h4>{{ section.settings.t3_title | default: 'Cúrcuma + Jengibre' }}</h4>
          <p>{{ section.settings.t3_sub | default: 'Poderoso antiinflamatorio articular' }}</p>
        </div>
      </div>

      <div class="cm-trust-card">
        <div class="cm-trust-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
        </div>
        <div class="cm-trust-text">
          <h4>{{ section.settings.t4_title | default: 'Pago Contraentrega' }}</h4>
          <p>{{ section.settings.t4_sub | default: 'Pagas al repartidor al recibir en casa' }}</p>
        </div>
      </div>

    </div>
  </div>
</section>

{% schema %}
{
  "name": "3. Credenciales",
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
      "default": "Fórmula 100% legal y segura en Colombia"
    },
    {
      "type": "text",
      "id": "t2_title",
      "label": "Título 2",
      "default": "Péptidos Marinos Puros"
    },
    {
      "type": "text",
      "id": "t2_sub",
      "label": "Subtítulo 2",
      "default": "Mayor absorción que el colágeno bovino"
    },
    {
      "type": "text",
      "id": "t3_title",
      "label": "Título 3",
      "default": "Cúrcuma + Jengibre"
    },
    {
      "type": "text",
      "id": "t3_sub",
      "label": "Subtítulo 3",
      "default": "Poderoso antiinflamatorio articular"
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
      "default": "Pagas al repartidor al recibir en casa"
    }
  ]
}
{% endschema %}
'''

# 4. cm-benefits.liquid
SECTIONS['cm-benefits.liquid'] = '''<!-- 4. BENEFICIOS Y CIENCIA ARTICULAR -->
<section class="cm-benefits-section cm-colageno-section" id="beneficios" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.badge | default: 'BIENESTAR INTEGRAL ARTICULAR Y DÉRMICO' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: '¿Por qué el Colágeno Marino transforma tu movilidad y tu piel?' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'El colágeno marino tiene un peso molecular menor, lo que permite que tu cuerpo lo absorba hasta 1.5 veces más rápido que otras fuentes de colágeno.' }}</p>
    </div>

    <div class="cm-benefits-grid">
      
      <div class="cm-benefit-card">
        <div class="cm-b-icon cyan">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00E5FF" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        </div>
        <h3>Alivio y Flexibilidad Articular</h3>
        <p>Regenera el líquido sinovial y nutre el cartílago de rodillas, cadera, hombros y manos, eliminando la molesta rigidez matutina.</p>
      </div>

      <div class="cm-benefit-card">
        <div class="cm-b-icon amber">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v8M8 12h8"></path></svg>
        </div>
        <h3>Efecto Antiinflamatorio con Cúrcuma</h3>
        <p>La curcumina pura combinada con jengibre frena la inflamación de tendones y ligamentos de forma 100% natural sin dañar tu estómago.</p>
      </div>

      <div class="cm-benefit-card">
        <div class="cm-b-icon teal">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#06B6D4" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
        </div>
        <h3>Piel Firme, Tersa y Sin Flacidez</h3>
        <p>El colágeno marino Tipo I estimula la elasticidad de la dermis profunda, atenuando arrugas y devolviéndole la hidratación a tu rostro.</p>
      </div>

      <div class="cm-benefit-card">
        <div class="cm-b-icon gold">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
        </div>
        <h3>Huesos Fuertes con Calcio de Ajonjolí</h3>
        <p>El ajonjolí es una de las mayores fuentes vegetales de calcio, magnesio y zinc, reforzando la densidad ósea y previniendo desgastes.</p>
      </div>

      <div class="cm-benefit-card">
        <div class="cm-b-icon green">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
        </div>
        <h3>Cabello Grueso y Uñas Irrompibles</h3>
        <p>Nutre la queratina capilar desde el folículo, reduciendo la caída excesiva y engrosando uñas frágiles y quebradizas.</p>
      </div>

      <div class="cm-benefit-card">
        <div class="cm-b-icon ocean">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
        </div>
        <h3>Absorción Líquida Instantánea</h3>
        <p>Al ser una fórmula líquida biodisponible, no requieres batidoras ni tienes que tragar pastillas secas. Tu cuerpo lo asimila al instante.</p>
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
      "default": "BIENESTAR INTEGRAL ARTICULAR Y DÉRMICO"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "¿Por qué el Colágeno Marino transforma tu movilidad y tu piel?"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "El colágeno marino tiene un peso molecular menor, lo que permite que tu cuerpo lo absorba hasta 1.5 veces más rápido que otras fuentes de colágeno."
    }
  ]
}
{% endschema %}
'''

# 5. cm-ingredients.liquid
SECTIONS['cm-ingredients.liquid'] = '''<!-- 5. INGREDIENTES ACTIVOS Y FÓRMULA -->
<section class="cm-ingredients-section cm-colageno-section" id="ingredientes" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.badge | default: 'FÓRMULA SINÉRGICA DE ORIGEN NATURAL' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: 'Ingredientes de alta pureza diseñados para tu bienestar' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'Una combinación perfecta de péptidos marinos hidrolizados con superalimentos antiinflamatorios milenarios.' }}</p>
    </div>

    <div class="cm-ing-grid">
      
      <div class="cm-ing-card">
        <img class="cm-ing-icon-img" src="{{ 'colagenomarino_ing_colageno.png' | asset_url }}" alt="Colágeno Marino" width="60" height="60" loading="lazy">
        <div class="cm-ing-badge">Péptidos Bioactivos</div>
        <h3>Colágeno Marino</h3>
        <p>Péptidos marinos hidrolizados de máxima pureza que estimulan la síntesis de cartílago articular y regeneran la estructura de la piel.</p>
      </div>

      <div class="cm-ing-card">
        <img class="cm-ing-icon-img" src="{{ 'colagenomarino_ing_curcuma.png' | asset_url }}" alt="Cúrcuma" width="60" height="60" loading="lazy">
        <div class="cm-ing-badge">Curcumina Activa</div>
        <h3>Cúrcuma</h3>
        <p>Potente desinflamante natural que protege el tejido conectivo y alivia molestias crónicas en articulaciones y músculos.</p>
      </div>

      <div class="cm-ing-card">
        <img class="cm-ing-icon-img" src="{{ 'colagenomarino_ing_ajonjoli.png' | asset_url }}" alt="Ajonjolí" width="60" height="60" loading="lazy">
        <div class="cm-ing-badge">Calcio y Minerales</div>
        <h3>Ajonjolí</h3>
        <p>Semillas ricas en calcio bioasimilable, magnesio, fósforo y ácidos grasos que fortalecen la densidad ósea y el sistema cardiovascular.</p>
      </div>

      <div class="cm-ing-card">
        <img class="cm-ing-icon-img" src="{{ 'colagenomarino_ing_jengibre.png' | asset_url }}" alt="Jengibre" width="60" height="60" loading="lazy">
        <div class="cm-ing-badge">Gingeroles Puros</div>
        <h3>Jengibre</h3>
        <p>Estimula la microcirculación hacia las extremidades, apoya la digestión y potencia la acción antiinflamatoria de la cúrcuma.</p>
      </div>

    </div>

    <!-- MODO DE USO E IMAGEN DE RESPALDO -->
    <div class="cm-usage-banner">
      <div class="cm-usage-card">
        <span class="cm-section-badge">RUTINA DIARIA FÁCIL</span>
        <h3>¿Cómo se toma el Colágeno Marino?</h3>
        <ul class="cm-usage-list">
          <li><strong>Dosis:</strong> Toma 1 cucharada sopera (15-20 ml) una vez al día.</li>
          <li><strong>Momento ideal:</strong> En la mañana en ayunas o antes del desayuno para máxima absorción.</li>
          <li><strong>Preparación:</strong> Puedes tomarlo directamente o diluido en un vaso de agua o jugo natural.</li>
          <li><strong>Rendimiento:</strong> Cada frasco rinde 30 días de tratamiento continuo.</li>
        </ul>
      </div>
      <div class="cm-usage-visual">
        <img src="{{ 'colageno_marino_back.jpeg' | asset_url }}" alt="Rutina de Bienestar Colágeno Marino" width="500" height="350" loading="lazy">
      </div>
    </div>

  </div>
</section>

{% schema %}
{
  "name": "5. Ingredientes",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "FÓRMULA SINÉRGICA DE ORIGEN NATURAL"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Ingredientes de alta pureza diseñados para tu bienestar"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Una combinación perfecta de péptidos marinos hidrolizados con superalimentos antiinflamatorios milenarios."
    }
  ]
}
{% endschema %}
'''

# 6. cm-pricing.liquid
SECTIONS['cm-pricing.liquid'] = '''<!-- 6. TABLA DE PAQUETES Y PRECIOS PROMOCIONALES -->
<section class="cm-pricing-section cm-colageno-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.badge | default: 'PROMOCIONES EXCLUSIVAS DE HOY' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: 'Mientras más llevas, menos pagas por frasco' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'Elige tu tratamiento de bienestar articular y celular. Envío 100% gratis a toda Colombia y pagas solo cuando el repartidor te entregue en casa.' }}</p>
    </div>

    <div class="cm-bundles-grid">
      
      <!-- PAQUETE 1: 1 FRASCO -->
      <div class="cm-bundle-card" onclick="openColagenoModal('47991856267438', 84900, '1 Frasco (500 ml)')">
        <div class="cm-bundle-top">
          <h3>Lleva 1 Frasco</h3>
          <p class="cm-bundle-subtitle">Tratamiento inicial de 30 días</p>
        </div>
        <img class="cm-bundle-img" src="{{ 'colageno_x1.png' | asset_url }}" alt="1 Frasco Colágeno Marino" width="130" height="150" loading="lazy">
        <div class="cm-bundle-pricing">
          <span class="cm-b-old">$110.000</span>
          <div class="cm-b-current">$84.900 <small>COP</small></div>
          <span class="cm-b-tag green">AHORRAS $25.100</span>
        </div>
        <ul class="cm-bundle-perks">
          <li>✓ 1 Frasco de 500 ml</li>
          <li>✓ Envío Gratis a Toda Colombia</li>
          <li>✓ Pagas al recibir en casa</li>
        </ul>
        <button type="button" class="cm-bundle-btn secondary">ELEGIR ESTE PAQUETE</button>
      </div>

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      <div class="cm-bundle-card featured" onclick="openColagenoModal('47991856300206', 144900, 'Paquete x 2 (Más Vendido)')">
        <div class="cm-bundle-ribbon">★ MÁS VENDIDO · RECOMENDADO</div>
        <div class="cm-bundle-top">
          <h3>Lleva 2 Frascos</h3>
          <p class="cm-bundle-subtitle">Tratamiento continuo de 60 días</p>
        </div>
        <img class="cm-bundle-img" src="{{ 'colageno_x2.png' | asset_url }}" alt="2 Frascos Colágeno Marino" width="150" height="150" loading="lazy">
        <div class="cm-bundle-pricing">
          <span class="cm-b-old">$220.000</span>
          <div class="cm-b-current">$144.900 <small>COP</small></div>
          <span class="cm-b-unit">Solo $72.450 por frasco</span>
          <span class="cm-b-tag gold">AHORRAS $75.100 · EL MÁS POPULAR</span>
        </div>
        <ul class="cm-bundle-perks">
          <li>⭐ Tratamiento Completo 1.000 ml</li>
          <li>✓ 2 Frascos de 500 ml</li>
          <li>✓ Envío Prioritario 100% Gratis</li>
          <li>✓ Pago Contraentrega en casa</li>
        </ul>
        <button type="button" class="cm-bundle-btn primary">ELEGIR ESTE PAQUETE</button>
      </div>

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      <div class="cm-bundle-card" onclick="openColagenoModal('47991856332974', 184900, 'Paquete x 3 (Mayor Ahorro)')">
        <div class="cm-bundle-badge-top">MÁXIMO AHORRO</div>
        <div class="cm-bundle-top">
          <h3>Lleva 3 Frascos</h3>
          <p class="cm-bundle-subtitle">Renovación articular de 90 días</p>
        </div>
        <img class="cm-bundle-img" src="{{ 'colageno_x3.png' | asset_url }}" alt="3 Frascos Colágeno Marino" width="165" height="150" loading="lazy">
        <div class="cm-bundle-pricing">
          <span class="cm-b-old">$330.000</span>
          <div class="cm-b-current">$184.900 <small>COP</small></div>
          <span class="cm-b-unit">Solo $61.633 por frasco</span>
          <span class="cm-b-tag cyan">AHORRO MASIVO DE $145.100</span>
        </div>
        <ul class="cm-bundle-perks">
          <li>✓ 3 Frascos de 500 ml (1.500 ml total)</li>
          <li>✓ Envío Prioritario 100% Gratis</li>
          <li>✓ Pago Contraentrega en casa</li>
        </ul>
        <button type="button" class="cm-bundle-btn secondary">ELEGIR ESTE PAQUETE</button>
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
      "default": "Elige tu tratamiento de bienestar articular y celular. Envío 100% gratis a toda Colombia y pagas solo cuando el repartidor te entregue en casa."
    }
  ]
}
{% endschema %}
'''

# 7. cm-cod-steps.liquid
SECTIONS['cm-cod-steps.liquid'] = '''<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="cm-steps-section cm-colageno-section" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.badge | default: 'CERO RIESGOS · 100% SEGURO' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: '¿Cómo funciona tu pedido contraentrega?' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'Comprar en World TV es seguro, rápido y sin adelantar dinero.' }}</p>
    </div>

    <div class="cm-steps-grid">
      
      <div class="cm-step-card">
        <div class="cm-step-num">1</div>
        <h3>Pides en 30 Segundos</h3>
        <p>Llenas el formulario con tus datos de envío. No necesitas tarjeta de crédito ni transferencias.</p>
      </div>

      <div class="cm-step-card">
        <div class="cm-step-num">2</div>
        <h3>Despacho Exprés Gratis</h3>
        <p>Enviamos tu pedido con Envía, Coordinadora o Servientrega con guía de rastreo oficial.</p>
      </div>

      <div class="cm-step-card">
        <div class="cm-step-num">3</div>
        <h3>Pagas al Recibir en Casa</h3>
        <p>El mensajero llega a tu dirección, recibes tu Colágeno Marino y pagas en efectivo.</p>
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
      "default": "Comprar en World TV es seguro, rápido y sin adelantar dinero."
    }
  ]
}
{% endschema %}
'''

# 8. cm-order-form.liquid
SECTIONS['cm-order-form.liquid'] = '''<!-- 8. FORMULARIO DIRECTO INLINE EN LA PÁGINA -->
<section class="cm-order-form-section cm-colageno-section" id="pedido-directo" {{ section.shopify_attributes }}>
  <div class="cm-section-container small">
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.tag | default: 'PEDIDO RÁPIDO SIN TARJETAS' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: 'Diligencia tus datos de entrega' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'Envío prioritario gratis a toda Colombia. Pagas en efectivo al recibir.' }}</p>
    </div>

    <form class="cm-order-card" id="cmInlineOrderForm" onsubmit="submitColagenoInlineOrder(event)">
      
      <!-- Selector de Paquete Integrado -->
      <div class="cm-form-packages-block">
        <label class="cm-form-label">Selecciona tu Paquete:</label>
        <div class="cm-modal-packages" id="cmInlinePackages">
          
          <label class="cm-modal-pkg-item" onclick="selectColagenoInlinePkg('47991856267438', 84900, '1 Frasco (500 ml)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="cm_inline_pack" value="47991856267438">
              <div class="cm-modal-pkg-info">
                <strong>1 Frasco (500 ml) · Tratamiento 30 días</strong>
                <span>Envío 100% Gratis a Colombia</span>
              </div>
            </div>
            <div class="cm-modal-pkg-price">$84.900</div>
          </label>

          <label class="cm-modal-pkg-item active" onclick="selectColagenoInlinePkg('47991856300206', 144900, 'Paquete x 2 (Más Vendido)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="cm_inline_pack" value="47991856300206" checked>
              <div class="cm-modal-pkg-info">
                <strong>2 Frascos (1.000 ml) · MÁS POPULAR</strong>
                <span>Tratamiento 60 días · Ahorras $75.100</span>
              </div>
            </div>
            <div class="cm-modal-pkg-price">$144.900</div>
          </label>

          <label class="cm-modal-pkg-item" onclick="selectColagenoInlinePkg('47991856332974', 184900, 'Paquete x 3 (Mayor Ahorro)', this)">
            <div style="display: flex; align-items: center;">
              <input type="radio" name="cm_inline_pack" value="47991856332974">
              <div class="cm-modal-pkg-info">
                <strong>3 Frascos (1.500 ml) · MÁXIMO AHORRO</strong>
                <span>Tratamiento 90 días · Ahorras $145.100</span>
              </div>
            </div>
            <div class="cm-modal-pkg-price">$184.900</div>
          </label>

        </div>
      </div>

      <!-- Campos de Entrega -->
      <div class="cm-form-group">
        <label for="cmInlineNombre">Nombre y Apellido Completo *</label>
        <input type="text" id="cmInlineNombre" required placeholder="Ej: Patricia Elena Morales">
      </div>

      <div class="cm-form-group">
        <label for="cmInlineTelefono">Teléfono Celular (WhatsApp) *</label>
        <input type="tel" id="cmInlineTelefono" required placeholder="Ej: 310 123 4567">
      </div>

      <div class="cm-form-row">
        <div class="cm-form-group">
          <label for="cmInlineDepto">Departamento *</label>
          <select id="cmInlineDepto" required>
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
          </select>
        </div>

        <div class="cm-form-group">
          <label for="cmInlineCiudad">Ciudad / Municipio *</label>
          <input type="text" id="cmInlineCiudad" required placeholder="Ej: Cali / Palmira">
        </div>
      </div>

      <div class="cm-form-group">
        <label for="cmInlineDireccion">Dirección Completa de Entrega *</label>
        <input type="text" id="cmInlineDireccion" required placeholder="Ej: Carrera 15 # 85-30 Apto 501">
      </div>

      <div class="cm-form-group">
        <label for="cmInlineNotas">Barrio o Indicaciones (Opcional)</label>
        <input type="text" id="cmInlineNotas" placeholder="Ej: Casa esquinera blanca, reja negra">
      </div>

      <!-- Resumen del Pedido -->
      <div class="cm-order-summary">
        <div class="cm-sum-row">
          <span>Producto:</span>
          <strong id="cmInlineSumTitle">Paquete x 2 (Más Vendido)</strong>
        </div>
        <div class="cm-sum-row">
          <span>Envío a Colombia:</span>
          <strong class="cm-free-shipping">¡GRATIS! ($0)</strong>
        </div>
        <div class="cm-sum-row total">
          <span>Total a Pagar en Efectivo:</span>
          <strong id="cmInlineSumTotal">$144.900 COP</strong>
        </div>
      </div>

      <!-- Botón de Confirmación -->
      <button type="submit" class="cm-form-submit-btn">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
        <span>CONFIRMAR PEDIDO CONTRAENTREGA</span>
      </button>

      <p class="cm-form-security-note">
        🔒 Tus datos están protegidos. Te contactaremos por WhatsApp con el número de guía de tu despacho.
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

# 9. cm-reviews.liquid
SECTIONS['cm-reviews.liquid'] = '''<!-- 9. OPINIONES DE CLIENTES REALES -->
<section class="cm-reviews-section cm-colageno-section" id="testimonios" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.badge | default: 'TESTIMONIOS REALES' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: 'Lo que dicen quienes ya recuperaron su movilidad' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'Más de 11.400 personas en Colombia confían en nuestro Colágeno Marino para cuidar sus articulaciones y piel.' }}</p>
    </div>

    <div class="cm-reviews-grid">
      
      <div class="cm-review-card">
        <div class="cm-rev-top">
          <div class="cm-rev-avatar">GM</div>
          <div>
            <h4>Gloria Mercedes Henao</h4>
            <span class="cm-rev-city">Medellín, Antioquia</span>
          </div>
          <span class="cm-verified-badge">✓ Verificado</span>
        </div>
        <div class="cm-rev-stars">★★★★★</div>
        <p class="cm-rev-text">"El dolor en la rodilla izquierda al bajar escaleras no me dejaba vivir en paz. Llevo 3 semanas tomando este colágeno marino con cúrcuma y el cambio ha sido milagroso. Ya puedo caminar sin esa molestia y la piel del cuello se me ve mucho más firme."</p>
      </div>

      <div class="cm-review-card">
        <div class="cm-rev-top">
          <div class="cm-rev-avatar">JA</div>
          <div>
            <h4>Jorge Alberto Cifuentes</h4>
            <span class="cm-rev-city">Bogotá D.C.</span>
          </div>
          <span class="cm-verified-badge">✓ Verificado</span>
        </div>
        <div class="cm-rev-stars">★★★★★</div>
        <p class="cm-rev-text">"Pedí el paquete de 3 frascos por la promoción. Llegó al norte de Bogotá en 48 horas y pagué contraentrega. Me encanta que sea líquido, sabe muy bien y no cae pesado como las cápsulas duras. Mis articulaciones se sienten lubricadas y flexibles."</p>
      </div>

      <div class="cm-review-card">
        <div class="cm-rev-top">
          <div class="cm-rev-avatar">SE</div>
          <div>
            <h4>Sandra Eugenia Quintero</h4>
            <span class="cm-rev-city">Bucaramanga, Santander</span>
          </div>
          <span class="cm-verified-badge">✓ Verificado</span>
        </div>
        <div class="cm-rev-stars">★★★★★</div>
        <p class="cm-rev-text">"A mis 52 años sentía crujidos en las manos y la piel muy seca. Con este colágeno marino y ajonjolí mis uñas dejaron de quebrarse y los dedos no se me inflaman en las mañanas. Producto 10 de 10."</p>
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
      "default": "Lo que dicen quienes ya recuperaron su movilidad"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Más de 11.400 personas en Colombia confían en nuestro Colágeno Marino para cuidar sus articulaciones y piel."
    }
  ]
}
{% endschema %}
'''

# 10. cm-faq.liquid
SECTIONS['cm-faq.liquid'] = '''<!-- 10. PREGUNTAS FRECUENTES -->
<section class="cm-faq-section cm-colageno-section" id="faq" {{ section.shopify_attributes }}>
  <div class="cm-section-container small">
    <div class="cm-section-header">
      <span class="cm-section-badge">{{ section.settings.badge | default: 'RESOLVEMOS TUS DUDAS' }}</span>
      <h2 class="cm-section-title">{{ section.settings.title | default: 'Preguntas Frecuentes sobre el Colágeno Marino' }}</h2>
      <p class="cm-section-lead">{{ section.settings.lead | default: 'Todo lo que necesitas saber antes de iniciar tu tratamiento.' }}</p>
    </div>

    <div class="cm-faq-list">
      
      <details class="cm-faq-item">
        <summary>¿Qué diferencia tiene el Colágeno Marino frente al colágeno bovino común?</summary>
        <div class="cm-faq-answer">
          <p>El colágeno marino contiene péptidos con un peso molecular mucho más bajo y una estructura muy similar al colágeno humano, lo que permite una absorción intestinal hasta 1.5 veces más rápida y eficiente, especialmente para el tejido cartilaginoso y la piel.</p>
        </div>
      </details>

      <details class="cm-faq-item">
        <summary>¿Cómo y a qué hora se debe tomar?</summary>
        <div class="cm-faq-answer">
          <p>Se recomienda tomar una porción (1 cucharada sopera o 15-20 ml) una vez al día, preferiblemente en ayunas o antes de la primera comida. Puedes tomarlo puro o disuelto en agua o tu jugo favorito.</p>
        </div>
      </details>

      <details class="cm-faq-item">
        <summary>¿Tiene Registro Sanitario Oficial INVIMA?</summary>
        <div class="cm-faq-answer">
          <p>Sí, cuenta con Registro Sanitario vigente otorgado por el INVIMA en Colombia, cumpliendo todos los estándares de fabricación, pureza y seguridad alimentaria.</p>
        </div>
      </details>

      <details class="cm-faq-item">
        <summary>¿En cuánto tiempo se sienten los resultados?</summary>
        <div class="cm-faq-answer">
          <p>El alivio de la rigidez articular y la sensación de movilidad suelen notarse entre los primeros 10 a 15 días. La regeneración profunda del cartílago, hidratación dérmica y firmeza capilar se consolidan a partir de las 4 a 8 semanas de uso continuo.</p>
        </div>
      </details>

      <details class="cm-faq-item">
        <summary>¿Cómo es la entrega y el pago contraentrega?</summary>
        <div class="cm-faq-answer">
          <p>Despachamos tu paquete de inmediato por transportadora nacional (Envía, Coordinadora o Servientrega) con flete 100% gratis. En 24 a 48 horas hábiles recibes en la puerta de tu casa y le pagas en efectivo al mensajero.</p>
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
      "default": "Preguntas Frecuentes sobre el Colágeno Marino"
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

# 11. cm-sticky-bar.liquid
SECTIONS['cm-sticky-bar.liquid'] = '''<!-- 11. BARRA FLOTANTE CTA EN MÓVIL -->
<div class="cm-sticky-bottom-bar cm-colageno-section" id="cmStickyBar" {{ section.shopify_attributes }}>
  <div class="cm-sticky-content">
    <div class="cm-sticky-info">
      <span class="cm-sticky-label">Paquete Recomendado:</span>
      <span class="cm-sticky-price" id="cmStickyPrice">$144.900 COP</span>
    </div>
    <button type="button" class="cm-sticky-btn" onclick="openColagenoModal('47991856300206', 144900, 'Paquete x 2 (Más Vendido)')">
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

print("All 11 Colágeno Marino sections created successfully!")
