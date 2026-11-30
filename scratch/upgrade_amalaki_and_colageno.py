import re, json

# ==============================================================================
# AMALAKI SECTIONS UPGRADE
# ==============================================================================

def upgrade_ama_hero():
    content = """{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .ama-hero-section { background-color: {{ section.settings.hero_bg }} !important; }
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
      
      {% if section.settings.hero_badge_left != blank %}
        <div class="ama-badge-floating top-left">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#F43F5E" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
          <span>{{ section.settings.hero_badge_left }}</span>
        </div>
      {% endif %}

      {% if section.settings.hero_image != blank %}
        <img id="amaHeroImg" class="ama-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Amalaki Bebida Funcional con Colágeno' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="amaHeroImg" class="ama-main-product-img" src="{{ 'amalaki_x1.png' | asset_url }}" alt="Amalaki Bebida Funcional con Colágeno" width="823" height="823" loading="eager">
      {% endif %}

      {% if section.settings.hero_badge_right != blank %}
        <div class="ama-badge-floating bottom-right">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          <span>{{ section.settings.hero_badge_right }}</span>
        </div>
      {% endif %}
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="ama-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      <div class="ama-rating-pill">
        <div class="ama-stars">★★★★★</div>
        {% if section.settings.rating_text != blank %}
          <span class="ama-rating-text">{{ section.settings.rating_text }}</span>
        {% endif %}
        {% if section.settings.verified_tag != blank %}
          <span class="ama-tag-verified">{{ section.settings.verified_tag }}</span>
        {% endif %}
      </div>

      <!-- TITULAR DE IMPACTO -->
      <h1 class="ama-hero-headline">
        {{ section.settings.headline_part1 }}
        {% if section.settings.headline_accent != blank %}
          <span class="ama-accent-rose">{{ section.settings.headline_accent }}</span>
        {% endif %}
      </h1>

      <!-- SUBTITULAR / DESCRIPCIÓN -->
      {% if section.settings.subheadline != blank %}
        <p class="ama-hero-subheadline">
          {{ section.settings.subheadline }}
        </p>
      {% endif %}

      <!-- TARJETA DE OFERTA RÁPIDA -->
      <div class="ama-hero-price-box">
        <div class="ama-price-row">
          {% if section.settings.price_display != blank %}
            <span class="ama-price-current">{{ section.settings.price_display }}</span>
          {% endif %}
          <span class="ama-price-currency">COP</span>
          {% if section.settings.price_old != blank %}
            <span class="ama-price-old">{{ section.settings.price_old }}</span>
          {% endif %}
          {% if section.settings.discount_pill != blank %}
            <span class="ama-pill-discount">{{ section.settings.discount_pill }}</span>
          {% endif %}
        </div>

        <div class="ama-micro-trust">
          {% if section.settings.micro_trust_1 != blank %}
            <div class="ama-micro-item">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.micro_trust_1 }}</span>
            </div>
          {% endif %}
          {% if section.settings.micro_trust_2 != blank %}
            <div class="ama-micro-item">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
              <span>{{ section.settings.micro_trust_2 }}</span>
            </div>
          {% endif %}
        </div>

        {% if section.settings.btn_cta_text != blank %}
          <button type="button" class="ama-btn-cta-master" onclick="openAmalakiModal('46348453642414', 74900, '1 Frasco (500g)')">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
            <span>{{ section.settings.btn_cta_text }}</span>
          </button>
        {% endif %}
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
      "label": "Imagen Principal 3D del Producto"
    },
    {
      "type": "text",
      "id": "hero_badge_left",
      "label": "Badge Flotante Superior",
      "default": "Bebida Funcional · 500g"
    },
    {
      "type": "text",
      "id": "hero_badge_right",
      "label": "Badge Flotante Inferior",
      "default": "Pagas Solo al Recibir"
    },
    {
      "type": "text",
      "id": "rating_text",
      "label": "Texto Calificación",
      "default": "4.9/5 · Más de 11.200 clientes renovados"
    },
    {
      "type": "text",
      "id": "verified_tag",
      "label": "Tag Verificado",
      "default": "VERIFICADO"
    },
    {
      "type": "text",
      "id": "headline_part1",
      "label": "Titular Parte 1",
      "default": "Piel luminosa, defensas blindadas y "
    },
    {
      "type": "text",
      "id": "headline_accent",
      "label": "Titular Acento",
      "default": "antioxidantes puros de la naturaleza"
    },
    {
      "type": "textarea",
      "id": "subheadline",
      "label": "Subtítulo Persuasivo",
      "default": "Bebida funcional con súper-fruta Amalaki (grosella de la India), Colágeno Hidrolizado, Uva, Arándanos y Vitamina C. Poderoso efecto antiedad que revitaliza cabello, uñas, articulaciones y sistema inmune."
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
      "label": "Precio Anterior",
      "default": "$95.000"
    },
    {
      "type": "text",
      "id": "discount_pill",
      "label": "Etiqueta Descuento",
      "default": "AHORRAS $20.100 · 1 FRASCO"
    },
    {
      "type": "text",
      "id": "micro_trust_1",
      "label": "Texto Micro Confianza 1",
      "default": "Envío Gratis a Colombia"
    },
    {
      "type": "text",
      "id": "micro_trust_2",
      "label": "Texto Micro Confianza 2",
      "default": "Pagas al Recibir en Casa"
    },
    {
      "type": "text",
      "id": "btn_cta_text",
      "label": "Texto Botón CTA",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "color",
      "id": "hero_bg",
      "label": "Color Fondo Sección",
      "default": "#14070A"
    },
    {
      "type": "color",
      "id": "price_color",
      "label": "Color Precio",
      "default": "#F43F5E"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón CTA",
      "default": "#E11D48"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ama-hero.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated ama-hero.liquid")

def upgrade_ama_benefits():
    content = """<!-- 4. BENEFICIOS AMALAKI -->
<section class="ama-benefits-section ama-amalaki-section" id="beneficios" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      {% if section.settings.badge != blank %}
        <span class="ama-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ama-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ama-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ama-benefits-grid">
      {% if section.settings.b1_title != blank %}
        <div class="ama-benefit-card">
          <div class="ama-b-icon rose">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F43F5E" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
          </div>
          <h3>{{ section.settings.b1_title }}</h3>
          {% if section.settings.b1_desc != blank %}
            <p>{{ section.settings.b1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b2_title != blank %}
        <div class="ama-benefit-card">
          <div class="ama-b-icon amber">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2.2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          </div>
          <h3>{{ section.settings.b2_title }}</h3>
          {% if section.settings.b2_desc != blank %}
            <p>{{ section.settings.b2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b3_title != blank %}
        <div class="ama-benefit-card">
          <div class="ama-b-icon emerald">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          </div>
          <h3>{{ section.settings.b3_title }}</h3>
          {% if section.settings.b3_desc != blank %}
            <p>{{ section.settings.b3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b4_title != blank %}
        <div class="ama-benefit-card">
          <div class="ama-b-icon purple">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#A855F7" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
          </div>
          <h3>{{ section.settings.b4_title }}</h3>
          {% if section.settings.b4_desc != blank %}
            <p>{{ section.settings.b4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
    </div>
  </div>
</section>

{% schema %}
{
  "name": "4. Beneficios",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "PODER ANTIOXIDANTE MILENARIO"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Los 4 Efectos Rejuvenecedores del Amalaki"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Considerada la fruta sagrada de la medicina ayurvédica, el Amalaki concentra hasta 20 veces más vitamina C natural que la naranja."
    },
    {
      "type": "header",
      "content": "Beneficio 1"
    },
    {
      "type": "text",
      "id": "b1_title",
      "label": "Título Beneficio 1",
      "default": "Piel Firme, Elástica y Luminosa"
    },
    {
      "type": "textarea",
      "id": "b1_desc",
      "label": "Descripción Beneficio 1",
      "default": "El colágeno hidrolizado junto a los polifenoles del amalaki estimulan los fibroblastos dérmicos, atenuando líneas de expresión y sequedad."
    },
    {
      "type": "header",
      "content": "Beneficio 2"
    },
    {
      "type": "text",
      "id": "b2_title",
      "label": "Título Beneficio 2",
      "default": "Sistema Inmune y Defensas Blindadas"
    },
    {
      "type": "textarea",
      "id": "b2_desc",
      "label": "Descripción Beneficio 2",
      "default": "Su altísima concentración de bioflavonoides y vitamina C biodisponible combate radicales libres, resfriados frecuentes y fatiga crónica."
    },
    {
      "type": "header",
      "content": "Beneficio 3"
    },
    {
      "type": "text",
      "id": "b3_title",
      "label": "Título Beneficio 3",
      "default": "Cabello Fuerte y Uñas Resistentes"
    },
    {
      "type": "textarea",
      "id": "b3_desc",
      "label": "Descripción Beneficio 3",
      "default": "Nutre el folículo piloso desde la raíz, frenando la caída prematura y devolviendo brillo y grosor al cabello y dureza a las uñas."
    },
    {
      "type": "header",
      "content": "Beneficio 4"
    },
    {
      "type": "text",
      "id": "b4_title",
      "label": "Título Beneficio 4",
      "default": "Salud Cardiovascular y Digestiva"
    },
    {
      "type": "textarea",
      "id": "b4_desc",
      "label": "Descripción Beneficio 4",
      "default": "Protege las paredes arteriales, apoya el metabolismo de los lípidos y promueve un tránsito digestivo ligero y desinflamatorio."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ama-benefits.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated ama-benefits.liquid")

def upgrade_ama_ingredients():
    content = """<!-- 5. INGREDIENTES ACTIVOS AMALAKI -->
<section class="ama-ingredients-section ama-amalaki-section" id="ingredientes" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      {% if section.settings.badge != blank %}
        <span class="ama-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ama-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ama-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ama-ing-grid">
      {% if section.settings.ing1_title != blank %}
        <div class="ama-ing-card">
          {% if section.settings.ing1_image != blank %}
            <img class="ama-ing-icon-img" src="{{ section.settings.ing1_image | image_url: width: 150 }}" alt="{{ section.settings.ing1_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="ama-ing-icon-img" src="{{ 'amalaki_ing_fruta.png' | asset_url }}" alt="Fruta Amalaki" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing1_badge != blank %}
            <div class="ama-ing-badge">{{ section.settings.ing1_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing1_title }}</h3>
          {% if section.settings.ing1_desc != blank %}
            <p>{{ section.settings.ing1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing2_title != blank %}
        <div class="ama-ing-card">
          {% if section.settings.ing2_image != blank %}
            <img class="ama-ing-icon-img" src="{{ section.settings.ing2_image | image_url: width: 150 }}" alt="{{ section.settings.ing2_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="ama-ing-icon-img" src="{{ 'amalaki_ing_colageno.png' | asset_url }}" alt="Colágeno Hidrolizado" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing2_badge != blank %}
            <div class="ama-ing-badge">{{ section.settings.ing2_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing2_title }}</h3>
          {% if section.settings.ing2_desc != blank %}
            <p>{{ section.settings.ing2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing3_title != blank %}
        <div class="ama-ing-card">
          {% if section.settings.ing3_image != blank %}
            <img class="ama-ing-icon-img" src="{{ section.settings.ing3_image | image_url: width: 150 }}" alt="{{ section.settings.ing3_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="ama-ing-icon-img" src="{{ 'amalaki_ing_uva.png' | asset_url }}" alt="Extracto de Uva y Arándanos" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing3_badge != blank %}
            <div class="ama-ing-badge">{{ section.settings.ing3_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing3_title }}</h3>
          {% if section.settings.ing3_desc != blank %}
            <p>{{ section.settings.ing3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing4_title != blank %}
        <div class="ama-ing-card">
          {% if section.settings.ing4_image != blank %}
            <img class="ama-ing-icon-img" src="{{ section.settings.ing4_image | image_url: width: 150 }}" alt="{{ section.settings.ing4_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="ama-ing-icon-img" src="{{ 'amalaki_ing_vitamina.png' | asset_url }}" alt="Vitamina C + Zinc" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing4_badge != blank %}
            <div class="ama-ing-badge">{{ section.settings.ing4_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing4_title }}</h3>
          {% if section.settings.ing4_desc != blank %}
            <p>{{ section.settings.ing4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
    </div>

    <!-- MODO DE USO -->
    {% if section.settings.usage_title != blank %}
      <div class="ama-usage-banner">
        <div class="ama-usage-card">
          {% if section.settings.usage_badge != blank %}
            <span class="ama-section-badge">{{ section.settings.usage_badge }}</span>
          {% endif %}
          <h3>{{ section.settings.usage_title }}</h3>
          <ul class="ama-usage-list">
            {% if section.settings.usage_1 != blank %}
              <li><strong>Porción:</strong> {{ section.settings.usage_1 }}</li>
            {% endif %}
            {% if section.settings.usage_2 != blank %}
              <li><strong>Momento:</strong> {{ section.settings.usage_2 }}</li>
            {% endif %}
            {% if section.settings.usage_3 != blank %}
              <li><strong>Preparación:</strong> {{ section.settings.usage_3 }}</li>
            {% endif %}
            {% if section.settings.usage_4 != blank %}
              <li><strong>Sabor:</strong> {{ section.settings.usage_4 }}</li>
            {% endif %}
          </ul>
        </div>
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "5. Ingredientes Activos",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "COMPLEJO BOTÁNICO ANTIOXIDANTE"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Ingredientes de Grado Premium y Alta Pureza"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Fórmula balanceada sin azúcar añadida que nutre tus células y promueve la regeneración dérmica."
    },
    {
      "type": "header",
      "content": "Ingrediente 1"
    },
    {
      "type": "image_picker",
      "id": "ing1_image",
      "label": "Icono Ingrediente 1"
    },
    {
      "type": "text",
      "id": "ing1_badge",
      "label": "Badge Ingrediente 1",
      "default": "Superfruta Sagrada"
    },
    {
      "type": "text",
      "id": "ing1_title",
      "label": "Título Ingrediente 1",
      "default": "Extracto de Amalaki"
    },
    {
      "type": "textarea",
      "id": "ing1_desc",
      "label": "Descripción Ingrediente 1",
      "default": "La fruta con mayor concentración de antioxidantes naturales del mundo, clave para frenar el envejecimiento celular."
    },
    {
      "type": "header",
      "content": "Ingrediente 2"
    },
    {
      "type": "image_picker",
      "id": "ing2_image",
      "label": "Icono Ingrediente 2"
    },
    {
      "type": "text",
      "id": "ing2_badge",
      "label": "Badge Ingrediente 2",
      "default": "Péptidos Bioactivos"
    },
    {
      "type": "text",
      "id": "ing2_title",
      "label": "Título Ingrediente 2",
      "default": "Colágeno Hidrolizado"
    },
    {
      "type": "textarea",
      "id": "ing2_desc",
      "label": "Descripción Ingrediente 2",
      "default": "Moléculas de colágeno micronizadas para una absorción inmediata en tejidos conectivos, piel y articulaciones."
    },
    {
      "type": "header",
      "content": "Ingrediente 3"
    },
    {
      "type": "image_picker",
      "id": "ing3_image",
      "label": "Icono Ingrediente 3"
    },
    {
      "type": "text",
      "id": "ing3_badge",
      "label": "Badge Ingrediente 3",
      "default": "Resveratrol & Antocianinas"
    },
    {
      "type": "text",
      "id": "ing3_title",
      "label": "Título Ingrediente 3",
      "default": "Uva y Arándanos"
    },
    {
      "type": "textarea",
      "id": "ing3_desc",
      "label": "Descripción Ingrediente 3",
      "default": "Frutos rojos con acción vasoprotectora y antiinflamatoria que mejoran la microcirculación y elasticidad cutánea."
    },
    {
      "type": "header",
      "content": "Ingrediente 4"
    },
    {
      "type": "image_picker",
      "id": "ing4_image",
      "label": "Icono Ingrediente 4"
    },
    {
      "type": "text",
      "id": "ing4_badge",
      "label": "Badge Ingrediente 4",
      "default": "Inmunonutrición"
    },
    {
      "type": "text",
      "id": "ing4_title",
      "label": "Título Ingrediente 4",
      "default": "Vitamina C + Zinc"
    },
    {
      "type": "textarea",
      "id": "ing4_desc",
      "label": "Descripción Ingrediente 4",
      "default": "Minerales y vitaminas esenciales para potenciar la asimilación del colágeno y blindar el sistema inmune."
    },
    {
      "type": "header",
      "content": "Modo de Uso"
    },
    {
      "type": "text",
      "id": "usage_badge",
      "label": "Badge Modo de Uso",
      "default": "RUTINA DIARIA SALUDABLE"
    },
    {
      "type": "text",
      "id": "usage_title",
      "label": "Título Modo de Uso",
      "default": "¿Cómo disfrutar tu bebida de Amalaki?"
    },
    {
      "type": "text",
      "id": "usage_1",
      "label": "Punto 1 Porción",
      "default": "1 cucharada dosificadora (15-20g) al día."
    },
    {
      "type": "text",
      "id": "usage_2",
      "label": "Punto 2 Momento",
      "default": "En las mañanas en ayunas o con el desayuno para maximizar la absorción."
    },
    {
      "type": "text",
      "id": "usage_3",
      "label": "Punto 3 Preparación",
      "default": "Disuelve en un vaso con agua fría o tibia, zumo o tu batido favorito."
    },
    {
      "type": "text",
      "id": "usage_4",
      "label": "Punto 4 Sabor",
      "default": "Delicioso sabor natural a frutos rojos, sin azúcar y con estevia pura."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ama-ingredients.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated ama-ingredients.liquid")

def upgrade_ama_pricing():
    content = """<!-- 6. TABLA DE PAQUETES Y PRECIOS AMALAKI -->
<section class="ama-pricing-section ama-amalaki-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      {% if section.settings.badge != blank %}
        <span class="ama-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ama-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ama-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ama-bundles-grid">
      <!-- PAQUETE 1: 1 FRASCO -->
      {% if section.settings.p1_title != blank %}
        <div class="ama-bundle-card" onclick="openAmalakiModal('{{ section.settings.p1_variant }}', 74900, '1 Frasco (500g)')">
          <div class="ama-bundle-top">
            <h3>{{ section.settings.p1_title }}</h3>
            {% if section.settings.p1_subtitle != blank %}
              <p class="ama-bundle-subtitle">{{ section.settings.p1_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p1_image != blank %}
            <img class="ama-bundle-img" src="{{ section.settings.p1_image | image_url: width: 300 }}" alt="{{ section.settings.p1_title }}" width="150" height="150" loading="lazy">
          {% else %}
            <img class="ama-bundle-img" src="{{ 'amalaki_x1.png' | asset_url }}" alt="1 Frasco Amalaki" width="150" height="150" loading="lazy">
          {% endif %}
          <div class="ama-bundle-pricing">
            {% if section.settings.p1_old_price != blank %}
              <span class="ama-b-old">{{ section.settings.p1_old_price }}</span>
            {% endif %}
            <div class="ama-b-current">{{ section.settings.p1_price }} <small>COP</small></div>
            {% if section.settings.p1_save_tag != blank %}
              <span class="ama-b-tag green">{{ section.settings.p1_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="ama-bundle-perks">
            {% if section.settings.p1_perk1 != blank %}
              <li>✓ {{ section.settings.p1_perk1 }}</li>
            {% endif %}
            {% if section.settings.p1_perk2 != blank %}
              <li>✓ {{ section.settings.p1_perk2 }}</li>
            {% endif %}
            {% if section.settings.p1_perk3 != blank %}
              <li>✓ {{ section.settings.p1_perk3 }}</li>
            {% endif %}
          </ul>
          {% if section.settings.btn_text != blank %}
            <button type="button" class="ama-bundle-btn secondary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      {% if section.settings.p2_title != blank %}
        <div class="ama-bundle-card featured" onclick="openAmalakiModal('{{ section.settings.p2_variant }}', 124900, 'Paquete x 2 (Más Vendido)')">
          {% if section.settings.p2_badge_top != blank %}
            <div class="ama-bundle-ribbon">{{ section.settings.p2_badge_top }}</div>
          {% endif %}
          <div class="ama-bundle-top">
            <h3>{{ section.settings.p2_title }}</h3>
            {% if section.settings.p2_subtitle != blank %}
              <p class="ama-bundle-subtitle">{{ section.settings.p2_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p2_image != blank %}
            <img class="ama-bundle-img" src="{{ section.settings.p2_image | image_url: width: 300 }}" alt="{{ section.settings.p2_title }}" width="160" height="150" loading="lazy">
          {% else %}
            <img class="ama-bundle-img" src="{{ 'amalaki_x2.png' | asset_url }}" alt="2 Frascos Amalaki" width="160" height="150" loading="lazy">
          {% endif %}
          <div class="ama-bundle-pricing">
            {% if section.settings.p2_old_price != blank %}
              <span class="ama-b-old">{{ section.settings.p2_old_price }}</span>
            {% endif %}
            <div class="ama-b-current">{{ section.settings.p2_price }} <small>COP</small></div>
            {% if section.settings.p2_unit_text != blank %}
              <span class="ama-b-unit">{{ section.settings.p2_unit_text }}</span>
            {% endif %}
            {% if section.settings.p2_save_tag != blank %}
              <span class="ama-b-tag gold">{{ section.settings.p2_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="ama-bundle-perks">
            {% if section.settings.p2_perk1 != blank %}
              <li>⭐ {{ section.settings.p2_perk1 }}</li>
            {% endif %}
            {% if section.settings.p2_perk2 != blank %}
              <li>✓ {{ section.settings.p2_perk2 }}</li>
            {% endif %}
            {% if section.settings.p2_perk3 != blank %}
              <li>✓ {{ section.settings.p2_perk3 }}</li>
            {% endif %}
            {% if section.settings.p2_perk4 != blank %}
              <li>✓ {{ section.settings.p2_perk4 }}</li>
            {% endif %}
          </ul>
          {% if section.settings.btn_text != blank %}
            <button type="button" class="ama-bundle-btn primary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      {% if section.settings.p3_title != blank %}
        <div class="ama-bundle-card" onclick="openAmalakiModal('{{ section.settings.p3_variant }}', 164900, 'Paquete x 3 (Mayor Ahorro)')">
          {% if section.settings.p3_badge_top != blank %}
            <div class="ama-bundle-badge-top">{{ section.settings.p3_badge_top }}</div>
          {% endif %}
          <div class="ama-bundle-top">
            <h3>{{ section.settings.p3_title }}</h3>
            {% if section.settings.p3_subtitle != blank %}
              <p class="ama-bundle-subtitle">{{ section.settings.p3_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p3_image != blank %}
            <img class="ama-bundle-img" src="{{ section.settings.p3_image | image_url: width: 300 }}" alt="{{ section.settings.p3_title }}" width="170" height="150" loading="lazy">
          {% else %}
            <img class="ama-bundle-img" src="{{ 'amalaki_x3.png' | asset_url }}" alt="3 Frascos Amalaki" width="170" height="150" loading="lazy">
          {% endif %}
          <div class="ama-bundle-pricing">
            {% if section.settings.p3_old_price != blank %}
              <span class="ama-b-old">{{ section.settings.p3_old_price }}</span>
            {% endif %}
            <div class="ama-b-current">{{ section.settings.p3_price }} <small>COP</small></div>
            {% if section.settings.p3_unit_text != blank %}
              <span class="ama-b-unit">{{ section.settings.p3_unit_text }}</span>
            {% endif %}
            {% if section.settings.p3_save_tag != blank %}
              <span class="ama-b-tag emerald">{{ section.settings.p3_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="ama-bundle-perks">
            {% if section.settings.p3_perk1 != blank %}
              <li>✓ {{ section.settings.p3_perk1 }}</li>
            {% endif %}
            {% if section.settings.p3_perk2 != blank %}
              <li>✓ {{ section.settings.p3_perk2 }}</li>
            {% endif %}
            {% if section.settings.p3_perk3 != blank %}
              <li>✓ {{ section.settings.p3_perk3 }}</li>
            {% endif %}
          </ul>
          {% if section.settings.btn_text != blank %}
            <button type="button" class="ama-bundle-btn secondary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}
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
      "default": "Elige tu Paquete de Amalaki"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Envío 100% gratis a toda Colombia con pago contraentrega en efectivo en la puerta de tu casa."
    },
    {
      "type": "text",
      "id": "btn_text",
      "label": "Texto Botón General",
      "default": "ELEGIR ESTE PAQUETE"
    },
    {
      "type": "header",
      "content": "Paquete 1 (1 Frasco)"
    },
    {
      "type": "text",
      "id": "p1_variant",
      "label": "ID Variante Shopify P1",
      "default": "46348453642414"
    },
    {
      "type": "text",
      "id": "p1_title",
      "label": "Título Paquete 1",
      "default": "Lleva 1 Frasco"
    },
    {
      "type": "text",
      "id": "p1_subtitle",
      "label": "Subtítulo Paquete 1",
      "default": "Tratamiento inicial de 25-30 días"
    },
    {
      "type": "image_picker",
      "id": "p1_image",
      "label": "Imagen Paquete 1"
    },
    {
      "type": "text",
      "id": "p1_old_price",
      "label": "Precio Anterior P1",
      "default": "$95.000"
    },
    {
      "type": "text",
      "id": "p1_price",
      "label": "Precio Actual P1",
      "default": "$74.900"
    },
    {
      "type": "text",
      "id": "p1_save_tag",
      "label": "Tag Ahorro P1",
      "default": "AHORRAS $20.100"
    },
    {
      "type": "text",
      "id": "p1_perk1",
      "label": "Beneficio 1 P1",
      "default": "1 Frasco de 500 gramos"
    },
    {
      "type": "text",
      "id": "p1_perk2",
      "label": "Beneficio 2 P1",
      "default": "Envío Gratis a Toda Colombia"
    },
    {
      "type": "text",
      "id": "p1_perk3",
      "label": "Beneficio 3 P1",
      "default": "Pagas al recibir en casa"
    },
    {
      "type": "header",
      "content": "Paquete 2 (2 Frascos - Recomendado)"
    },
    {
      "type": "text",
      "id": "p2_variant",
      "label": "ID Variante Shopify P2",
      "default": "46348451905710"
    },
    {
      "type": "text",
      "id": "p2_badge_top",
      "label": "Badge Destacado P2",
      "default": "★ MÁS VENDIDO · RECOMENDADO"
    },
    {
      "type": "text",
      "id": "p2_title",
      "label": "Título Paquete 2",
      "default": "Lleva 2 Frascos"
    },
    {
      "type": "text",
      "id": "p2_subtitle",
      "label": "Subtítulo Paquete 2",
      "default": "Tratamiento continuo de 60 días"
    },
    {
      "type": "image_picker",
      "id": "p2_image",
      "label": "Imagen Paquete 2"
    },
    {
      "type": "text",
      "id": "p2_old_price",
      "label": "Precio Anterior P2",
      "default": "$190.000"
    },
    {
      "type": "text",
      "id": "p2_price",
      "label": "Precio Actual P2",
      "default": "$124.900"
    },
    {
      "type": "text",
      "id": "p2_unit_text",
      "label": "Texto por Unidad P2",
      "default": "Solo $62.450 por frasco"
    },
    {
      "type": "text",
      "id": "p2_save_tag",
      "label": "Tag Ahorro P2",
      "default": "AHORRAS $65.100 · EL MÁS POPULAR"
    },
    {
      "type": "text",
      "id": "p2_perk1",
      "label": "Beneficio 1 P2",
      "default": "Tratamiento Completo 1.000 gramos"
    },
    {
      "type": "text",
      "id": "p2_perk2",
      "label": "Beneficio 2 P2",
      "default": "2 Frascos de 500 g"
    },
    {
      "type": "text",
      "id": "p2_perk3",
      "label": "Beneficio 3 P2",
      "default": "Envío Prioritario 100% Gratis"
    },
    {
      "type": "text",
      "id": "p2_perk4",
      "label": "Beneficio 4 P2",
      "default": "Pago Contraentrega en casa"
    },
    {
      "type": "header",
      "content": "Paquete 3 (3 Frascos - Mayor Ahorro)"
    },
    {
      "type": "text",
      "id": "p3_variant",
      "label": "ID Variante Shopify P3",
      "default": "46348451872942"
    },
    {
      "type": "text",
      "id": "p3_badge_top",
      "label": "Badge Destacado P3",
      "default": "MÁXIMO AHORRO"
    },
    {
      "type": "text",
      "id": "p3_title",
      "label": "Título Paquete 3",
      "default": "Lleva 3 Frascos"
    },
    {
      "type": "text",
      "id": "p3_subtitle",
      "label": "Subtítulo Paquete 3",
      "default": "Renovación antioxidante de 90 días"
    },
    {
      "type": "image_picker",
      "id": "p3_image",
      "label": "Imagen Paquete 3"
    },
    {
      "type": "text",
      "id": "p3_old_price",
      "label": "Precio Anterior P3",
      "default": "$285.000"
    },
    {
      "type": "text",
      "id": "p3_price",
      "label": "Precio Actual P3",
      "default": "$164.900"
    },
    {
      "type": "text",
      "id": "p3_unit_text",
      "label": "Texto por Unidad P3",
      "default": "Solo $54.966 por frasco"
    },
    {
      "type": "text",
      "id": "p3_save_tag",
      "label": "Tag Ahorro P3",
      "default": "AHORRO MASIVO DE $120.100"
    },
    {
      "type": "text",
      "id": "p3_perk1",
      "label": "Beneficio 1 P3",
      "default": "3 Frascos de 500 g (1.500 g total)"
    },
    {
      "type": "text",
      "id": "p3_perk2",
      "label": "Beneficio 2 P3",
      "default": "Envío Prioritario 100% Gratis"
    },
    {
      "type": "text",
      "id": "p3_perk3",
      "label": "Beneficio 3 P3",
      "default": "Pago Contraentrega en casa"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ama-pricing.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated ama-pricing.liquid")

def upgrade_ama_cod_steps():
    content = """<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="ama-steps-section ama-amalaki-section" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      {% if section.settings.badge != blank %}
        <span class="ama-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ama-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ama-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ama-steps-grid">
      {% if section.settings.step1_title != blank %}
        <div class="ama-step-card">
          <div class="ama-step-num">1</div>
          <h3>{{ section.settings.step1_title }}</h3>
          {% if section.settings.step1_desc != blank %}
            <p>{{ section.settings.step1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step2_title != blank %}
        <div class="ama-step-card">
          <div class="ama-step-num">2</div>
          <h3>{{ section.settings.step2_title }}</h3>
          {% if section.settings.step2_desc != blank %}
            <p>{{ section.settings.step2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step3_title != blank %}
        <div class="ama-step-card">
          <div class="ama-step-num">3</div>
          <h3>{{ section.settings.step3_title }}</h3>
          {% if section.settings.step3_desc != blank %}
            <p>{{ section.settings.step3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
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
    },
    {
      "type": "header",
      "content": "Paso 1"
    },
    {
      "type": "text",
      "id": "step1_title",
      "label": "Título Paso 1",
      "default": "Pides en 30 Segundos"
    },
    {
      "type": "textarea",
      "id": "step1_desc",
      "label": "Descripción Paso 1",
      "default": "Llenas el formulario con tus datos de entrega. No necesitas tarjeta de crédito ni transferencias bancarias."
    },
    {
      "type": "header",
      "content": "Paso 2"
    },
    {
      "type": "text",
      "id": "step2_title",
      "label": "Título Paso 2",
      "default": "Despacho Exprés Gratis"
    },
    {
      "type": "textarea",
      "id": "step2_desc",
      "label": "Descripción Paso 2",
      "default": "Despachamos tu paquete con Envía, Coordinadora o Servientrega con guía de rastreo oficial en 24-48 horas."
    },
    {
      "type": "header",
      "content": "Paso 3"
    },
    {
      "type": "text",
      "id": "step3_title",
      "label": "Título Paso 3",
      "default": "Pagas al Recibir en Casa"
    },
    {
      "type": "textarea",
      "id": "step3_desc",
      "label": "Descripción Paso 3",
      "default": "El mensajero llega a tu dirección, recibes tu Amalaki original y pagas el valor exacto en efectivo."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ama-cod-steps.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated ama-cod-steps.liquid")

def upgrade_ama_reviews():
    content = """<!-- 9. OPINIONES DE CLIENTES REALES AMALAKI -->
<section class="ama-reviews-section ama-amalaki-section" id="testimonios" {{ section.shopify_attributes }}>
  <div class="ama-section-container">
    <div class="ama-section-header">
      {% if section.settings.badge != blank %}
        <span class="ama-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ama-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ama-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ama-reviews-grid">
      {% if section.settings.r1_author != blank %}
        <div class="ama-review-card">
          <div class="ama-rev-top">
            {% if section.settings.r1_initials != blank %}
              <div class="ama-rev-avatar">{{ section.settings.r1_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r1_author }}</h4>
              {% if section.settings.r1_city != blank %}
                <span class="ama-rev-city">{{ section.settings.r1_city }}</span>
              {% endif %}
            </div>
            <span class="ama-verified-badge">✓ Verificado</span>
          </div>
          <div class="ama-rev-stars">★★★★★</div>
          {% if section.settings.r1_text != blank %}
            <p class="ama-rev-text">"{{ section.settings.r1_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r2_author != blank %}
        <div class="ama-review-card">
          <div class="ama-rev-top">
            {% if section.settings.r2_initials != blank %}
              <div class="ama-rev-avatar">{{ section.settings.r2_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r2_author }}</h4>
              {% if section.settings.r2_city != blank %}
                <span class="ama-rev-city">{{ section.settings.r2_city }}</span>
              {% endif %}
            </div>
            <span class="ama-verified-badge">✓ Verificado</span>
          </div>
          <div class="ama-rev-stars">★★★★★</div>
          {% if section.settings.r2_text != blank %}
            <p class="ama-rev-text">"{{ section.settings.r2_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r3_author != blank %}
        <div class="ama-review-card">
          <div class="ama-rev-top">
            {% if section.settings.r3_initials != blank %}
              <div class="ama-rev-avatar">{{ section.settings.r3_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r3_author }}</h4>
              {% if section.settings.r3_city != blank %}
                <span class="ama-rev-city">{{ section.settings.r3_city }}</span>
              {% endif %}
            </div>
            <span class="ama-verified-badge">✓ Verificado</span>
          </div>
          <div class="ama-rev-stars">★★★★★</div>
          {% if section.settings.r3_text != blank %}
            <p class="ama-rev-text">"{{ section.settings.r3_text }}"</p>
          {% endif %}
        </div>
      {% endif %}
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
      "label": "Badge Sección",
      "default": "RESULTADOS COMPROBADOS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Testimonios de Quienes Ya Viven con Mayor Energía y Juventud"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Más de 11.200 clientes satisfechos en toda Colombia."
    },
    {
      "type": "header",
      "content": "Reseña 1"
    },
    {
      "type": "text",
      "id": "r1_initials",
      "label": "Iniciales Reseña 1",
      "default": "MC"
    },
    {
      "type": "text",
      "id": "r1_author",
      "label": "Nombre Autor 1",
      "default": "Martha Cecilia Rincón"
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad Autor 1",
      "default": "Bucaramanga, Santander"
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Testimonio 1",
      "default": "A mis 48 años sentía la piel muy opaca y las uñas quebradizas. Con el Amalaki en solo 3 semanas el cambio en mi rostro fue evidente, la gente me pregunta qué me hice. Tiene un sabor delicioso a frutos rojos."
    },
    {
      "type": "header",
      "content": "Reseña 2"
    },
    {
      "type": "text",
      "id": "r2_initials",
      "label": "Iniciales Reseña 2",
      "default": "GL"
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Nombre Autor 2",
      "default": "Gloria Lucía Benítez"
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad Autor 2",
      "default": "Pereira, Risaralda"
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Testimonio 2",
      "default": "Me encantó que me ayudó muchísimo con la digestión además de darme muchísima energía en las mañanas. El pedido me llegó en 2 días y pagué contraentrega sin problemas."
    },
    {
      "type": "header",
      "content": "Reseña 3"
    },
    {
      "type": "text",
      "id": "r3_initials",
      "label": "Iniciales Reseña 3",
      "default": "ER"
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Nombre Autor 3",
      "default": "Esperanza Restrepo"
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad Autor 3",
      "default": "Medellín, Antioquia"
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Testimonio 3",
      "default": "Llevo 2 meses tomándolo a diario y mis articulaciones ya no me duelen al subir escaleras. Además el colágeno me fortaleció el cabello muchísimo."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ama-reviews.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated ama-reviews.liquid")

upgrade_ama_hero()
upgrade_ama_benefits()
upgrade_ama_ingredients()
upgrade_ama_pricing()
upgrade_ama_cod_steps()
upgrade_ama_reviews()

# ==============================================================================
# COLAGENO MARINO SECTIONS UPGRADE
# ==============================================================================

def upgrade_cm_hero():
    content = """{%- style -%}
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
      
      {% if section.settings.hero_badge_left != blank %}
        <div class="cm-badge-floating top-left">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
          <span>{{ section.settings.hero_badge_left }}</span>
        </div>
      {% endif %}

      {% if section.settings.hero_image != blank %}
        <img id="cmHeroImg" class="cm-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Colágeno Marino Hidrolizado New Life' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="cmHeroImg" class="cm-main-product-img" src="{{ 'colageno_x1.png' | asset_url }}" alt="Colágeno Marino Hidrolizado New Life" width="823" height="823" loading="eager">
      {% endif %}

      {% if section.settings.hero_badge_right != blank %}
        <div class="cm-badge-floating bottom-right">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          <span>{{ section.settings.hero_badge_right }}</span>
        </div>
      {% endif %}
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="cm-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      <div class="cm-rating-pill">
        <div class="cm-stars">★★★★★</div>
        {% if section.settings.rating_text != blank %}
          <span class="cm-rating-text">{{ section.settings.rating_text }}</span>
        {% endif %}
        {% if section.settings.verified_tag != blank %}
          <span class="cm-tag-verified">{{ section.settings.verified_tag }}</span>
        {% endif %}
      </div>

      <!-- TITULAR DE IMPACTO -->
      <h1 class="cm-hero-headline">
        {{ section.settings.headline_part1 }}
        {% if section.settings.headline_accent != blank %}
          <span class="cm-accent-sky">{{ section.settings.headline_accent }}</span>
        {% endif %}
      </h1>

      <!-- SUBTITULAR / DESCRIPCIÓN -->
      {% if section.settings.subheadline != blank %}
        <p class="cm-hero-subheadline">
          {{ section.settings.subheadline }}
        </p>
      {% endif %}

      <!-- TARJETA DE OFERTA RÁPIDA -->
      <div class="cm-hero-price-box">
        <div class="cm-price-row">
          {% if section.settings.price_display != blank %}
            <span class="cm-price-current">{{ section.settings.price_display }}</span>
          {% endif %}
          <span class="cm-price-currency">COP</span>
          {% if section.settings.price_old != blank %}
            <span class="cm-price-old">{{ section.settings.price_old }}</span>
          {% endif %}
          {% if section.settings.discount_pill != blank %}
            <span class="cm-pill-discount">{{ section.settings.discount_pill }}</span>
          {% endif %}
        </div>

        <div class="cm-micro-trust">
          {% if section.settings.micro_trust_1 != blank %}
            <div class="cm-micro-item">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.micro_trust_1 }}</span>
            </div>
          {% endif %}
          {% if section.settings.micro_trust_2 != blank %}
            <div class="cm-micro-item">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
              <span>{{ section.settings.micro_trust_2 }}</span>
            </div>
          {% endif %}
        </div>

        {% if section.settings.btn_cta_text != blank %}
          <button type="button" class="cm-btn-cta-master" onclick="openColagenoModal('46348421857518', 84900, '1 Frasco (700g)')">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
            <span>{{ section.settings.btn_cta_text }}</span>
          </button>
        {% endif %}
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
      "label": "Imagen Principal 3D del Producto"
    },
    {
      "type": "text",
      "id": "hero_badge_left",
      "label": "Badge Flotante Superior",
      "default": "Fórmula Marina Pura · 700g"
    },
    {
      "type": "text",
      "id": "hero_badge_right",
      "label": "Badge Flotante Inferior",
      "default": "Pagas Solo al Recibir"
    },
    {
      "type": "text",
      "id": "rating_text",
      "label": "Texto Calificación",
      "default": "4.9/5 · Más de 16.800 articulaciones aliviadas"
    },
    {
      "type": "text",
      "id": "verified_tag",
      "label": "Tag Verificado",
      "default": "VERIFICADO"
    },
    {
      "type": "text",
      "id": "headline_part1",
      "label": "Titular Parte 1",
      "default": "Regenera cartílagos, frena el dolor articular y "
    },
    {
      "type": "text",
      "id": "headline_accent",
      "label": "Titular Acento",
      "default": "recupera tu flexibilidad natural"
    },
    {
      "type": "textarea",
      "id": "subheadline",
      "label": "Subtítulo Persuasivo",
      "default": "Péptidos bioactivos de Colágeno Marino Tipo I y II potenciados con Cúrcuma, Jengibre, Cloruro de Magnesio y Biotina. Máxima biodisponibilidad para rodillas, caderas, manos, piel y cabello."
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
      "label": "Precio Anterior",
      "default": "$110.000"
    },
    {
      "type": "text",
      "id": "discount_pill",
      "label": "Etiqueta Descuento",
      "default": "AHORRAS $25.100 · 1 FRASCO"
    },
    {
      "type": "text",
      "id": "micro_trust_1",
      "label": "Texto Micro Confianza 1",
      "default": "Envío Gratis a Colombia"
    },
    {
      "type": "text",
      "id": "micro_trust_2",
      "label": "Texto Micro Confianza 2",
      "default": "Pagas al Recibir en Casa"
    },
    {
      "type": "text",
      "id": "btn_cta_text",
      "label": "Texto Botón CTA",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "color",
      "id": "hero_bg",
      "label": "Color Fondo Sección",
      "default": "#061019"
    },
    {
      "type": "color",
      "id": "price_color",
      "label": "Color Precio",
      "default": "#0284C7"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón CTA",
      "default": "#0369A1"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cm-hero.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cm-hero.liquid")

def upgrade_cm_benefits():
    content = """<!-- 4. BENEFICIOS COLAGENO MARINO -->
<section class="cm-benefits-section cm-colageno-section" id="beneficios" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      {% if section.settings.badge != blank %}
        <span class="cm-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cm-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cm-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cm-benefits-grid">
      {% if section.settings.b1_title != blank %}
        <div class="cm-benefit-card">
          <div class="cm-b-icon sky">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          </div>
          <h3>{{ section.settings.b1_title }}</h3>
          {% if section.settings.b1_desc != blank %}
            <p>{{ section.settings.b1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b2_title != blank %}
        <div class="cm-benefit-card">
          <div class="cm-b-icon amber">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v8M8 12h8"></path></svg>
          </div>
          <h3>{{ section.settings.b2_title }}</h3>
          {% if section.settings.b2_desc != blank %}
            <p>{{ section.settings.b2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b3_title != blank %}
        <div class="cm-benefit-card">
          <div class="cm-b-icon emerald">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><polyline points="20 6 9 17 4 12"></polyline></svg>
          </div>
          <h3>{{ section.settings.b3_title }}</h3>
          {% if section.settings.b3_desc != blank %}
            <p>{{ section.settings.b3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b4_title != blank %}
        <div class="cm-benefit-card">
          <div class="cm-b-icon rose">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F43F5E" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
          </div>
          <h3>{{ section.settings.b4_title }}</h3>
          {% if section.settings.b4_desc != blank %}
            <p>{{ section.settings.b4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
    </div>
  </div>
</section>

{% schema %}
{
  "name": "4. Beneficios",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "BIODISPONIBILIDAD SUPERIOR"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "¿Por qué el Colágeno Marino es 1.5 veces más potente que el bovino?"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Gracias a su bajo peso molecular, los péptidos marinos atraviesan la barrera intestinal y van directo a nutrir cartílagos, tendones y piel."
    },
    {
      "type": "header",
      "content": "Beneficio 1"
    },
    {
      "type": "text",
      "id": "b1_title",
      "label": "Título Beneficio 1",
      "default": "Regeneración de Cartílagos y Meniscos"
    },
    {
      "type": "textarea",
      "id": "b1_desc",
      "label": "Descripción Beneficio 1",
      "default": "Reconstruye la matriz extracelular articular, reduciendo la fricción hueso con hueso y eliminando crujidos y pesadez en rodillas y caderas."
    },
    {
      "type": "header",
      "content": "Beneficio 2"
    },
    {
      "type": "text",
      "id": "b2_title",
      "label": "Título Beneficio 2",
      "default": "Poder Antiinflamatorio con Cúrcuma & Jengibre"
    },
    {
      "type": "textarea",
      "id": "b2_desc",
      "label": "Descripción Beneficio 2",
      "default": "Desinflama las articulaciones enrojecidas o adoloridas sin irritar el estómago ni requerir analgésicos químicos de uso crónico."
    },
    {
      "type": "header",
      "content": "Beneficio 3"
    },
    {
      "type": "text",
      "id": "b3_title",
      "label": "Título Beneficio 3",
      "default": "Flexibilidad Matutina y Movilidad Total"
    },
    {
      "type": "textarea",
      "id": "b3_desc",
      "label": "Descripción Beneficio 3",
      "default": "Lubrica el líquido sinovial articular, permitiéndote levantarte de la cama o del sofá con soltura y agilidad desde las primeras semanas."
    },
    {
      "type": "header",
      "content": "Beneficio 4"
    },
    {
      "type": "text",
      "id": "b4_title",
      "label": "Título Beneficio 4",
      "default": "Firmeza en Piel, Uñas Fuertes y Cabello Sedoso"
    },
    {
      "type": "textarea",
      "id": "b4_desc",
      "label": "Descripción Beneficio 4",
      "default": "Aporta los aminoácidos clave (glicina, prolina e hidroxiprolina) que frenan la flacidez, combaten la caída del cabello y endurecen uñas quebradizas."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cm-benefits.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cm-benefits.liquid")

def upgrade_cm_ingredients():
    content = """<!-- 5. INGREDIENTES ACTIVOS COLAGENO MARINO -->
<section class="cm-ingredients-section cm-colageno-section" id="ingredientes" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      {% if section.settings.badge != blank %}
        <span class="cm-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cm-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cm-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cm-ing-grid">
      {% if section.settings.ing1_title != blank %}
        <div class="cm-ing-card">
          {% if section.settings.ing1_image != blank %}
            <img class="cm-ing-icon-img" src="{{ section.settings.ing1_image | image_url: width: 150 }}" alt="{{ section.settings.ing1_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cm-ing-icon-img" src="{{ 'colageno_ing_marino.png' | asset_url }}" alt="Colágeno Marino" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing1_badge != blank %}
            <div class="cm-ing-badge">{{ section.settings.ing1_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing1_title }}</h3>
          {% if section.settings.ing1_desc != blank %}
            <p>{{ section.settings.ing1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing2_title != blank %}
        <div class="cm-ing-card">
          {% if section.settings.ing2_image != blank %}
            <img class="cm-ing-icon-img" src="{{ section.settings.ing2_image | image_url: width: 150 }}" alt="{{ section.settings.ing2_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cm-ing-icon-img" src="{{ 'colageno_ing_curcuma.png' | asset_url }}" alt="Cúrcuma y Jengibre" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing2_badge != blank %}
            <div class="cm-ing-badge">{{ section.settings.ing2_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing2_title }}</h3>
          {% if section.settings.ing2_desc != blank %}
            <p>{{ section.settings.ing2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing3_title != blank %}
        <div class="cm-ing-card">
          {% if section.settings.ing3_image != blank %}
            <img class="cm-ing-icon-img" src="{{ section.settings.ing3_image | image_url: width: 150 }}" alt="{{ section.settings.ing3_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cm-ing-icon-img" src="{{ 'colageno_ing_magnesio.png' | asset_url }}" alt="Cloruro de Magnesio" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing3_badge != blank %}
            <div class="cm-ing-badge">{{ section.settings.ing3_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing3_title }}</h3>
          {% if section.settings.ing3_desc != blank %}
            <p>{{ section.settings.ing3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing4_title != blank %}
        <div class="cm-ing-card">
          {% if section.settings.ing4_image != blank %}
            <img class="cm-ing-icon-img" src="{{ section.settings.ing4_image | image_url: width: 150 }}" alt="{{ section.settings.ing4_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cm-ing-icon-img" src="{{ 'colageno_ing_biotina.png' | asset_url }}" alt="Biotina & Vitamina C" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing4_badge != blank %}
            <div class="cm-ing-badge">{{ section.settings.ing4_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing4_title }}</h3>
          {% if section.settings.ing4_desc != blank %}
            <p>{{ section.settings.ing4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
    </div>

    <!-- MODO DE USO -->
    {% if section.settings.usage_title != blank %}
      <div class="cm-usage-banner">
        <div class="cm-usage-card">
          {% if section.settings.usage_badge != blank %}
            <span class="cm-section-badge">{{ section.settings.usage_badge }}</span>
          {% endif %}
          <h3>{{ section.settings.usage_title }}</h3>
          <ul class="cm-usage-list">
            {% if section.settings.usage_1 != blank %}
              <li><strong>Porción recomendada:</strong> {{ section.settings.usage_1 }}</li>
            {% endif %}
            {% if section.settings.usage_2 != blank %}
              <li><strong>Momento de consumo:</strong> {{ section.settings.usage_2 }}</li>
            {% endif %}
            {% if section.settings.usage_3 != blank %}
              <li><strong>Modo de mezcla:</strong> {{ section.settings.usage_3 }}</li>
            {% endif %}
            {% if section.settings.usage_4 != blank %}
              <li><strong>Rendimiento:</strong> {{ section.settings.usage_4 }}</li>
            {% endif %}
          </ul>
        </div>
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "5. Ingredientes Activos",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "FÓRMULA ARTICULAR AVANZADA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Sinergia de Péptidos Marinos y Extractos Botánicos"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Una fórmula científicamente diseñada para atacar el origen del desgaste óseo y articular."
    },
    {
      "type": "header",
      "content": "Ingrediente 1"
    },
    {
      "type": "image_picker",
      "id": "ing1_image",
      "label": "Icono Ingrediente 1"
    },
    {
      "type": "text",
      "id": "ing1_badge",
      "label": "Badge Ingrediente 1",
      "default": "Péptidos Tipo I & II"
    },
    {
      "type": "text",
      "id": "ing1_title",
      "label": "Título Ingrediente 1",
      "default": "Colágeno Marino Hidrolizado"
    },
    {
      "type": "textarea",
      "id": "ing1_desc",
      "label": "Descripción Ingrediente 1",
      "default": "Extraído de fuentes marinas puras, con absorción 1.5 veces más rápida que el colágeno vacuno para regenerar cartílagos."
    },
    {
      "type": "header",
      "content": "Ingrediente 2"
    },
    {
      "type": "image_picker",
      "id": "ing2_image",
      "label": "Icono Ingrediente 2"
    },
    {
      "type": "text",
      "id": "ing2_badge",
      "label": "Badge Ingrediente 2",
      "default": "Curcumina & Gingerol"
    },
    {
      "type": "text",
      "id": "ing2_title",
      "label": "Título Ingrediente 2",
      "default": "Cúrcuma y Jengibre"
    },
    {
      "type": "textarea",
      "id": "ing2_desc",
      "label": "Descripción Ingrediente 2",
      "default": "El dúo antiinflamatorio natural más potente del mundo. Frena la hinchazón y alivia la rigidez en rodillas y codos."
    },
    {
      "type": "header",
      "content": "Ingrediente 3"
    },
    {
      "type": "image_picker",
      "id": "ing3_image",
      "label": "Icono Ingrediente 3"
    },
    {
      "type": "text",
      "id": "ing3_badge",
      "label": "Badge Ingrediente 3",
      "default": "Fijador Celular"
    },
    {
      "type": "text",
      "id": "ing3_title",
      "label": "Título Ingrediente 3",
      "default": "Cloruro de Magnesio"
    },
    {
      "type": "textarea",
      "id": "ing3_desc",
      "label": "Descripción Ingrediente 3",
      "default": "Mineral indispensable para fijar el calcio en los huesos y evitar contracturas y calambres musculares."
    },
    {
      "type": "header",
      "content": "Ingrediente 4"
    },
    {
      "type": "image_picker",
      "id": "ing4_image",
      "label": "Icono Ingrediente 4"
    },
    {
      "type": "text",
      "id": "ing4_badge",
      "label": "Badge Ingrediente 4",
      "default": "Vitamina H & Antioxidante"
    },
    {
      "type": "text",
      "id": "ing4_title",
      "label": "Título Ingrediente 4",
      "default": "Biotina & Vitamina C"
    },
    {
      "type": "textarea",
      "id": "ing4_desc",
      "label": "Descripción Ingrediente 4",
      "default": "Catalizadores esenciales que estimulan la síntesis de queratina, devolviendo brillo al cabello y fuerza a las uñas."
    },
    {
      "type": "header",
      "content": "Modo de Uso"
    },
    {
      "type": "text",
      "id": "usage_badge",
      "label": "Badge Modo de Uso",
      "default": "RUTINA DIARIA FÁCIL"
    },
    {
      "type": "text",
      "id": "usage_title",
      "label": "Título Modo de Uso",
      "default": "¿Cómo tomar el Colágeno Marino?"
    },
    {
      "type": "text",
      "id": "usage_1",
      "label": "Punto 1 Dosis",
      "default": "Toma 1 porción diaria (20g) con la cuchara medidora incluida."
    },
    {
      "type": "text",
      "id": "usage_2",
      "label": "Punto 2 Momento",
      "default": "En la mañana en ayunas o antes de acostarte para regeneración nocturna."
    },
    {
      "type": "text",
      "id": "usage_3",
      "label": "Punto 3 Mezcla",
      "default": "Disuelve en agua tibia, leche vegetal, café o tu jugo favorito."
    },
    {
      "type": "text",
      "id": "usage_4",
      "label": "Punto 4 Rendimiento",
      "default": "Cada tarro rinde 35 porciones completas de tratamiento continuo."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cm-ingredients.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cm-ingredients.liquid")

def upgrade_cm_pricing():
    content = """<!-- 6. TABLA DE PAQUETES Y PRECIOS COLAGENO MARINO -->
<section class="cm-pricing-section cm-colageno-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      {% if section.settings.badge != blank %}
        <span class="cm-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cm-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cm-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cm-bundles-grid">
      <!-- PAQUETE 1: 1 FRASCO -->
      {% if section.settings.p1_title != blank %}
        <div class="cm-bundle-card" onclick="openColagenoModal('{{ section.settings.p1_variant }}', 84900, '1 Frasco (700g)')">
          <div class="cm-bundle-top">
            <h3>{{ section.settings.p1_title }}</h3>
            {% if section.settings.p1_subtitle != blank %}
              <p class="cm-bundle-subtitle">{{ section.settings.p1_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p1_image != blank %}
            <img class="cm-bundle-img" src="{{ section.settings.p1_image | image_url: width: 300 }}" alt="{{ section.settings.p1_title }}" width="150" height="150" loading="lazy">
          {% else %}
            <img class="cm-bundle-img" src="{{ 'colageno_x1.png' | asset_url }}" alt="1 Frasco Colágeno Marino" width="150" height="150" loading="lazy">
          {% endif %}
          <div class="cm-bundle-pricing">
            {% if section.settings.p1_old_price != blank %}
              <span class="cm-b-old">{{ section.settings.p1_old_price }}</span>
            {% endif %}
            <div class="cm-b-current">{{ section.settings.p1_price }} <small>COP</small></div>
            {% if section.settings.p1_save_tag != blank %}
              <span class="cm-b-tag green">{{ section.settings.p1_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="cm-bundle-perks">
            {% if section.settings.p1_perk1 != blank %}
              <li>✓ {{ section.settings.p1_perk1 }}</li>
            {% endif %}
            {% if section.settings.p1_perk2 != blank %}
              <li>✓ {{ section.settings.p1_perk2 }}</li>
            {% endif %}
            {% if section.settings.p1_perk3 != blank %}
              <li>✓ {{ section.settings.p1_perk3 }}</li>
            {% endif %}
          </ul>
          {% if section.settings.btn_text != blank %}
            <button type="button" class="cm-bundle-btn secondary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      {% if section.settings.p2_title != blank %}
        <div class="cm-bundle-card featured" onclick="openColagenoModal('{{ section.settings.p2_variant }}', 144900, 'Paquete x 2 (Más Vendido)')">
          {% if section.settings.p2_badge_top != blank %}
            <div class="cm-bundle-ribbon">{{ section.settings.p2_badge_top }}</div>
          {% endif %}
          <div class="cm-bundle-top">
            <h3>{{ section.settings.p2_title }}</h3>
            {% if section.settings.p2_subtitle != blank %}
              <p class="cm-bundle-subtitle">{{ section.settings.p2_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p2_image != blank %}
            <img class="cm-bundle-img" src="{{ section.settings.p2_image | image_url: width: 300 }}" alt="{{ section.settings.p2_title }}" width="160" height="150" loading="lazy">
          {% else %}
            <img class="cm-bundle-img" src="{{ 'colageno_x2.png' | asset_url }}" alt="2 Frascos Colágeno Marino" width="160" height="150" loading="lazy">
          {% endif %}
          <div class="cm-bundle-pricing">
            {% if section.settings.p2_old_price != blank %}
              <span class="cm-b-old">{{ section.settings.p2_old_price }}</span>
            {% endif %}
            <div class="cm-b-current">{{ section.settings.p2_price }} <small>COP</small></div>
            {% if section.settings.p2_unit_text != blank %}
              <span class="cm-b-unit">{{ section.settings.p2_unit_text }}</span>
            {% endif %}
            {% if section.settings.p2_save_tag != blank %}
              <span class="cm-b-tag gold">{{ section.settings.p2_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="cm-bundle-perks">
            {% if section.settings.p2_perk1 != blank %}
              <li>⭐ {{ section.settings.p2_perk1 }}</li>
            {% endif %}
            {% if section.settings.p2_perk2 != blank %}
              <li>✓ {{ section.settings.p2_perk2 }}</li>
            {% endif %}
            {% if section.settings.p2_perk3 != blank %}
              <li>✓ {{ section.settings.p2_perk3 }}</li>
            {% endif %}
            {% if section.settings.p2_perk4 != blank %}
              <li>✓ {{ section.settings.p2_perk4 }}</li>
            {% endif %}
          </ul>
          {% if section.settings.btn_text != blank %}
            <button type="button" class="cm-bundle-btn primary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      {% if section.settings.p3_title != blank %}
        <div class="cm-bundle-card" onclick="openColagenoModal('{{ section.settings.p3_variant }}', 184900, 'Paquete x 3 (Mayor Ahorro)')">
          {% if section.settings.p3_badge_top != blank %}
            <div class="cm-bundle-badge-top">{{ section.settings.p3_badge_top }}</div>
          {% endif %}
          <div class="cm-bundle-top">
            <h3>{{ section.settings.p3_title }}</h3>
            {% if section.settings.p3_subtitle != blank %}
              <p class="cm-bundle-subtitle">{{ section.settings.p3_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p3_image != blank %}
            <img class="cm-bundle-img" src="{{ section.settings.p3_image | image_url: width: 300 }}" alt="{{ section.settings.p3_title }}" width="170" height="150" loading="lazy">
          {% else %}
            <img class="cm-bundle-img" src="{{ 'colageno_x3.png' | asset_url }}" alt="3 Frascos Colágeno Marino" width="170" height="150" loading="lazy">
          {% endif %}
          <div class="cm-bundle-pricing">
            {% if section.settings.p3_old_price != blank %}
              <span class="cm-b-old">{{ section.settings.p3_old_price }}</span>
            {% endif %}
            <div class="cm-b-current">{{ section.settings.p3_price }} <small>COP</small></div>
            {% if section.settings.p3_unit_text != blank %}
              <span class="cm-b-unit">{{ section.settings.p3_unit_text }}</span>
            {% endif %}
            {% if section.settings.p3_save_tag != blank %}
              <span class="cm-b-tag emerald">{{ section.settings.p3_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="cm-bundle-perks">
            {% if section.settings.p3_perk1 != blank %}
              <li>✓ {{ section.settings.p3_perk1 }}</li>
            {% endif %}
            {% if section.settings.p3_perk2 != blank %}
              <li>✓ {{ section.settings.p3_perk2 }}</li>
            {% endif %}
            {% if section.settings.p3_perk3 != blank %}
              <li>✓ {{ section.settings.p3_perk3 }}</li>
            {% endif %}
          </ul>
          {% if section.settings.btn_text != blank %}
            <button type="button" class="cm-bundle-btn secondary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}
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
      "default": "Elige tu Paquete de Colágeno Marino"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Envío 100% gratis a toda Colombia con pago contraentrega en efectivo en la puerta de tu casa."
    },
    {
      "type": "text",
      "id": "btn_text",
      "label": "Texto Botón General",
      "default": "ELEGIR ESTE PAQUETE"
    },
    {
      "type": "header",
      "content": "Paquete 1 (1 Frasco)"
    },
    {
      "type": "text",
      "id": "p1_variant",
      "label": "ID Variante Shopify P1",
      "default": "46348421857518"
    },
    {
      "type": "text",
      "id": "p1_title",
      "label": "Título Paquete 1",
      "default": "Lleva 1 Frasco"
    },
    {
      "type": "text",
      "id": "p1_subtitle",
      "label": "Subtítulo Paquete 1",
      "default": "Tratamiento inicial de 30 días"
    },
    {
      "type": "image_picker",
      "id": "p1_image",
      "label": "Imagen Paquete 1"
    },
    {
      "type": "text",
      "id": "p1_old_price",
      "label": "Precio Anterior P1",
      "default": "$110.000"
    },
    {
      "type": "text",
      "id": "p1_price",
      "label": "Precio Actual P1",
      "default": "$84.900"
    },
    {
      "type": "text",
      "id": "p1_save_tag",
      "label": "Tag Ahorro P1",
      "default": "AHORRAS $25.100"
    },
    {
      "type": "text",
      "id": "p1_perk1",
      "label": "Beneficio 1 P1",
      "default": "1 Frasco de 700 gramos"
    },
    {
      "type": "text",
      "id": "p1_perk2",
      "label": "Beneficio 2 P1",
      "default": "Envío Gratis a Toda Colombia"
    },
    {
      "type": "text",
      "id": "p1_perk3",
      "label": "Beneficio 3 P1",
      "default": "Pagas al recibir en casa"
    },
    {
      "type": "header",
      "content": "Paquete 2 (2 Frascos - Recomendado)"
    },
    {
      "type": "text",
      "id": "p2_variant",
      "label": "ID Variante Shopify P2",
      "default": "46348421890286"
    },
    {
      "type": "text",
      "id": "p2_badge_top",
      "label": "Badge Destacado P2",
      "default": "★ MÁS VENDIDO · RECOMENDADO"
    },
    {
      "type": "text",
      "id": "p2_title",
      "label": "Título Paquete 2",
      "default": "Lleva 2 Frascos"
    },
    {
      "type": "text",
      "id": "p2_subtitle",
      "label": "Subtítulo Paquete 2",
      "default": "Tratamiento continuo de 60 días"
    },
    {
      "type": "image_picker",
      "id": "p2_image",
      "label": "Imagen Paquete 2"
    },
    {
      "type": "text",
      "id": "p2_old_price",
      "label": "Precio Anterior P2",
      "default": "$220.000"
    },
    {
      "type": "text",
      "id": "p2_price",
      "label": "Precio Actual P2",
      "default": "$144.900"
    },
    {
      "type": "text",
      "id": "p2_unit_text",
      "label": "Texto por Unidad P2",
      "default": "Solo $72.450 por frasco"
    },
    {
      "type": "text",
      "id": "p2_save_tag",
      "label": "Tag Ahorro P2",
      "default": "AHORRAS $75.100 · EL MÁS POPULAR"
    },
    {
      "type": "text",
      "id": "p2_perk1",
      "label": "Beneficio 1 P2",
      "default": "Tratamiento Completo 1.400 gramos"
    },
    {
      "type": "text",
      "id": "p2_perk2",
      "label": "Beneficio 2 P2",
      "default": "2 Frascos de 700 g"
    },
    {
      "type": "text",
      "id": "p2_perk3",
      "label": "Beneficio 3 P2",
      "default": "Envío Prioritario 100% Gratis"
    },
    {
      "type": "text",
      "id": "p2_perk4",
      "label": "Beneficio 4 P2",
      "default": "Pago Contraentrega en casa"
    },
    {
      "type": "header",
      "content": "Paquete 3 (3 Frascos - Mayor Ahorro)"
    },
    {
      "type": "text",
      "id": "p3_variant",
      "label": "ID Variante Shopify P3",
      "default": "46348421923054"
    },
    {
      "type": "text",
      "id": "p3_badge_top",
      "label": "Badge Destacado P3",
      "default": "MÁXIMO AHORRO"
    },
    {
      "type": "text",
      "id": "p3_title",
      "label": "Título Paquete 3",
      "default": "Lleva 3 Frascos"
    },
    {
      "type": "text",
      "id": "p3_subtitle",
      "label": "Subtítulo Paquete 3",
      "default": "Renovación articular de 90 días"
    },
    {
      "type": "image_picker",
      "id": "p3_image",
      "label": "Imagen Paquete 3"
    },
    {
      "type": "text",
      "id": "p3_old_price",
      "label": "Precio Anterior P3",
      "default": "$330.000"
    },
    {
      "type": "text",
      "id": "p3_price",
      "label": "Precio Actual P3",
      "default": "$184.900"
    },
    {
      "type": "text",
      "id": "p3_unit_text",
      "label": "Texto por Unidad P3",
      "default": "Solo $61.633 por frasco"
    },
    {
      "type": "text",
      "id": "p3_save_tag",
      "label": "Tag Ahorro P3",
      "default": "AHORRO MASIVO DE $145.100"
    },
    {
      "type": "text",
      "id": "p3_perk1",
      "label": "Beneficio 1 P3",
      "default": "3 Frascos de 700 g (2.100 g total)"
    },
    {
      "type": "text",
      "id": "p3_perk2",
      "label": "Beneficio 2 P3",
      "default": "Envío Prioritario 100% Gratis"
    },
    {
      "type": "text",
      "id": "p3_perk3",
      "label": "Beneficio 3 P3",
      "default": "Pago Contraentrega en casa"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cm-pricing.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cm-pricing.liquid")

def upgrade_cm_cod_steps():
    content = """<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="cm-steps-section cm-colageno-section" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      {% if section.settings.badge != blank %}
        <span class="cm-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cm-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cm-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cm-steps-grid">
      {% if section.settings.step1_title != blank %}
        <div class="cm-step-card">
          <div class="cm-step-num">1</div>
          <h3>{{ section.settings.step1_title }}</h3>
          {% if section.settings.step1_desc != blank %}
            <p>{{ section.settings.step1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step2_title != blank %}
        <div class="cm-step-card">
          <div class="cm-step-num">2</div>
          <h3>{{ section.settings.step2_title }}</h3>
          {% if section.settings.step2_desc != blank %}
            <p>{{ section.settings.step2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step3_title != blank %}
        <div class="cm-step-card">
          <div class="cm-step-num">3</div>
          <h3>{{ section.settings.step3_title }}</h3>
          {% if section.settings.step3_desc != blank %}
            <p>{{ section.settings.step3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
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
    },
    {
      "type": "header",
      "content": "Paso 1"
    },
    {
      "type": "text",
      "id": "step1_title",
      "label": "Título Paso 1",
      "default": "Pides en 30 Segundos"
    },
    {
      "type": "textarea",
      "id": "step1_desc",
      "label": "Descripción Paso 1",
      "default": "Llenas el formulario con tus datos de entrega. No necesitas tarjeta de crédito ni transferencias bancarias."
    },
    {
      "type": "header",
      "content": "Paso 2"
    },
    {
      "type": "text",
      "id": "step2_title",
      "label": "Título Paso 2",
      "default": "Despacho Exprés Gratis"
    },
    {
      "type": "textarea",
      "id": "step2_desc",
      "label": "Descripción Paso 2",
      "default": "Despachamos tu paquete con Envía, Coordinadora o Servientrega con guía de rastreo oficial en 24-48 horas."
    },
    {
      "type": "header",
      "content": "Paso 3"
    },
    {
      "type": "text",
      "id": "step3_title",
      "label": "Título Paso 3",
      "default": "Pagas al Recibir en Casa"
    },
    {
      "type": "textarea",
      "id": "step3_desc",
      "label": "Descripción Paso 3",
      "default": "El mensajero llega a tu dirección, recibes tu Colágeno Marino original y pagas el valor exacto en efectivo."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cm-cod-steps.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cm-cod-steps.liquid")

def upgrade_cm_reviews():
    content = """<!-- 9. OPINIONES DE CLIENTES REALES COLAGENO MARINO -->
<section class="cm-reviews-section cm-colageno-section" id="testimonios" {{ section.shopify_attributes }}>
  <div class="cm-section-container">
    <div class="cm-section-header">
      {% if section.settings.badge != blank %}
        <span class="cm-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cm-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cm-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cm-reviews-grid">
      {% if section.settings.r1_author != blank %}
        <div class="cm-review-card">
          <div class="cm-rev-top">
            {% if section.settings.r1_initials != blank %}
              <div class="cm-rev-avatar">{{ section.settings.r1_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r1_author }}</h4>
              {% if section.settings.r1_city != blank %}
                <span class="cm-rev-city">{{ section.settings.r1_city }}</span>
              {% endif %}
            </div>
            <span class="cm-verified-badge">✓ Verificado</span>
          </div>
          <div class="cm-rev-stars">★★★★★</div>
          {% if section.settings.r1_text != blank %}
            <p class="cm-rev-text">"{{ section.settings.r1_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r2_author != blank %}
        <div class="cm-review-card">
          <div class="cm-rev-top">
            {% if section.settings.r2_initials != blank %}
              <div class="cm-rev-avatar">{{ section.settings.r2_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r2_author }}</h4>
              {% if section.settings.r2_city != blank %}
                <span class="cm-rev-city">{{ section.settings.r2_city }}</span>
              {% endif %}
            </div>
            <span class="cm-verified-badge">✓ Verificado</span>
          </div>
          <div class="cm-rev-stars">★★★★★</div>
          {% if section.settings.r2_text != blank %}
            <p class="cm-rev-text">"{{ section.settings.r2_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r3_author != blank %}
        <div class="cm-review-card">
          <div class="cm-rev-top">
            {% if section.settings.r3_initials != blank %}
              <div class="cm-rev-avatar">{{ section.settings.r3_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r3_author }}</h4>
              {% if section.settings.r3_city != blank %}
                <span class="cm-rev-city">{{ section.settings.r3_city }}</span>
              {% endif %}
            </div>
            <span class="cm-verified-badge">✓ Verificado</span>
          </div>
          <div class="cm-rev-stars">★★★★★</div>
          {% if section.settings.r3_text != blank %}
            <p class="cm-rev-text">"{{ section.settings.r3_text }}"</p>
          {% endif %}
        </div>
      {% endif %}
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
      "label": "Badge Sección",
      "default": "RESULTADOS COMPROBADOS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Más de 16.800 Personas Volvieron a Moverse Sin Dolor"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Historias reales de recuperación articular en toda Colombia."
    },
    {
      "type": "header",
      "content": "Reseña 1"
    },
    {
      "type": "text",
      "id": "r1_initials",
      "label": "Iniciales Reseña 1",
      "default": "SQ"
    },
    {
      "type": "text",
      "id": "r1_author",
      "label": "Nombre Autor 1",
      "default": "Sandra Eugenia Quintero"
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad Autor 1",
      "default": "Bucaramanga, Santander"
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Testimonio 1",
      "default": "A mis 52 años sentía crujidos en las manos y la piel muy seca. Con este colágeno marino y ajonjolí mis uñas dejaron de quebrarse y los dedos no se me inflaman en las mañanas. Producto 10 de 10."
    },
    {
      "type": "header",
      "content": "Reseña 2"
    },
    {
      "type": "text",
      "id": "r2_initials",
      "label": "Iniciales Reseña 2",
      "default": "HV"
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Nombre Autor 2",
      "default": "Héctor Fabio Valencia"
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad Autor 2",
      "default": "Manizales, Caldas"
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Testimonio 2",
      "default": "Excelente combinación de cúrcuma y colágeno. Sufría de bursitis en el hombro derecho y el dolor punzante disminuyó un 90% en 3 semanas. Muy satisfecho con la atención y la entrega."
    },
    {
      "type": "header",
      "content": "Reseña 3"
    },
    {
      "type": "text",
      "id": "r3_initials",
      "label": "Iniciales Reseña 3",
      "default": "MY"
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Nombre Autor 3",
      "default": "Miryam Yaneth Cárdenas"
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad Autor 3",
      "default": "Bogotá D.C."
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Testimonio 3",
      "default": "Tengo desgaste en la rodilla izquierda y no podía subir escaleras. Este colágeno marino me devolvió la tranquilidad para caminar sin renguear. Lo recomiendo con los ojos cerrados."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cm-reviews.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cm-reviews.liquid")

upgrade_cm_hero()
upgrade_cm_benefits()
upgrade_cm_ingredients()
upgrade_cm_pricing()
upgrade_cm_cod_steps()
upgrade_cm_reviews()
