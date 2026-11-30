import os

def upgrade_sf():
    # 1. SF-HERO
    sf_hero = """{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .sf-hero-section { background-color: {{ section.settings.hero_bg }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .sf-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .sf-btn-cta-master { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="sf-hero-section sf-serum-section" {{ section.shopify_attributes }}>
  <div class="sf-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="sf-hero-visual">
      <div class="sf-visual-glow"></div>
      
      {% if section.settings.hero_badge_left != blank %}
        <div class="sf-badge-floating top-left">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
          <span>{{ section.settings.hero_badge_left }}</span>
        </div>
      {% endif %}

      {% if section.settings.hero_image != blank %}
        <img id="sfHeroImg" class="sf-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Sérum Facial Vitamina C World TV' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="sfHeroImg" class="sf-main-product-img" src="{{ 'serum_x2.png' | asset_url }}" alt="Sérum Facial Vitamina C World TV" width="823" height="823" loading="eager">
      {% endif %}

      {% if section.settings.hero_badge_right != blank %}
        <div class="sf-badge-floating bottom-right">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          <span>{{ section.settings.hero_badge_right }}</span>
        </div>
      {% endif %}
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="sf-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      {% if section.settings.rating_text != blank or section.settings.verified_tag != blank %}
        <div class="sf-rating-pill">
          <div class="sf-stars">★★★★★</div>
          {% if section.settings.rating_text != blank %}
            <span class="sf-rating-text">{{ section.settings.rating_text }}</span>
          {% endif %}
          {% if section.settings.verified_tag != blank %}
            <span class="sf-tag-verified">{{ section.settings.verified_tag }}</span>
          {% endif %}
        </div>
      {% endif %}

      <!-- TITULAR DE IMPACTO -->
      {% if section.settings.headline_part1 != blank %}
        <h1 class="sf-hero-headline">
          {{ section.settings.headline_part1 }}
          {% if section.settings.headline_highlight != blank %}
            <span class="gold">{{ section.settings.headline_highlight }}</span>
          {% endif %}
        </h1>
      {% endif %}

      <!-- SUBTÍTULO DESCRIPTIVO -->
      {% if section.settings.subheadline != blank %}
        <p class="sf-hero-subheadline">
          {{ section.settings.subheadline }}
        </p>
      {% endif %}

      <!-- CAJA DE OFERTA Y PRECIO -->
      {% if section.settings.price_current != blank %}
        <div class="sf-hero-price-box">
          <div class="sf-price-row">
            <span class="sf-price-current">{{ section.settings.price_current }} <small>COP</small></span>
            {% if section.settings.price_old != blank %}
              <span class="sf-price-old">{{ section.settings.price_old }}</span>
            {% endif %}
            {% if section.settings.discount_tag != blank %}
              <span class="sf-discount-tag">{{ section.settings.discount_tag }}</span>
            {% endif %}
          </div>
          {% if section.settings.micro_trust_1 != blank or section.settings.micro_trust_2 != blank %}
            <div class="sf-micro-trust">
              {% if section.settings.micro_trust_1 != blank %}<span>✓ {{ section.settings.micro_trust_1 }}</span>{% endif %}
              {% if section.settings.micro_trust_2 != blank %}<span>✓ {{ section.settings.micro_trust_2 }}</span>{% endif %}
            </div>
          {% endif %}
        </div>
      {% endif %}

      <!-- BOTÓN MAESTRO DE ACCIÓN -->
      <button type="button" class="sf-btn-cta-master" onclick="openSerumModal('47994789134510', 118405, '1 Frasco (30 ml)')">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
        {% if section.settings.cta_text != blank %}
          <span>{{ section.settings.cta_text }}</span>
        {% endif %}
      </button>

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
      "label": "Imagen del Producto (Transparente)"
    },
    {
      "type": "text",
      "id": "hero_badge_left",
      "label": "Badge Flotante Izquierdo",
      "default": "Fórmula Dermo-Activa · 30ml"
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
      "label": "Texto Rating",
      "default": "4.9/5 · Más de 14.200 pieles renovadas"
    },
    {
      "type": "text",
      "id": "verified_tag",
      "label": "Etiqueta Verificado",
      "default": "VERIFICADO"
    },
    {
      "type": "text",
      "id": "headline_part1",
      "label": "Titular Parte 1",
      "default": "Recupera la luminosidad de tu piel, aclara manchas y "
    },
    {
      "type": "text",
      "id": "headline_highlight",
      "label": "Titular Destacado (Dorado)",
      "default": "atenúa líneas de expresión"
    },
    {
      "type": "textarea",
      "id": "subheadline",
      "label": "Subtítulo Persuasivo",
      "default": "Concentrado facial de alta pureza con Vitamina C estabilizada, Ácido Hialurónico, Vitamina E y Extractos Botánicos. Absorción ultraligera no grasa con efecto antioxidante y tensor inmediato."
    },
    {
      "type": "text",
      "id": "price_current",
      "label": "Precio Actual",
      "default": "$118.405"
    },
    {
      "type": "text",
      "id": "price_old",
      "label": "Precio Anterior",
      "default": "$130.000"
    },
    {
      "type": "text",
      "id": "discount_tag",
      "label": "Etiqueta Descuento",
      "default": "AHORRA $11.595 · 1 FRASCO"
    },
    {
      "type": "text",
      "id": "micro_trust_1",
      "label": "Micro Confianza 1",
      "default": "Envío Gratis a Colombia"
    },
    {
      "type": "text",
      "id": "micro_trust_2",
      "label": "Micro Confianza 2",
      "default": "Pagas al recibir en casa"
    },
    {
      "type": "text",
      "id": "cta_text",
      "label": "Texto Botón Principal",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "color",
      "id": "hero_bg",
      "label": "Fondo Sección Hero",
      "default": "#110C06"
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
      "label": "Fondo Botón CTA",
      "default": "#F59E0B"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/sf-hero.liquid", "w", encoding="utf-8") as f:
        f.write(sf_hero)
    print("Updated sf-hero.liquid")

    # 2. SF-BENEFITS
    sf_benefits = """<!-- 4. BENEFICIOS CLÍNICOS Y COSMÉTICOS -->
<section class="sf-benefits-section sf-serum-section" {{ section.shopify_attributes }}>
  <div class="sf-section-container">
    
    <div class="sf-section-header">
      {% if section.settings.badge != blank %}
        <span class="sf-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="sf-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="sf-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="sf-benefits-grid">
      {% if section.settings.b1_title != blank or section.settings.b1_desc != blank %}
        <div class="sf-benefit-card">
          <div class="sf-benefit-header">
            <div class="sf-benefit-badge-num">1</div>
            {% if section.settings.b1_title != blank %}
              <h3 class="sf-benefit-title">{{ section.settings.b1_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b1_desc != blank %}
            <p class="sf-benefit-desc">{{ section.settings.b1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b2_title != blank or section.settings.b2_desc != blank %}
        <div class="sf-benefit-card">
          <div class="sf-benefit-header">
            <div class="sf-benefit-badge-num">2</div>
            {% if section.settings.b2_title != blank %}
              <h3 class="sf-benefit-title">{{ section.settings.b2_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b2_desc != blank %}
            <p class="sf-benefit-desc">{{ section.settings.b2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b3_title != blank or section.settings.b3_desc != blank %}
        <div class="sf-benefit-card">
          <div class="sf-benefit-header">
            <div class="sf-benefit-badge-num">3</div>
            {% if section.settings.b3_title != blank %}
              <h3 class="sf-benefit-title">{{ section.settings.b3_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b3_desc != blank %}
            <p class="sf-benefit-desc">{{ section.settings.b3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b4_title != blank or section.settings.b4_desc != blank %}
        <div class="sf-benefit-card">
          <div class="sf-benefit-header">
            <div class="sf-benefit-badge-num">4</div>
            {% if section.settings.b4_title != blank %}
              <h3 class="sf-benefit-title">{{ section.settings.b4_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b4_desc != blank %}
            <p class="sf-benefit-desc">{{ section.settings.b4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
    </div>

  </div>
</section>

{% schema %}
{
  "name": "4. Beneficios Clínicos",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "RESULTADOS VISIBLES DESDE LAS PRIMERAS SEMANAS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Transformación integral para la juventud de tu rostro"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Una fórmula cosmecéutica de alta penetración que combate los 4 signos principales del envejecimiento cutáneo sin irritar tu piel."
    },
    {
      "type": "text",
      "id": "b1_title",
      "label": "Beneficio 1 - Título",
      "default": "Luminosidad y Resplandor Radiante"
    },
    {
      "type": "textarea",
      "id": "b1_desc",
      "label": "Beneficio 1 - Detalle",
      "default": "Elimina el aspecto de piel cansada y opaca. La Vitamina C neutraliza los radicales libres del ambiente, devolviendo una luz natural y saludable a tu cutis."
    },
    {
      "type": "text",
      "id": "b2_title",
      "label": "Beneficio 2 - Título",
      "default": "Despigmentación y Tono Uniforme"
    },
    {
      "type": "textarea",
      "id": "b2_desc",
      "label": "Beneficio 2 - Detalle",
      "default": "Inhibe la sobreproducción de melanina para atenuar visiblemente manchas solares, manchas hormonales (melasma) e hiperpigmentación post-acné."
    },
    {
      "type": "text",
      "id": "b3_title",
      "label": "Beneficio 3 - Título",
      "default": "Hidratación Profunda con Ácido Hialurónico"
    },
    {
      "type": "textarea",
      "id": "b3_desc",
      "label": "Beneficio 3 - Detalle",
      "default": "Atrae hasta 1.000 veces su peso en agua a las capas dérmicas, rellenando micro-arrugas y manteniendo el rostro jugoso y suave durante todo el día."
    },
    {
      "type": "text",
      "id": "b4_title",
      "label": "Beneficio 4 - Título",
      "default": "Efecto Tensor y Estímulo de Colágeno"
    },
    {
      "type": "textarea",
      "id": "b4_desc",
      "label": "Beneficio 4 - Detalle",
      "default": "Reactiva los fibroblastos dérmicos para sintetizar nuevo colágeno natural, restaurando la firmeza, elasticidad y definición del óvalo facial."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/sf-benefits.liquid", "w", encoding="utf-8") as f:
        f.write(sf_benefits)
    print("Updated sf-benefits.liquid")

    # 3. SF-INGREDIENTS
    sf_ing = """<!-- 5. INGREDIENTES ACTIVOS DE ALTA PUREZA -->
<section class="sf-ingredients-section sf-serum-section" {{ section.shopify_attributes }}>
  <div class="sf-section-container">
    
    <div class="sf-section-header">
      {% if section.settings.badge != blank %}
        <span class="sf-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="sf-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="sf-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="sf-ingredients-grid">
      {% if section.settings.ing_1_title != blank %}
        <div class="sf-ingredient-card">
          {% if section.settings.ing_1_img != blank %}
            <img class="sf-ingredient-img" src="{{ section.settings.ing_1_img | image_url: width: 200 }}" alt="{{ section.settings.ing_1_title }}" width="80" height="80" loading="lazy">
          {% else %}
            <img class="sf-ingredient-img" src="{{ 'serum_ing_vitaminac.png' | asset_url }}" alt="Vitamina C Estabilizada" width="80" height="80" loading="lazy">
          {% endif %}
          <h4 class="sf-ingredient-name">{{ section.settings.ing_1_title }}</h4>
          {% if section.settings.ing_1_role != blank %}
            <span class="sf-ingredient-role">{{ section.settings.ing_1_role }}</span>
          {% endif %}
          {% if section.settings.ing_1_desc != blank %}
            <p class="sf-ingredient-desc">{{ section.settings.ing_1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing_2_title != blank %}
        <div class="sf-ingredient-card">
          {% if section.settings.ing_2_img != blank %}
            <img class="sf-ingredient-img" src="{{ section.settings.ing_2_img | image_url: width: 200 }}" alt="{{ section.settings.ing_2_title }}" width="80" height="80" loading="lazy">
          {% else %}
            <img class="sf-ingredient-img" src="{{ 'serum_ing_hialuronico.png' | asset_url }}" alt="Ácido Hialurónico" width="80" height="80" loading="lazy">
          {% endif %}
          <h4 class="sf-ingredient-name">{{ section.settings.ing_2_title }}</h4>
          {% if section.settings.ing_2_role != blank %}
            <span class="sf-ingredient-role">{{ section.settings.ing_2_role }}</span>
          {% endif %}
          {% if section.settings.ing_2_desc != blank %}
            <p class="sf-ingredient-desc">{{ section.settings.ing_2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing_3_title != blank %}
        <div class="sf-ingredient-card">
          {% if section.settings.ing_3_img != blank %}
            <img class="sf-ingredient-img" src="{{ section.settings.ing_3_img | image_url: width: 200 }}" alt="{{ section.settings.ing_3_title }}" width="80" height="80" loading="lazy">
          {% else %}
            <img class="sf-ingredient-img" src="{{ 'serum_ing_vitaminae.png' | asset_url }}" alt="Vitamina E" width="80" height="80" loading="lazy">
          {% endif %}
          <h4 class="sf-ingredient-name">{{ section.settings.ing_3_title }}</h4>
          {% if section.settings.ing_3_role != blank %}
            <span class="sf-ingredient-role">{{ section.settings.ing_3_role }}</span>
          {% endif %}
          {% if section.settings.ing_3_desc != blank %}
            <p class="sf-ingredient-desc">{{ section.settings.ing_3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing_4_title != blank %}
        <div class="sf-ingredient-card">
          {% if section.settings.ing_4_img != blank %}
            <img class="sf-ingredient-img" src="{{ section.settings.ing_4_img | image_url: width: 200 }}" alt="{{ section.settings.ing_4_title }}" width="80" height="80" loading="lazy">
          {% else %}
            <img class="sf-ingredient-img" src="{{ 'serum_ing_botanico.png' | asset_url }}" alt="Extractos Botánicos" width="80" height="80" loading="lazy">
          {% endif %}
          <h4 class="sf-ingredient-name">{{ section.settings.ing_4_title }}</h4>
          {% if section.settings.ing_4_role != blank %}
            <span class="sf-ingredient-role">{{ section.settings.ing_4_role }}</span>
          {% endif %}
          {% if section.settings.ing_4_desc != blank %}
            <p class="sf-ingredient-desc">{{ section.settings.ing_4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing_5_title != blank %}
        <div class="sf-ingredient-card">
          {% if section.settings.ing_5_img != blank %}
            <img class="sf-ingredient-img" src="{{ section.settings.ing_5_img | image_url: width: 200 }}" alt="{{ section.settings.ing_5_title }}" width="80" height="80" loading="lazy">
          {% else %}
            <img class="sf-ingredient-img" src="{{ 'serum_ing_dermoligera.png' | asset_url }}" alt="Base Dermo-Ligera" width="80" height="80" loading="lazy">
          {% endif %}
          <h4 class="sf-ingredient-name">{{ section.settings.ing_5_title }}</h4>
          {% if section.settings.ing_5_role != blank %}
            <span class="sf-ingredient-role">{{ section.settings.ing_5_role }}</span>
          {% endif %}
          {% if section.settings.ing_5_desc != blank %}
            <p class="sf-ingredient-desc">{{ section.settings.ing_5_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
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
      "label": "Badge Sección",
      "default": "SINERGIA COSMECÉUTICA AVANZADA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "5 Activos Clave en Perfecta Armonía Dérmica"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Lead Sección",
      "default": "Cada gota reúne concentraciones óptimas de ingredientes clínicamente comprobados para penetrar las capas profundas de tu piel sin causar descamación ni rojeces."
    },
    {
      "type": "image_picker",
      "id": "ing_1_img",
      "label": "Imagen Ingrediente 1"
    },
    {
      "type": "text",
      "id": "ing_1_title",
      "label": "Título Ingrediente 1",
      "default": "Vitamina C Pura"
    },
    {
      "type": "text",
      "id": "ing_1_role",
      "label": "Rol Ingrediente 1",
      "default": "Iluminador & Antioxidante"
    },
    {
      "type": "textarea",
      "id": "ing_1_desc",
      "label": "Detalle Ingrediente 1",
      "default": "Forma estabilizada de máxima biodisponibilidad que neutraliza el daño solar y despigmenta manchas."
    },
    {
      "type": "image_picker",
      "id": "ing_2_img",
      "label": "Imagen Ingrediente 2"
    },
    {
      "type": "text",
      "id": "ing_2_title",
      "label": "Título Ingrediente 2",
      "default": "Ácido Hialurónico"
    },
    {
      "type": "text",
      "id": "ing_2_role",
      "label": "Rol Ingrediente 2",
      "default": "Hidratación Multicapa"
    },
    {
      "type": "textarea",
      "id": "ing_2_desc",
      "label": "Detalle Ingrediente 2",
      "default": "Moléculas de bajo y alto peso que retienen agua y restauran la elasticidad cutánea."
    },
    {
      "type": "image_picker",
      "id": "ing_3_img",
      "label": "Imagen Ingrediente 3"
    },
    {
      "type": "text",
      "id": "ing_3_title",
      "label": "Título Ingrediente 3",
      "default": "Vitamina E Pura"
    },
    {
      "type": "text",
      "id": "ing_3_role",
      "label": "Rol Ingrediente 3",
      "default": "Escudo Dérmico"
    },
    {
      "type": "textarea",
      "id": "ing_3_desc",
      "label": "Detalle Ingrediente 3",
      "default": "Potencia la acción de la Vitamina C y refuerza la barrera lipídica contra la polución urbana."
    },
    {
      "type": "image_picker",
      "id": "ing_4_img",
      "label": "Imagen Ingrediente 4"
    },
    {
      "type": "text",
      "id": "ing_4_title",
      "label": "Título Ingrediente 4",
      "default": "Extractos Botánicos"
    },
    {
      "type": "text",
      "id": "ing_4_role",
      "label": "Rol Ingrediente 4",
      "default": "Calmante & Descongestivo"
    },
    {
      "type": "textarea",
      "id": "ing_4_desc",
      "label": "Detalle Ingrediente 4",
      "default": "Fitocomplejos vegetales que calman rojeces, suavizan la textura y reducen poros dilatados."
    },
    {
      "type": "image_picker",
      "id": "ing_5_img",
      "label": "Imagen Ingrediente 5"
    },
    {
      "type": "text",
      "id": "ing_5_title",
      "label": "Título Ingrediente 5",
      "default": "Base Dermo-Ligera"
    },
    {
      "type": "text",
      "id": "ing_5_role",
      "label": "Rol Ingrediente 5",
      "default": "Tacto Seda No Graso"
    },
    {
      "type": "textarea",
      "id": "ing_5_desc",
      "label": "Detalle Ingrediente 5",
      "default": "Vehículo de rápida absorción que no obstruye poros ni deja brillos grasos residuales."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/sf-ingredients.liquid", "w", encoding="utf-8") as f:
        f.write(sf_ing)
    print("Updated sf-ingredients.liquid")

    # 4. SF-USAGE
    sf_usage = """<!-- 6. MODO DE USO Y RUTINA DIARIA -->
<section class="sf-usage-section sf-serum-section" {{ section.shopify_attributes }}>
  <div class="sf-section-container">
    
    <div class="sf-section-header">
      {% if section.settings.badge != blank %}
        <span class="sf-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="sf-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="sf-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="sf-usage-banner">
      
      <div class="sf-usage-visual">
        {% if section.settings.usage_image != blank %}
          <img src="{{ section.settings.usage_image | image_url: width: 600 }}" alt="Modo de Uso Sérum Facial" width="480" height="360" loading="lazy">
        {% else %}
          <img src="{{ 'uso_serum.png' | asset_url }}" alt="Modo de Uso Sérum Facial" width="480" height="360" loading="lazy">
        {% endif %}
      </div>

      <div class="sf-usage-steps">
        {% if section.settings.step_1_title != blank or section.settings.step_1_desc != blank %}
          <div class="sf-usage-step-item">
            <div class="sf-usage-step-num">1</div>
            <div class="sf-usage-step-text">
              {% if section.settings.step_1_title != blank %}
                <strong>{{ section.settings.step_1_title }}</strong>
              {% endif %}
              {% if section.settings.step_1_desc != blank %}
                <p>{{ section.settings.step_1_desc }}</p>
              {% endif %}
            </div>
          </div>
        {% endif %}

        {% if section.settings.step_2_title != blank or section.settings.step_2_desc != blank %}
          <div class="sf-usage-step-item">
            <div class="sf-usage-step-num">2</div>
            <div class="sf-usage-step-text">
              {% if section.settings.step_2_title != blank %}
                <strong>{{ section.settings.step_2_title }}</strong>
              {% endif %}
              {% if section.settings.step_2_desc != blank %}
                <p>{{ section.settings.step_2_desc }}</p>
              {% endif %}
            </div>
          </div>
        {% endif %}

        {% if section.settings.step_3_title != blank or section.settings.step_3_desc != blank %}
          <div class="sf-usage-step-item">
            <div class="sf-usage-step-num">3</div>
            <div class="sf-usage-step-text">
              {% if section.settings.step_3_title != blank %}
                <strong>{{ section.settings.step_3_title }}</strong>
              {% endif %}
              {% if section.settings.step_3_desc != blank %}
                <p>{{ section.settings.step_3_desc }}</p>
              {% endif %}
            </div>
          </div>
        {% endif %}
      </div>

    </div>

  </div>
</section>

{% schema %}
{
  "name": "6. Modo de Uso",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "RUTINA DERMOCÉUTICA SIMPLE"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Solo 60 segundos al día para transformar tu piel"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Lead Sección",
      "default": "Incorpora el sérum fácilmente en tu cuidado diario. Textura sedosa que se absorbe de inmediato sin dejar residuos grasos."
    },
    {
      "type": "image_picker",
      "id": "usage_image",
      "label": "Imagen Guía de Uso"
    },
    {
      "type": "text",
      "id": "step_1_title",
      "label": "Paso 1 - Título",
      "default": "Paso 1: Limpieza Facial"
    },
    {
      "type": "textarea",
      "id": "step_1_desc",
      "label": "Paso 1 - Detalle",
      "default": "Lava tu rostro con agua tibia y tu limpiador habitual. Seca suavemente a toquecitos con una toalla limpia dejando la piel ligeramente receptiva."
    },
    {
      "type": "text",
      "id": "step_2_title",
      "label": "Paso 2 - Título",
      "default": "Paso 2: Dosificación Precisa"
    },
    {
      "type": "textarea",
      "id": "step_2_desc",
      "label": "Paso 2 - Detalle",
      "default": "Deposita de 3 a 4 gotas en la yema de tus dedos o directamente sobre frente, mejillas y mentón, evitando el contacto directo del gotero con la piel."
    },
    {
      "type": "text",
      "id": "step_3_title",
      "label": "Paso 3 - Título",
      "default": "Paso 3: Masaje Ascendente"
    },
    {
      "type": "textarea",
      "id": "step_3_desc",
      "label": "Paso 3 - Detalle",
      "default": "Extiende con movimientos suaves ascendentes y circulares desde el centro hacia afuera y en el cuello. En el día, sella siempre con tu protector solar favorito."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/sf-usage.liquid", "w", encoding="utf-8") as f:
        f.write(sf_usage)
    print("Updated sf-usage.liquid")

    # 5. SF-PRICING
    sf_pricing = """<!-- 7. TABLA DE PAQUETES Y PRECIOS PROMOCIONALES -->
<section class="sf-pricing-section sf-serum-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="sf-section-container">
    <div class="sf-section-header">
      {% if section.settings.badge != blank %}
        <span class="sf-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="sf-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="sf-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="sf-bundles-grid">
      
      <!-- PAQUETE 1: 1 FRASCO -->
      {% if section.settings.p1_title != blank %}
        <div class="sf-bundle-card" onclick="openSerumModal('{{ section.settings.p1_variant | default: '47994789134510' }}', 118405, '{{ section.settings.p1_title | escape }}')">
          <div class="sf-bundle-top">
            <h3>{{ section.settings.p1_title }}</h3>
            {% if section.settings.p1_subtitle != blank %}
              <p class="sf-bundle-subtitle">{{ section.settings.p1_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.pkg_1_img != blank %}
            <img class="sf-bundle-img" src="{{ section.settings.pkg_1_img | image_url: width: 400 }}" alt="{{ section.settings.p1_title }}" width="175" height="160" loading="eager">
          {% else %}
            <img class="sf-bundle-img" src="{{ 'serum_x1.png' | asset_url }}" alt="1 Frasco Sérum Facial Vitamina C" width="175" height="160" loading="eager">
          {% endif %}
          <div class="sf-bundle-pricing">
            {% if section.settings.p1_old_price != blank %}
              <span class="sf-b-old">{{ section.settings.p1_old_price }}</span>
            {% endif %}
            {% if section.settings.p1_price != blank %}
              <div class="sf-b-current">{{ section.settings.p1_price }} <small>COP</small></div>
            {% endif %}
            {% if section.settings.p1_save_tag != blank %}
              <span class="sf-b-tag green">{{ section.settings.p1_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="sf-bundle-perks">
            {% if section.settings.p1_perk1 != blank %}<li>✓ {{ section.settings.p1_perk1 }}</li>{% endif %}
            {% if section.settings.p1_perk2 != blank %}<li>✓ {{ section.settings.p1_perk2 }}</li>{% endif %}
            {% if section.settings.p1_perk3 != blank %}<li>✓ {{ section.settings.p1_perk3 }}</li>{% endif %}
            {% if section.settings.p1_perk4 != blank %}<li>✓ {{ section.settings.p1_perk4 }}</li>{% endif %}
          </ul>
          {% if section.settings.p1_btn_text != blank %}
            <button type="button" class="sf-bundle-btn secondary">{{ section.settings.p1_btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      {% if section.settings.p2_title != blank %}
        <div class="sf-bundle-card featured" onclick="openSerumModal('{{ section.settings.p2_variant | default: '47994789101742' }}', 199900, '{{ section.settings.p2_title | escape }}')">
          {% if section.settings.p2_ribbon != blank %}
            <div class="sf-bundle-ribbon">{{ section.settings.p2_ribbon }}</div>
          {% endif %}
          <div class="sf-bundle-top">
            <h3>{{ section.settings.p2_title }}</h3>
            {% if section.settings.p2_subtitle != blank %}
              <p class="sf-bundle-subtitle">{{ section.settings.p2_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.pkg_2_img != blank %}
            <img class="sf-bundle-img" src="{{ section.settings.pkg_2_img | image_url: width: 400 }}" alt="{{ section.settings.p2_title }}" width="175" height="160" loading="eager">
          {% else %}
            <img class="sf-bundle-img" src="{{ 'serum_x2.png' | asset_url }}" alt="2 Frascos Sérum Facial Vitamina C" width="175" height="160" loading="eager">
          {% endif %}
          <div class="sf-bundle-pricing">
            {% if section.settings.p2_old_price != blank %}
              <span class="sf-b-old">{{ section.settings.p2_old_price }}</span>
            {% endif %}
            {% if section.settings.p2_price != blank %}
              <div class="sf-b-current">{{ section.settings.p2_price }} <small>COP</small></div>
            {% endif %}
            {% if section.settings.p2_unit_text != blank %}
              <span class="sf-b-unit">{{ section.settings.p2_unit_text }}</span>
            {% endif %}
            {% if section.settings.p2_save_tag != blank %}
              <span class="sf-b-tag gold">{{ section.settings.p2_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="sf-bundle-perks">
            {% if section.settings.p2_perk1 != blank %}<li>⭐ {{ section.settings.p2_perk1 }}</li>{% endif %}
            {% if section.settings.p2_perk2 != blank %}<li>✓ {{ section.settings.p2_perk2 }}</li>{% endif %}
            {% if section.settings.p2_perk3 != blank %}<li>✓ {{ section.settings.p2_perk3 }}</li>{% endif %}
            {% if section.settings.p2_perk4 != blank %}<li>✓ {{ section.settings.p2_perk4 }}</li>{% endif %}
          </ul>
          {% if section.settings.p2_btn_text != blank %}
            <button type="button" class="sf-bundle-btn primary">{{ section.settings.p2_btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      {% if section.settings.p3_title != blank %}
        <div class="sf-bundle-card" onclick="openSerumModal('{{ section.settings.p3_variant | default: '47994789068974' }}', 269900, '{{ section.settings.p3_title | escape }}')">
          {% if section.settings.p3_ribbon != blank %}
            <div class="sf-bundle-ribbon" style="background: linear-gradient(135deg, #10B981, #059669); color: #FFF;">{{ section.settings.p3_ribbon }}</div>
          {% endif %}
          <div class="sf-bundle-top">
            <h3>{{ section.settings.p3_title }}</h3>
            {% if section.settings.p3_subtitle != blank %}
              <p class="sf-bundle-subtitle">{{ section.settings.p3_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.pkg_3_img != blank %}
            <img class="sf-bundle-img" src="{{ section.settings.pkg_3_img | image_url: width: 400 }}" alt="{{ section.settings.p3_title }}" width="175" height="160" loading="eager">
          {% else %}
            <img class="sf-bundle-img" src="{{ 'serum_x3.png' | asset_url }}" alt="3 Frascos Sérum Facial Vitamina C" width="175" height="160" loading="eager">
          {% endif %}
          <div class="sf-bundle-pricing">
            {% if section.settings.p3_old_price != blank %}
              <span class="sf-b-old">{{ section.settings.p3_old_price }}</span>
            {% endif %}
            {% if section.settings.p3_price != blank %}
              <div class="sf-b-current">{{ section.settings.p3_price }} <small>COP</small></div>
            {% endif %}
            {% if section.settings.p3_unit_text != blank %}
              <span class="sf-b-unit">{{ section.settings.p3_unit_text }}</span>
            {% endif %}
            {% if section.settings.p3_save_tag != blank %}
              <span class="sf-b-tag green">{{ section.settings.p3_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="sf-bundle-perks">
            {% if section.settings.p3_perk1 != blank %}<li>💎 {{ section.settings.p3_perk1 }}</li>{% endif %}
            {% if section.settings.p3_perk2 != blank %}<li>✓ {{ section.settings.p3_perk2 }}</li>{% endif %}
            {% if section.settings.p3_perk3 != blank %}<li>✓ {{ section.settings.p3_perk3 }}</li>{% endif %}
            {% if section.settings.p3_perk4 != blank %}<li>✓ {{ section.settings.p3_perk4 }}</li>{% endif %}
          </ul>
          {% if section.settings.p3_btn_text != blank %}
            <button type="button" class="sf-bundle-btn secondary">{{ section.settings.p3_btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

    </div>
  </div>
</section>

{% schema %}
{
  "name": "7. Paquetes y Precios",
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
      "default": "Elige tu tratamiento de luminosidad facial"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Lead Sección",
      "default": "Envío prioritario 100% gratis a toda Colombia. Pagas en efectivo únicamente cuando el repartidor te entregue en tus manos."
    },
    {
      "type": "header",
      "content": "Paquete 1 (1 Frasco)"
    },
    {
      "type": "text",
      "id": "p1_variant",
      "label": "ID Variante Paquete 1",
      "default": "47994789134510"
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
      "id": "pkg_1_img",
      "label": "Imagen Paquete 1"
    },
    {
      "type": "text",
      "id": "p1_old_price",
      "label": "Precio Anterior P1",
      "default": "$130.000"
    },
    {
      "type": "text",
      "id": "p1_price",
      "label": "Precio Actual P1",
      "default": "$118.405"
    },
    {
      "type": "text",
      "id": "p1_save_tag",
      "label": "Tag Ahorro P1",
      "default": "AHORRAS $11.595"
    },
    {
      "type": "text",
      "id": "p1_perk1",
      "label": "Beneficio 1 P1",
      "default": "1 Frasco Sérum Facial con Gotero (20 ml)"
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
      "default": "Pagas al recibir en efectivo en casa"
    },
    {
      "type": "text",
      "id": "p1_perk4",
      "label": "Beneficio 4 P1"
    },
    {
      "type": "text",
      "id": "p1_btn_text",
      "label": "Texto Botón P1",
      "default": "ELEGIR ESTE PAQUETE"
    },
    {
      "type": "header",
      "content": "Paquete 2 (2 Frascos - Más Vendido)"
    },
    {
      "type": "text",
      "id": "p2_variant",
      "label": "ID Variante Paquete 2",
      "default": "47994789101742"
    },
    {
      "type": "text",
      "id": "p2_ribbon",
      "label": "Ribbon Superior P2",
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
      "default": "Dúo Luminosidad Continua (60 días)"
    },
    {
      "type": "image_picker",
      "id": "pkg_2_img",
      "label": "Imagen Paquete 2"
    },
    {
      "type": "text",
      "id": "p2_old_price",
      "label": "Precio Anterior P2",
      "default": "$260.000"
    },
    {
      "type": "text",
      "id": "p2_price",
      "label": "Precio Actual P2",
      "default": "$199.900"
    },
    {
      "type": "text",
      "id": "p2_unit_text",
      "label": "Texto Precio Unitario P2",
      "default": "Solo $99.950 por frasco"
    },
    {
      "type": "text",
      "id": "p2_save_tag",
      "label": "Tag Ahorro P2",
      "default": "AHORRAS $60.100 · EL MÁS POPULAR"
    },
    {
      "type": "text",
      "id": "p2_perk1",
      "label": "Beneficio 1 P2",
      "default": "Tratamiento Dermo-Intensivo 40 ml"
    },
    {
      "type": "text",
      "id": "p2_perk2",
      "label": "Beneficio 2 P2",
      "default": "2 Frascos Sérum Facial Vitamina C"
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
      "type": "text",
      "id": "p2_btn_text",
      "label": "Texto Botón P2",
      "default": "ELEGIR ESTE PAQUETE"
    },
    {
      "type": "header",
      "content": "Paquete 3 (3 Frascos - Máximo Ahorro)"
    },
    {
      "type": "text",
      "id": "p3_variant",
      "label": "ID Variante Paquete 3",
      "default": "47994789068974"
    },
    {
      "type": "text",
      "id": "p3_ribbon",
      "label": "Ribbon Superior P3",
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
      "default": "Tratamiento Clínico Completo (90 días)"
    },
    {
      "type": "image_picker",
      "id": "pkg_3_img",
      "label": "Imagen Paquete 3"
    },
    {
      "type": "text",
      "id": "p3_old_price",
      "label": "Precio Anterior P3",
      "default": "$390.000"
    },
    {
      "type": "text",
      "id": "p3_price",
      "label": "Precio Actual P3",
      "default": "$269.900"
    },
    {
      "type": "text",
      "id": "p3_unit_text",
      "label": "Texto Precio Unitario P3",
      "default": "Solo $89.966 por frasco"
    },
    {
      "type": "text",
      "id": "p3_save_tag",
      "label": "Tag Ahorro P3",
      "default": "AHORRAS $120.100"
    },
    {
      "type": "text",
      "id": "p3_perk1",
      "label": "Beneficio 1 P3",
      "default": "Máxima Despigmentación & Antiedad"
    },
    {
      "type": "text",
      "id": "p3_perk2",
      "label": "Beneficio 2 P3",
      "default": "3 Frascos Sérum Facial Vitamina C (60 ml)"
    },
    {
      "type": "text",
      "id": "p3_perk3",
      "label": "Beneficio 3 P3",
      "default": "Envío Prioritario 100% Gratis"
    },
    {
      "type": "text",
      "id": "p3_perk4",
      "label": "Beneficio 4 P3",
      "default": "Pago Contraentrega en casa"
    },
    {
      "type": "text",
      "id": "p3_btn_text",
      "label": "Texto Botón P3",
      "default": "ELEGIR ESTE PAQUETE"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/sf-pricing.liquid", "w", encoding="utf-8") as f:
        f.write(sf_pricing)
    print("Updated sf-pricing.liquid")

    # 6. SF-REVIEWS
    sf_reviews = """<!-- 10. TESTIMONIOS Y RESEÑAS VERIFICADAS -->
<section class="sf-reviews-section sf-serum-section" {{ section.shopify_attributes }}>
  <div class="sf-section-container">
    
    <div class="sf-section-header">
      {% if section.settings.badge != blank %}
        <span class="sf-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="sf-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="sf-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="sf-reviews-grid">
      {% if section.settings.r1_author != blank or section.settings.r1_text != blank %}
        <div class="sf-review-card">
          <div class="sf-review-author">
            <div class="sf-review-avatar">{{ section.settings.r1_initials | default: 'LG' }}</div>
            <div class="sf-review-meta">
              {% if section.settings.r1_author != blank %}
                <strong>{{ section.settings.r1_author }}</strong>
              {% endif %}
              {% if section.settings.r1_city != blank %}
                <span>{{ section.settings.r1_city }} · Compradora Verificada</span>
              {% endif %}
            </div>
          </div>
          <div class="sf-stars">★★★★★</div>
          {% if section.settings.r1_text != blank %}
            <p class="sf-review-text">"{{ section.settings.r1_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r2_author != blank or section.settings.r2_text != blank %}
        <div class="sf-review-card">
          <div class="sf-review-author">
            <div class="sf-review-avatar">{{ section.settings.r2_initials | default: 'CR' }}</div>
            <div class="sf-review-meta">
              {% if section.settings.r2_author != blank %}
                <strong>{{ section.settings.r2_author }}</strong>
              {% endif %}
              {% if section.settings.r2_city != blank %}
                <span>{{ section.settings.r2_city }} · Compradora Verificada</span>
              {% endif %}
            </div>
          </div>
          <div class="sf-stars">★★★★★</div>
          {% if section.settings.r2_text != blank %}
            <p class="sf-review-text">"{{ section.settings.r2_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r3_author != blank or section.settings.r3_text != blank %}
        <div class="sf-review-card">
          <div class="sf-review-author">
            <div class="sf-review-avatar">{{ section.settings.r3_initials | default: 'AM' }}</div>
            <div class="sf-review-meta">
              {% if section.settings.r3_author != blank %}
                <strong>{{ section.settings.r3_author }}</strong>
              {% endif %}
              {% if section.settings.r3_city != blank %}
                <span>{{ section.settings.r3_city }} · Compradora Verificada</span>
              {% endif %}
            </div>
          </div>
          <div class="sf-stars">★★★★★</div>
          {% if section.settings.r3_text != blank %}
            <p class="sf-review-text">"{{ section.settings.r3_text }}"</p>
          {% endif %}
        </div>
      {% endif %}
    </div>

  </div>
</section>

{% schema %}
{
  "name": "10. Reseñas y Testimonios",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Badge Sección",
      "default": "EXPERIENCIAS REALES"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Lo que dicen quienes ya iluminaron su piel"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Lead Sección",
      "default": "Más de 14.200 mujeres y hombres en Colombia han transformado la textura y el brillo de su cutis con nuestra fórmula."
    },
    {
      "type": "text",
      "id": "r1_initials",
      "label": "Iniciales Autor 1",
      "default": "LG"
    },
    {
      "type": "text",
      "id": "r1_author",
      "label": "Nombre Autor 1",
      "default": "Lorena Gutiérrez"
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad Autor 1",
      "default": "Bogotá D.C."
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Testimonio 1",
      "default": "Tenía manchitas por el sol y después de 3 semanas con el sérum mi piel se ve con un brillo saludable que hace años no tenía. No deja sensación grasosa para nada, es una seda. ¡Súper recomendado!"
    },
    {
      "type": "text",
      "id": "r2_initials",
      "label": "Iniciales Autor 2",
      "default": "CR"
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Nombre Autor 2",
      "default": "Carolina Restrepo"
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad Autor 2",
      "default": "Medellín"
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Testimonio 2",
      "default": "El mejor sérum con vitamina C que he probado en Colombia. Tengo piel mixta y la mayoría me sacaban brotes o me dejaban la cara brillante, pero este se absorbe en segundos y el maquillaje queda impecable encima."
    },
    {
      "type": "text",
      "id": "r3_initials",
      "label": "Iniciales Autor 3",
      "default": "AM"
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Nombre Autor 3",
      "default": "Andrea Morales"
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad Autor 3",
      "default": "Cali"
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Testimonio 3",
      "default": "Compré la promo de 2 frascos y ha sido la mejor inversión para mi rostro. Las líneas finas alrededor de los ojos se han difuminado y el pago contraentrega fue facilísimo, llegó en 48 horas exactas."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/sf-reviews.liquid", "w", encoding="utf-8") as f:
        f.write(sf_reviews)
    print("Updated sf-reviews.liquid")

upgrade_sf()

