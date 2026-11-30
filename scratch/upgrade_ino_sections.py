import os

def create_ino_sections():
    # 1. INO-HERO
    ino_hero = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-hero-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="ino-hero-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="ino-hero-visual">
      <div class="ino-visual-glow"></div>
      
      {% if section.settings.badge_left != blank %}
        <div class="ino-badge-floating top-left">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#A78BFA" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
          <span>{{ section.settings.badge_left }}</span>
        </div>
      {% endif %}

      {% if section.settings.hero_image != blank %}
        <img id="inoHeroImg" class="ino-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Inositol Orebitol World TV' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="inoHeroImg" class="ino-main-product-img" src="{{ 'inositol_x1.png' | asset_url }}" alt="Inositol Orebitol World TV" width="823" height="823" loading="eager">
      {% endif %}

      {% if section.settings.badge_right != blank %}
        <div class="ino-badge-floating bottom-right">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          <span>{{ section.settings.badge_right }}</span>
        </div>
      {% endif %}
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="ino-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      {% if section.settings.rating_text != blank or section.settings.verified_tag != blank %}
        <div class="ino-rating-pill">
          <div class="ino-stars">★★★★★</div>
          {% if section.settings.rating_text != blank %}
            <span class="ino-rating-text">{{ section.settings.rating_text }}</span>
          {% endif %}
          {% if section.settings.verified_tag != blank %}
            <span class="ino-tag-verified">{{ section.settings.verified_tag }}</span>
          {% endif %}
        </div>
      {% endif %}

      <!-- TITULAR DE IMPACTO -->
      {% if section.settings.headline != blank %}
        <h1 class="ino-hero-headline">
          {{ section.settings.headline }}
        </h1>
      {% endif %}

      <!-- SUBTÍTULO DESCRIPTIVO -->
      {% if section.settings.subhead != blank %}
        <p class="ino-hero-subhead">
          {{ section.settings.subhead }}
        </p>
      {% endif %}

      <!-- CAJA DE OFERTA Y PRECIO -->
      {% if section.settings.price_current != blank %}
        <div class="ino-hero-price-box">
          <div class="ino-price-row">
            <span class="ino-price-current">{{ section.settings.price_current }} <small>COP</small></span>
            {% if section.settings.price_old != blank %}
              <span class="ino-price-old">{{ section.settings.price_old }}</span>
            {% endif %}
            {% if section.settings.save_badge != blank %}
              <span class="ino-discount-tag">{{ section.settings.save_badge }}</span>
            {% endif %}
          </div>
          {% if section.settings.trust_note_1 != blank or section.settings.trust_note_2 != blank %}
            <div class="ino-micro-trust">
              {% if section.settings.trust_note_1 != blank %}<span>✓ {{ section.settings.trust_note_1 }}</span>{% endif %}
              {% if section.settings.trust_note_2 != blank %}<span>✓ {{ section.settings.trust_note_2 }}</span>{% endif %}
            </div>
          {% endif %}
        </div>
      {% endif %}

      <!-- BOTÓN MAESTRO DE ACCIÓN -->
      <button type="button" class="ino-btn-cta-master" onclick="openInositolModal('47972060790958', 164900, 'Paquete x 2 (Más Vendido)')">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
        {% if section.settings.btn_text != blank %}
          <span>{{ section.settings.btn_text }}</span>
        {% endif %}
      </button>

      <!-- MICRO TRUST FOOTER -->
      {% if section.settings.trust_item_1 != blank or section.settings.trust_item_2 != blank or section.settings.trust_item_3 != blank %}
        <div class="ino-hero-badges-row">
          {% if section.settings.trust_item_1 != blank %}
            <div class="ino-hero-badge-pill">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
              <span>{{ section.settings.trust_item_1 }}</span>
            </div>
          {% endif %}
          {% if section.settings.trust_item_2 != blank %}
            <div class="ino-hero-badge-pill">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.trust_item_2 }}</span>
            </div>
          {% endif %}
          {% if section.settings.trust_item_3 != blank %}
            <div class="ino-hero-badge-pill">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
              <span>{{ section.settings.trust_item_3 }}</span>
            </div>
          {% endif %}
        </div>
      {% endif %}

    </div>

  </div>
</section>

{% schema %}
{
  "name": "2. Portada Hero",
  "settings": [
    {
      "type": "image_picker",
      "id": "hero_image",
      "label": "Imagen del Producto 3D"
    },
    {
      "type": "text",
      "id": "badge_left",
      "label": "Badge Flotante Izquierdo",
      "default": "Fórmula Pura 450g"
    },
    {
      "type": "text",
      "id": "badge_right",
      "label": "Badge Flotante Derecho",
      "default": "Pagas Solo al Recibir"
    },
    {
      "type": "text",
      "id": "rating_text",
      "label": "Texto Calificación",
      "default": "4.9/5 · Más de 6.700 clientes satisfechos"
    },
    {
      "type": "text",
      "id": "verified_tag",
      "label": "Tag Verificado",
      "default": "VERIFICADO"
    },
    {
      "type": "text",
      "id": "headline",
      "label": "Titular Principal (HTML permitido)",
      "default": "Regula tus hormonas, equilibra tu ciclo y <span class=\"ino-accent-purple\">activa tu metabolismo</span> de forma natural"
    },
    {
      "type": "textarea",
      "id": "subhead",
      "label": "Subtítulo Persuasivo",
      "default": "El suplemento funcional en polvo con Myo-Inositol puro, Biotina, Ácido Fólico y Vitamina B12. Especialmente diseñado para aliviar los síntomas de SOP, desinflamar el cuerpo y controlar los antojos."
    },
    {
      "type": "text",
      "id": "price_current",
      "label": "Precio Actual",
      "default": "$94.900"
    },
    {
      "type": "text",
      "id": "price_old",
      "label": "Precio Anterior",
      "default": "$118.000"
    },
    {
      "type": "text",
      "id": "save_badge",
      "label": "Badge Descuento",
      "default": "-20% AHORRO"
    },
    {
      "type": "text",
      "id": "trust_note_1",
      "label": "Nota Confianza 1",
      "default": "Envío 100% Gratis a Colombia"
    },
    {
      "type": "text",
      "id": "trust_note_2",
      "label": "Nota Confianza 2",
      "default": "Pagas en Efectivo en Casa"
    },
    {
      "type": "text",
      "id": "btn_text",
      "label": "Texto Botón Principal",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "text",
      "id": "trust_item_1",
      "label": "Badge Confianza 1",
      "default": "Registro Sanitario INVIMA"
    },
    {
      "type": "text",
      "id": "trust_item_2",
      "label": "Badge Confianza 2",
      "default": "Fórmula 100% Funcional"
    },
    {
      "type": "text",
      "id": "trust_item_3",
      "label": "Badge Confianza 3",
      "default": "Sin Azúcar Añadida"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-hero.liquid", "w", encoding="utf-8") as f:
        f.write(ino_hero)
    print("Updated ino-hero.liquid")

    # 2. INO-BENEFITS
    ino_benefits = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-benefits-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 4. BENEFICIOS CLÍNICOS Y METABÓLICOS -->
<section class="ino-benefits-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      {% if section.settings.badge != blank %}
        <span class="ino-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ino-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ino-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ino-benefits-grid">
      {% if section.settings.b1_title != blank or section.settings.b1_desc != blank %}
        <div class="ino-benefit-card">
          <div class="ino-benefit-header">
            <div class="ino-benefit-badge-num">1</div>
            {% if section.settings.b1_title != blank %}
              <h3 class="ino-benefit-title">{{ section.settings.b1_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b1_desc != blank %}
            <p class="ino-benefit-desc">{{ section.settings.b1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b2_title != blank or section.settings.b2_desc != blank %}
        <div class="ino-benefit-card">
          <div class="ino-benefit-header">
            <div class="ino-benefit-badge-num">2</div>
            {% if section.settings.b2_title != blank %}
              <h3 class="ino-benefit-title">{{ section.settings.b2_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b2_desc != blank %}
            <p class="ino-benefit-desc">{{ section.settings.b2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b3_title != blank or section.settings.b3_desc != blank %}
        <div class="ino-benefit-card">
          <div class="ino-benefit-header">
            <div class="ino-benefit-badge-num">3</div>
            {% if section.settings.b3_title != blank %}
              <h3 class="ino-benefit-title">{{ section.settings.b3_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b3_desc != blank %}
            <p class="ino-benefit-desc">{{ section.settings.b3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b4_title != blank or section.settings.b4_desc != blank %}
        <div class="ino-benefit-card">
          <div class="ino-benefit-header">
            <div class="ino-benefit-badge-num">4</div>
            {% if section.settings.b4_title != blank %}
              <h3 class="ino-benefit-title">{{ section.settings.b4_title }}</h3>
            {% endif %}
          </div>
          {% if section.settings.b4_desc != blank %}
            <p class="ino-benefit-desc">{{ section.settings.b4_desc }}</p>
          {% endif %}
        </div>
      {% endif %}
    </div>
  </div>
</section>

{% schema %}
{
  "name": "4. Beneficios Principales",
  "settings": [
    {
      "type": "text",
      "id": "badge",
      "label": "Etiqueta",
      "default": "TRANSFORMACIÓN INTEGRAL"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título",
      "default": "El equilibrio que tu cuerpo necesita por dentro y por fuera"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Subtítulo",
      "default": "Una fórmula científicamente diseñada para atacar la raíz del desbalance hormonal."
    },
    {
      "type": "text",
      "id": "b1_title",
      "label": "Título Beneficio 1",
      "default": "Equilibrio Hormonal & Ciclos Regulares"
    },
    {
      "type": "textarea",
      "id": "b1_desc",
      "label": "Detalle Beneficio 1",
      "default": "El Myo-Inositol restablece la comunicación hormonal ovárica, ayudando a normalizar periodos irregulares y reducir cólicos severos."
    },
    {
      "type": "text",
      "id": "b2_title",
      "label": "Título Beneficio 2",
      "default": "Control de Glucosa y Antojos de Dulce"
    },
    {
      "type": "textarea",
      "id": "b2_desc",
      "label": "Detalle Beneficio 2",
      "default": "Optimiza la sensibilidad a la insulina celular, frenando picos de ansiedad por carbohidratos y favoreciendo un metabolismo ágil."
    },
    {
      "type": "text",
      "id": "b3_title",
      "label": "Título Beneficio 3",
      "default": "Piel Sin Brotes & Cabello Más Fuerte"
    },
    {
      "type": "textarea",
      "id": "b3_desc",
      "label": "Detalle Beneficio 3",
      "default": "La sinergia de Biotina con B12 frena la caída capilar provocada por el estrés androgénico y calma el acné inflamatorio en mejillas y mentón."
    },
    {
      "type": "text",
      "id": "b4_title",
      "label": "Título Beneficio 4",
      "default": "Energía Estable & Menor Hinchazón"
    },
    {
      "type": "textarea",
      "id": "b4_desc",
      "label": "Detalle Beneficio 4",
      "default": "Desactiva la pesadez estomacal, combate la retención de líquidos matutina y despeja la niebla mental para un día lleno de serenidad."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-benefits.liquid", "w", encoding="utf-8") as f:
        f.write(ino_benefits)
    print("Updated ino-benefits.liquid")

    # 3. INO-INGREDIENTS
    ino_ing = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-ingredients-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 5. INGREDIENTES ACTIVOS CLINICAMENTE COMPROBADOS -->
<section class="ino-ingredients-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      {% if section.settings.badge != blank %}
        <span class="ino-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ino-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ino-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ino-ingredients-grid">
      {% if section.settings.ing1_title != blank %}
        <div class="ino-ing-card">
          <div class="ino-ing-img-wrap">
            {% if section.settings.ing1_image != blank %}
              <img src="{{ section.settings.ing1_image | image_url: width: 200 }}" alt="{{ section.settings.ing1_title }}" width="90" height="90" loading="lazy">
            {% else %}
              <img src="{{ 'inositol_ing_inositol.png' | asset_url }}" alt="Inositol Puro" width="90" height="90" loading="lazy">
            {% endif %}
          </div>
          <div class="ino-ing-content">
            <h4>{{ section.settings.ing1_title }}</h4>
            {% if section.settings.ing1_badge != blank %}
              <span class="ino-ing-role">{{ section.settings.ing1_badge }}</span>
            {% endif %}
            {% if section.settings.ing1_desc != blank %}
              <p>{{ section.settings.ing1_desc }}</p>
            {% endif %}
          </div>
        </div>
      {% endif %}

      {% if section.settings.ing2_title != blank %}
        <div class="ino-ing-card">
          <div class="ino-ing-img-wrap">
            {% if section.settings.ing2_image != blank %}
              <img src="{{ section.settings.ing2_image | image_url: width: 200 }}" alt="{{ section.settings.ing2_title }}" width="90" height="90" loading="lazy">
            {% else %}
              <img src="{{ 'inositol_ing_biotina.png' | asset_url }}" alt="Biotina Vitamina B7" width="90" height="90" loading="lazy">
            {% endif %}
          </div>
          <div class="ino-ing-content">
            <h4>{{ section.settings.ing2_title }}</h4>
            {% if section.settings.ing2_badge != blank %}
              <span class="ino-ing-role">{{ section.settings.ing2_badge }}</span>
            {% endif %}
            {% if section.settings.ing2_desc != blank %}
              <p>{{ section.settings.ing2_desc }}</p>
            {% endif %}
          </div>
        </div>
      {% endif %}

      {% if section.settings.ing3_title != blank %}
        <div class="ino-ing-card">
          <div class="ino-ing-img-wrap">
            {% if section.settings.ing3_image != blank %}
              <img src="{{ section.settings.ing3_image | image_url: width: 200 }}" alt="{{ section.settings.ing3_title }}" width="90" height="90" loading="lazy">
            {% else %}
              <img src="{{ 'inositol_ing_folico.png' | asset_url }}" alt="Ácido Fólico B9" width="90" height="90" loading="lazy">
            {% endif %}
          </div>
          <div class="ino-ing-content">
            <h4>{{ section.settings.ing3_title }}</h4>
            {% if section.settings.ing3_badge != blank %}
              <span class="ino-ing-role">{{ section.settings.ing3_badge }}</span>
            {% endif %}
            {% if section.settings.ing3_desc != blank %}
              <p>{{ section.settings.ing3_desc }}</p>
            {% endif %}
          </div>
        </div>
      {% endif %}

      {% if section.settings.ing4_title != blank %}
        <div class="ino-ing-card">
          <div class="ino-ing-img-wrap">
            {% if section.settings.ing4_image != blank %}
              <img src="{{ section.settings.ing4_image | image_url: width: 200 }}" alt="{{ section.settings.ing4_title }}" width="90" height="90" loading="lazy">
            {% else %}
              <img src="{{ 'inositol_ing_b12.png' | asset_url }}" alt="Vitamina B12" width="90" height="90" loading="lazy">
            {% endif %}
          </div>
          <div class="ino-ing-content">
            <h4>{{ section.settings.ing4_title }}</h4>
            {% if section.settings.ing4_badge != blank %}
              <span class="ino-ing-role">{{ section.settings.ing4_badge }}</span>
            {% endif %}
            {% if section.settings.ing4_desc != blank %}
              <p>{{ section.settings.ing4_desc }}</p>
            {% endif %}
          </div>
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
      "type": "text",
      "id": "ing1_title",
      "label": "Ingrediente 1 - Nombre",
      "default": "Myo-Inositol Puro"
    },
    {
      "type": "text",
      "id": "ing1_badge",
      "label": "Ingrediente 1 - Rol",
      "default": "Sensibilizador de Insulina & Ovulación"
    },
    {
      "type": "textarea",
      "id": "ing1_desc",
      "label": "Ingrediente 1 - Detalle",
      "default": "Mejora la respuesta a la glucosa en sangre, modula hormonas reproductivas y alivia los síntomas del Síndrome de Ovario Poliquístico (SOP)."
    },
    {
      "type": "image_picker",
      "id": "ing1_image",
      "label": "Ingrediente 1 - Imagen"
    },
    {
      "type": "text",
      "id": "ing2_title",
      "label": "Ingrediente 2 - Nombre",
      "default": "Biotina (Vitamina B7)"
    },
    {
      "type": "text",
      "id": "ing2_badge",
      "label": "Ingrediente 2 - Rol",
      "default": "Fuerza Capilar & Piel Luminosa"
    },
    {
      "type": "textarea",
      "id": "ing2_desc",
      "label": "Ingrediente 2 - Detalle",
      "default": "Nutre los folículos pilosos desde la raíz para frenar la caída del cabello, fortalecer uñas quebradizas y devolver tersura al cutis."
    },
    {
      "type": "image_picker",
      "id": "ing2_image",
      "label": "Ingrediente 2 - Imagen"
    },
    {
      "type": "text",
      "id": "ing3_title",
      "label": "Ingrediente 3 - Nombre",
      "default": "Ácido Fólico (Vitamina B9)"
    },
    {
      "type": "text",
      "id": "ing3_badge",
      "label": "Ingrediente 3 - Rol",
      "default": "Regeneración Celular & Ciclo"
    },
    {
      "type": "textarea",
      "id": "ing3_desc",
      "label": "Ingrediente 3 - Detalle",
      "default": "Fundamental para la síntesis de ADN, la maduración ovocitaria y la regularidad del ciclo menstrual femenino."
    },
    {
      "type": "image_picker",
      "id": "ing3_image",
      "label": "Ingrediente 3 - Imagen"
    },
    {
      "type": "text",
      "id": "ing4_title",
      "label": "Ingrediente 4 - Nombre",
      "default": "Vitamina B12"
    },
    {
      "type": "text",
      "id": "ing4_badge",
      "label": "Ingrediente 4 - Rol",
      "default": "Energía Celular & Mente Serena"
    },
    {
      "type": "textarea",
      "id": "ing4_desc",
      "label": "Ingrediente 4 - Detalle",
      "default": "Combate el cansancio crónico, protege las fibras nerviosas y participa en la producción de neurotransmisores del buen humor."
    },
    {
      "type": "image_picker",
      "id": "ing4_image",
      "label": "Ingrediente 4 - Imagen"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-ingredients.liquid", "w", encoding="utf-8") as f:
        f.write(ino_ing)
    print("Updated ino-ingredients.liquid")

    # 4. INO-PRICING
    ino_pricing = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-pricing-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 6. TABLA DE PAQUETES Y PRECIOS PROMOCIONALES -->
<section class="ino-pricing-section ino-inositol-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      {% if section.settings.badge != blank %}
        <span class="ino-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ino-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ino-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ino-bundles-grid">
      
      <!-- PAQUETE 1: 1 FRASCO -->
      {% if section.settings.p1_title != blank %}
        <div class="ino-bundle-card" onclick="openInositolModal('{{ section.settings.p1_variant | default: '47972060758190' }}', 94900, '{{ section.settings.p1_title | escape }}')">
          <div class="ino-bundle-top">
            <h3>{{ section.settings.p1_title }}</h3>
            {% if section.settings.p1_subtitle != blank %}
              <p class="ino-bundle-subtitle">{{ section.settings.p1_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p1_image != blank %}
            <img class="ino-bundle-img" src="{{ section.settings.p1_image | image_url: width: 300 }}" alt="{{ section.settings.p1_title }}" width="150" height="150" loading="lazy">
          {% else %}
            <img class="ino-bundle-img" src="{{ 'inositol_x1.png' | asset_url }}" alt="1 Frasco Inositol" width="150" height="150" loading="lazy">
          {% endif %}
          <div class="ino-bundle-pricing">
            {% if section.settings.p1_old_price != blank %}
              <span class="ino-b-old">{{ section.settings.p1_old_price }}</span>
            {% endif %}
            {% if section.settings.p1_price != blank %}
              <div class="ino-b-current">{{ section.settings.p1_price }} <small>COP</small></div>
            {% endif %}
            {% if section.settings.p1_save_tag != blank %}
              <span class="ino-b-tag green">{{ section.settings.p1_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="ino-bundle-perks">
            {% if section.settings.p1_perk1 != blank %}<li>✓ {{ section.settings.p1_perk1 }}</li>{% endif %}
            {% if section.settings.p1_perk2 != blank %}<li>✓ {{ section.settings.p1_perk2 }}</li>{% endif %}
            {% if section.settings.p1_perk3 != blank %}<li>✓ {{ section.settings.p1_perk3 }}</li>{% endif %}
            {% if section.settings.p1_perk4 != blank %}<li>✓ {{ section.settings.p1_perk4 }}</li>{% endif %}
          </ul>
          {% if section.settings.p1_btn_text != blank %}
            <button type="button" class="ino-bundle-btn secondary">{{ section.settings.p1_btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      {% if section.settings.p2_title != blank %}
        <div class="ino-bundle-card featured" onclick="openInositolModal('{{ section.settings.p2_variant | default: '47972060790958' }}', 164900, '{{ section.settings.p2_title | escape }}')">
          {% if section.settings.p2_ribbon != blank %}
            <div class="ino-bundle-ribbon">{{ section.settings.p2_ribbon }}</div>
          {% endif %}
          <div class="ino-bundle-top">
            <h3>{{ section.settings.p2_title }}</h3>
            {% if section.settings.p2_subtitle != blank %}
              <p class="ino-bundle-subtitle">{{ section.settings.p2_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p2_image != blank %}
            <img class="ino-bundle-img" src="{{ section.settings.p2_image | image_url: width: 300 }}" alt="{{ section.settings.p2_title }}" width="160" height="150" loading="lazy">
          {% else %}
            <img class="ino-bundle-img" src="{{ 'inositol_x2.png' | asset_url }}" alt="2 Frascos Inositol" width="160" height="150" loading="lazy">
          {% endif %}
          <div class="ino-bundle-pricing">
            {% if section.settings.p2_old_price != blank %}
              <span class="ino-b-old">{{ section.settings.p2_old_price }}</span>
            {% endif %}
            {% if section.settings.p2_price != blank %}
              <div class="ino-b-current">{{ section.settings.p2_price }} <small>COP</small></div>
            {% endif %}
            {% if section.settings.p2_unit_text != blank %}
              <span class="ino-b-unit">{{ section.settings.p2_unit_text }}</span>
            {% endif %}
            {% if section.settings.p2_save_tag != blank %}
              <span class="ino-b-tag gold">{{ section.settings.p2_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="ino-bundle-perks">
            {% if section.settings.p2_perk1 != blank %}<li>⭐ {{ section.settings.p2_perk1 }}</li>{% endif %}
            {% if section.settings.p2_perk2 != blank %}<li>✓ {{ section.settings.p2_perk2 }}</li>{% endif %}
            {% if section.settings.p2_perk3 != blank %}<li>✓ {{ section.settings.p2_perk3 }}</li>{% endif %}
            {% if section.settings.p2_perk4 != blank %}<li>✓ {{ section.settings.p2_perk4 }}</li>{% endif %}
          </ul>
          {% if section.settings.p2_btn_text != blank %}
            <button type="button" class="ino-bundle-btn primary">{{ section.settings.p2_btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      {% if section.settings.p3_title != blank %}
        <div class="ino-bundle-card" onclick="openInositolModal('{{ section.settings.p3_variant | default: '47972060823726' }}', 214900, '{{ section.settings.p3_title | escape }}')">
          {% if section.settings.p3_ribbon != blank %}
            <div class="ino-bundle-badge-top">{{ section.settings.p3_ribbon }}</div>
          {% endif %}
          <div class="ino-bundle-top">
            <h3>{{ section.settings.p3_title }}</h3>
            {% if section.settings.p3_subtitle != blank %}
              <p class="ino-bundle-subtitle">{{ section.settings.p3_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p3_image != blank %}
            <img class="ino-bundle-img" src="{{ section.settings.p3_image | image_url: width: 300 }}" alt="{{ section.settings.p3_title }}" width="170" height="150" loading="lazy">
          {% else %}
            <img class="ino-bundle-img" src="{{ 'inositol_x3.png' | asset_url }}" alt="3 Frascos Inositol" width="170" height="150" loading="lazy">
          {% endif %}
          <div class="ino-bundle-pricing">
            {% if section.settings.p3_old_price != blank %}
              <span class="ino-b-old">{{ section.settings.p3_old_price }}</span>
            {% endif %}
            {% if section.settings.p3_price != blank %}
              <div class="ino-b-current">{{ section.settings.p3_price }} <small>COP</small></div>
            {% endif %}
            {% if section.settings.p3_unit_text != blank %}
              <span class="ino-b-unit">{{ section.settings.p3_unit_text }}</span>
            {% endif %}
            {% if section.settings.p3_save_tag != blank %}
              <span class="ino-b-tag purple">{{ section.settings.p3_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="ino-bundle-perks">
            {% if section.settings.p3_perk1 != blank %}<li>✓ {{ section.settings.p3_perk1 }}</li>{% endif %}
            {% if section.settings.p3_perk2 != blank %}<li>✓ {{ section.settings.p3_perk2 }}</li>{% endif %}
            {% if section.settings.p3_perk3 != blank %}<li>✓ {{ section.settings.p3_perk3 }}</li>{% endif %}
            {% if section.settings.p3_perk4 != blank %}<li>✓ {{ section.settings.p3_perk4 }}</li>{% endif %}
          </ul>
          {% if section.settings.p3_btn_text != blank %}
            <button type="button" class="ino-bundle-btn secondary">{{ section.settings.p3_btn_text }}</button>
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
      "type": "header",
      "content": "Paquete 1 (1 Frasco)"
    },
    {
      "type": "text",
      "id": "p1_variant",
      "label": "ID Variante Paquete 1",
      "default": "47972060758190"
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
      "default": "$118.000"
    },
    {
      "type": "text",
      "id": "p1_price",
      "label": "Precio Actual P1",
      "default": "$94.900"
    },
    {
      "type": "text",
      "id": "p1_save_tag",
      "label": "Tag Ahorro P1",
      "default": "AHORRAS $23.100"
    },
    {
      "type": "text",
      "id": "p1_perk1",
      "label": "Beneficio 1 P1",
      "default": "1 Frasco de 450 gramos"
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
      "default": "47972060790958"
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
      "default": "$236.000"
    },
    {
      "type": "text",
      "id": "p2_price",
      "label": "Precio Actual P2",
      "default": "$164.900"
    },
    {
      "type": "text",
      "id": "p2_unit_text",
      "label": "Texto Precio Unitario P2",
      "default": "Solo $82.450 por frasco"
    },
    {
      "type": "text",
      "id": "p2_save_tag",
      "label": "Tag Ahorro P2",
      "default": "AHORRAS $71.100 · EL MÁS POPULAR"
    },
    {
      "type": "text",
      "id": "p2_perk1",
      "label": "Beneficio 1 P2",
      "default": "Tratamiento Completo 900 gramos"
    },
    {
      "type": "text",
      "id": "p2_perk2",
      "label": "Beneficio 2 P2",
      "default": "2 Frascos de 450 g"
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
      "default": "47972060823726"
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
      "default": "Renovación metabólica de 90 días"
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
      "default": "$354.000"
    },
    {
      "type": "text",
      "id": "p3_price",
      "label": "Precio Actual P3",
      "default": "$214.900"
    },
    {
      "type": "text",
      "id": "p3_unit_text",
      "label": "Texto Precio Unitario P3",
      "default": "Solo $71.633 por frasco"
    },
    {
      "type": "text",
      "id": "p3_save_tag",
      "label": "Tag Ahorro P3",
      "default": "AHORRO MASIVO DE $139.100"
    },
    {
      "type": "text",
      "id": "p3_perk1",
      "label": "Beneficio 1 P3",
      "default": "3 Frascos de 450 g (1.350 g total)"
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
    },
    {
      "type": "text",
      "id": "p3_perk4",
      "label": "Beneficio 4 P3"
    },
    {
      "type": "text",
      "id": "p3_btn_text",
      "label": "Texto Botón P3",
      "default": "ELEGIR ESTE PAQUETE"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-pricing.liquid", "w", encoding="utf-8") as f:
        f.write(ino_pricing)
    print("Updated ino-pricing.liquid")

    # 5. INO-COD-STEPS
    ino_steps = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-cod-steps-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="ino-cod-steps-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      {% if section.settings.badge != blank %}
        <span class="ino-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ino-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ino-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ino-steps-grid">
      {% if section.settings.step1_title != blank %}
        <div class="ino-step-card">
          <div class="ino-step-number">1</div>
          <h4>{{ section.settings.step1_title }}</h4>
          {% if section.settings.step1_desc != blank %}
            <p>{{ section.settings.step1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step2_title != blank %}
        <div class="ino-step-card">
          <div class="ino-step-number">2</div>
          <h4>{{ section.settings.step2_title }}</h4>
          {% if section.settings.step2_desc != blank %}
            <p>{{ section.settings.step2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step3_title != blank %}
        <div class="ino-step-card">
          <div class="ino-step-number">3</div>
          <h4>{{ section.settings.step3_title }}</h4>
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
      "type": "text",
      "id": "step1_title",
      "label": "Paso 1 - Título",
      "default": "Eliges tu Paquete"
    },
    {
      "type": "textarea",
      "id": "step1_desc",
      "label": "Paso 1 - Detalle",
      "default": "Selecciona la cantidad de frascos que deseas y haz clic en pedir contraentrega."
    },
    {
      "type": "text",
      "id": "step2_title",
      "label": "Paso 2 - Título",
      "default": "Ingresas tus Datos de Envío"
    },
    {
      "type": "textarea",
      "id": "step2_desc",
      "label": "Paso 2 - Detalle",
      "default": "Diligencias tu dirección, ciudad y celular en nuestro formulario rápido en 30 segundos."
    },
    {
      "type": "text",
      "id": "step3_title",
      "label": "Paso 3 - Título",
      "default": "Pagas en Efectivo al Recibir"
    },
    {
      "type": "textarea",
      "id": "step3_desc",
      "label": "Paso 3 - Detalle",
      "default": "El transportador (Servientrega, Coordinadora o Envía) te entrega en tu puerta y le pagas en efectivo."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-cod-steps.liquid", "w", encoding="utf-8") as f:
        f.write(ino_steps)
    print("Updated ino-cod-steps.liquid")

    # 6. INO-REVIEWS
    ino_reviews = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-reviews-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 9. OPINIONES DE CLIENTAS REALES -->
<section class="ino-reviews-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container">
    <div class="ino-section-header">
      {% if section.settings.badge != blank %}
        <span class="ino-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ino-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ino-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ino-reviews-grid">
      {% if section.settings.r1_author != blank or section.settings.r1_text != blank %}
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
          {% if section.settings.r1_text != blank %}
            <p class="ino-rev-text">"{{ section.settings.r1_text }}"</p>
          {% endif %}
          <div class="ino-rev-author">
            {% if section.settings.r1_author != blank %}
              <strong>{{ section.settings.r1_author }}</strong>
            {% endif %}
            {% if section.settings.r1_city != blank %}
              <span>{{ section.settings.r1_city }}</span>
            {% endif %}
          </div>
        </div>
      {% endif %}

      {% if section.settings.r2_author != blank or section.settings.r2_text != blank %}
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
          {% if section.settings.r2_text != blank %}
            <p class="ino-rev-text">"{{ section.settings.r2_text }}"</p>
          {% endif %}
          <div class="ino-rev-author">
            {% if section.settings.r2_author != blank %}
              <strong>{{ section.settings.r2_author }}</strong>
            {% endif %}
            {% if section.settings.r2_city != blank %}
              <span>{{ section.settings.r2_city }}</span>
            {% endif %}
          </div>
        </div>
      {% endif %}

      {% if section.settings.r3_author != blank or section.settings.r3_text != blank %}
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
          {% if section.settings.r3_text != blank %}
            <p class="ino-rev-text">"{{ section.settings.r3_text }}"</p>
          {% endif %}
          <div class="ino-rev-author">
            {% if section.settings.r3_author != blank %}
              <strong>{{ section.settings.r3_author }}</strong>
            {% endif %}
            {% if section.settings.r3_city != blank %}
              <span>{{ section.settings.r3_city }}</span>
            {% endif %}
          </div>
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
      "type": "text",
      "id": "r1_author",
      "label": "Autor 1",
      "default": "Valentina M."
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad 1",
      "default": "Medellín, Antioquia"
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Testimonio 1",
      "default": "Tengo SOP desde hace 4 años y mis periodos eran un caos. A las tres semanas de tomar este Inositol me bajó puntual y sin los dolores horribles de antes. Además se me quitaron las ganas desesperadas de comer dulce en las tardes."
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Autor 2",
      "default": "Daniela R."
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad 2",
      "default": "Bogotá D.C."
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Testimonio 2",
      "default": "La combinación con Biotina y B12 hace una diferencia enorme. Se me caía el pelo a mechones por el desbalance hormonal y ahora se siente tupido y brillante. Me encanta que no sabe feo y se disuelve rapidísimo."
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Autor 3",
      "default": "Lorena P."
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad 3",
      "default": "Cali, Valle"
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Testimonio 3",
      "default": "Súper recomendado. Me llegó a Cali en dos días y pagué en efectivo en mi puerta sin problemas. Me siento con mucha más energía y la mente despejada, ya no tengo esa pesadez después de comer."
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-reviews.liquid", "w", encoding="utf-8") as f:
        f.write(ino_reviews)
    print("Updated ino-reviews.liquid")

    # 7. INO-FAQ
    ino_faq = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .ino-faq-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 10. PREGUNTAS FRECUENTES (FAQ) -->
<section class="ino-faq-section ino-inositol-section" {{ section.shopify_attributes }}>
  <div class="ino-section-container small">
    <div class="ino-section-header">
      {% if section.settings.badge != blank %}
        <span class="ino-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="ino-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="ino-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="ino-faq-accordion">
      {% if section.settings.q1 != blank and section.settings.a1 != blank %}
        <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
          <div class="ino-faq-question">
            <span>{{ section.settings.q1 }}</span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
          </div>
          <div class="ino-faq-answer">
            <p>{{ section.settings.a1 }}</p>
          </div>
        </div>
      {% endif %}

      {% if section.settings.q2 != blank and section.settings.a2 != blank %}
        <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
          <div class="ino-faq-question">
            <span>{{ section.settings.q2 }}</span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
          </div>
          <div class="ino-faq-answer">
            <p>{{ section.settings.a2 }}</p>
          </div>
        </div>
      {% endif %}

      {% if section.settings.q3 != blank and section.settings.a3 != blank %}
        <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
          <div class="ino-faq-question">
            <span>{{ section.settings.q3 }}</span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
          </div>
          <div class="ino-faq-answer">
            <p>{{ section.settings.a3 }}</p>
          </div>
        </div>
      {% endif %}

      {% if section.settings.q4 != blank and section.settings.a4 != blank %}
        <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
          <div class="ino-faq-question">
            <span>{{ section.settings.q4 }}</span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
          </div>
          <div class="ino-faq-answer">
            <p>{{ section.settings.a4 }}</p>
          </div>
        </div>
      {% endif %}

      {% if section.settings.q5 != blank and section.settings.a5 != blank %}
        <div class="ino-faq-item" onclick="toggleInositolFaq(this)">
          <div class="ino-faq-question">
            <span>{{ section.settings.q5 }}</span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
          </div>
          <div class="ino-faq-answer">
            <p>{{ section.settings.a5 }}</p>
          </div>
        </div>
      {% endif %}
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
      "type": "text",
      "id": "q1",
      "label": "Pregunta 1",
      "default": "¿Cómo se debe tomar el Inositol y en qué momento?"
    },
    {
      "type": "textarea",
      "id": "a1",
      "label": "Respuesta 1",
      "default": "Disuelve 1 porción dosificada en un vaso con 200 ml de agua, jugo natural o infusión. Se recomienda tomarlo diariamente por la mañana con el desayuno o junto a una comida principal para maximizar la absorción y el control glucémico."
    },
    {
      "type": "text",
      "id": "q2",
      "label": "Pregunta 2",
      "default": "¿Sirve para el Síndrome de Ovario Poliquístico (SOP)?"
    },
    {
      "type": "textarea",
      "id": "a2",
      "label": "Respuesta 2",
      "default": "Sí, el Myo-Inositol es uno de los suplementos naturales más recomendados a nivel mundial para el SOP, ya que actúa sobre la resistencia a la insulina, promueve la regularidad en la ovulación y ayuda a equilibrar los niveles de andrógenos que causan acné y caída del cabello."
    },
    {
      "type": "text",
      "id": "q3",
      "label": "Pregunta 3",
      "default": "¿Tiene azúcar añadida o engorda?"
    },
    {
      "type": "textarea",
      "id": "a3",
      "label": "Respuesta 3",
      "default": "No contiene azúcar añadida ni calorías significativas. De hecho, al mejorar la respuesta insulínica de las células, ayuda a reducir los antojos descontrolados por carbohidratos refinados, facilitando el mantenimiento o pérdida de peso saludable."
    },
    {
      "type": "text",
      "id": "q4",
      "label": "Pregunta 4",
      "default": "¿Cómo funciona el envío y el pago contraentrega?"
    },
    {
      "type": "textarea",
      "id": "a4",
      "label": "Respuesta 4",
      "default": "El envío es 100% gratuito a cualquier ciudad o municipio de Colombia. Diligencias tu pedido en la página, te lo despachamos por Coordinadora, Servientrega o Envía en 24 a 48 horas, y pagas en efectivo únicamente cuando lo recibas en la puerta de tu casa."
    },
    {
      "type": "text",
      "id": "q5",
      "label": "Pregunta 5"
    },
    {
      "type": "textarea",
      "id": "a5",
      "label": "Respuesta 5"
    },
    {
      "type": "color",
      "id": "sec_bg",
      "label": "Color Fondo Sección"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/ino-faq.liquid", "w", encoding="utf-8") as f:
        f.write(ino_faq)
    print("Updated ino-faq.liquid")

create_ino_sections()

