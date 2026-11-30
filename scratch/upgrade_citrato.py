# Upgrades for Citrato de Magnesio sections
import re, json

def upgrade_cit_hero():
    content = """{%- style -%}
  {% if section.settings.hero_bg != blank %}
    #shopify-section-{{ section.id }} .cit-hero-section { background-color: {{ section.settings.hero_bg }} !important; }
  {% endif %}
  {% if section.settings.price_color != blank %}
    #shopify-section-{{ section.id }} .cit-price-current { color: {{ section.settings.price_color }} !important; }
  {% endif %}
  {% if section.settings.btn_bg != blank %}
    #shopify-section-{{ section.id }} .cit-btn-cta-master { background: {{ section.settings.btn_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="cit-hero-section cit-magnesio-section" {{ section.shopify_attributes }}>
  <div class="cit-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="cit-hero-visual">
      <div class="cit-visual-glow"></div>
      
      {% if section.settings.hero_badge_left != blank %}
        <div class="cit-badge-floating top-left">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
          <span>{{ section.settings.hero_badge_left }}</span>
        </div>
      {% endif %}

      {% if section.settings.hero_image != blank %}
        <img id="citHeroImg" class="cit-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Citrato de Magnesio Líquido New Life' }}" width="823" height="823" loading="eager">
      {% else %}
        <img id="citHeroImg" class="cit-main-product-img" src="{{ 'citrato_x1.png' | asset_url }}" alt="Citrato de Magnesio Líquido New Life" width="823" height="823" loading="eager">
      {% endif %}

      {% if section.settings.hero_badge_right != blank %}
        <div class="cit-badge-floating bottom-right">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          <span>{{ section.settings.hero_badge_right }}</span>
        </div>
      {% endif %}
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="cit-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      <div class="cit-rating-pill">
        <div class="cit-stars">★★★★★</div>
        {% if section.settings.rating_text != blank %}
          <span class="cit-rating-text">{{ section.settings.rating_text }}</span>
        {% endif %}
        {% if section.settings.verified_tag != blank %}
          <span class="cit-tag-verified">{{ section.settings.verified_tag }}</span>
        {% endif %}
      </div>

      <!-- TITULAR DE IMPACTO -->
      <h1 class="cit-hero-headline">
        {{ section.settings.headline_part1 }}
        {% if section.settings.headline_accent != blank %}
          <span class="cit-accent-emerald">{{ section.settings.headline_accent }}</span>
        {% endif %}
      </h1>

      <!-- SUBTITULAR / DESCRIPCIÓN -->
      {% if section.settings.subheadline != blank %}
        <p class="cit-hero-subheadline">
          {{ section.settings.subheadline }}
        </p>
      {% endif %}

      <!-- TARJETA DE OFERTA RÁPIDA -->
      <div class="cit-hero-price-box">
        <div class="cit-price-row">
          {% if section.settings.price_display != blank %}
            <span class="cit-price-current">{{ section.settings.price_display }}</span>
          {% endif %}
          <span class="cit-price-currency">COP</span>
          {% if section.settings.price_old != blank %}
            <span class="cit-price-old">{{ section.settings.price_old }}</span>
          {% endif %}
          {% if section.settings.discount_pill != blank %}
            <span class="cit-pill-discount">{{ section.settings.discount_pill }}</span>
          {% endif %}
        </div>

        <div class="cit-micro-trust">
          {% if section.settings.micro_trust_1 != blank %}
            <div class="cit-micro-item">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.micro_trust_1 }}</span>
            </div>
          {% endif %}
          {% if section.settings.micro_trust_2 != blank %}
            <div class="cit-micro-item">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
              <span>{{ section.settings.micro_trust_2 }}</span>
            </div>
          {% endif %}
        </div>

        {% if section.settings.btn_cta_text != blank %}
          <button type="button" class="cit-btn-cta-master" onclick="openCitratoModal('47991926554798', 84900, '1 Frasco (500 ml)')">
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
      "default": "Fórmula Líquida · 500ml"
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
      "default": "4.9/5 · Más de 18.400 clientes satisfechos"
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
      "default": "Duerme profundo, calma tus músculos y "
    },
    {
      "type": "text",
      "id": "headline_accent",
      "label": "Titular Acento",
      "default": "recupera tu vitalidad sin pastillas"
    },
    {
      "type": "textarea",
      "id": "subheadline",
      "label": "Subtítulo Persuasivo",
      "default": "Tratamiento líquido con Citrato de Magnesio puro de alta absorción celular, infundido con Manzanilla y Menta fresca. Elimina calambres nocturnos, reduce el estrés diario y promueve una digestión suave."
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
      "default": "#06130D"
    },
    {
      "type": "color",
      "id": "price_color",
      "label": "Color Precio",
      "default": "#34D399"
    },
    {
      "type": "color",
      "id": "btn_bg",
      "label": "Color Botón CTA",
      "default": "#10B981"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cit-hero.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cit-hero.liquid")

upgrade_cit_hero()

def upgrade_cit_benefits():
    content = """<!-- 4. BENEFICIOS Y CIENCIA NEUROMUSCULAR -->
<section class="cit-benefits-section cit-magnesio-section" id="beneficios" {{ section.shopify_attributes }}>
  <div class="cit-section-container">
    
    <div class="cit-section-header">
      {% if section.settings.badge != blank %}
        <span class="cit-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cit-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cit-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cit-benefits-grid">
      {% if section.settings.b1_title != blank %}
        <div class="cit-benefit-card">
          <div class="cit-b-icon emerald">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
          </div>
          <h3>{{ section.settings.b1_title }}</h3>
          {% if section.settings.b1_desc != blank %}
            <p>{{ section.settings.b1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b2_title != blank %}
        <div class="cit-benefit-card">
          <div class="cit-b-icon mint">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          </div>
          <h3>{{ section.settings.b2_title }}</h3>
          {% if section.settings.b2_desc != blank %}
            <p>{{ section.settings.b2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b3_title != blank %}
        <div class="cit-benefit-card">
          <div class="cit-b-icon amber">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v8M8 12h8"></path></svg>
          </div>
          <h3>{{ section.settings.b3_title }}</h3>
          {% if section.settings.b3_desc != blank %}
            <p>{{ section.settings.b3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.b4_title != blank %}
        <div class="cit-benefit-card">
          <div class="cit-b-icon gold">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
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
      "label": "Badge de Sección",
      "default": "BENEFICIOS COMPROBADOS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título de Sección",
      "default": "¿Por qué el Citrato de Magnesio transforma tu descanso y tu día?"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "El 80% de los adultos sufren deficiencia de magnesio sin saberlo, manifestando insomnio, calambres, fatiga y estrés crónico."
    },
    {
      "type": "header",
      "content": "Beneficio 1"
    },
    {
      "type": "text",
      "id": "b1_title",
      "label": "Título Beneficio 1",
      "default": "Sueño Profundo y Reparador"
    },
    {
      "type": "textarea",
      "id": "b1_desc",
      "label": "Descripción Beneficio 1",
      "default": "Regula la producción de melatonina y relaja los receptores cerebrales de GABA, acabando con el insomnio y los despertares a medianoche."
    },
    {
      "type": "header",
      "content": "Beneficio 2"
    },
    {
      "type": "text",
      "id": "b2_title",
      "label": "Título Beneficio 2",
      "default": "Alivio de Calambres y Rigidez"
    },
    {
      "type": "textarea",
      "id": "b2_desc",
      "label": "Descripción Beneficio 2",
      "default": "Desactiva la contracción constante de las fibras musculares en piernas, pantorrillas, cuello y espalda, devolviendo movilidad y soltura."
    },
    {
      "type": "header",
      "content": "Beneficio 3"
    },
    {
      "type": "text",
      "id": "b3_title",
      "label": "Título Beneficio 3",
      "default": "Control de Ansiedad y Tensión"
    },
    {
      "type": "textarea",
      "id": "b3_desc",
      "label": "Descripción Beneficio 3",
      "default": "Disminuye los niveles de cortisol (hormona del estrés) y calma la taquicardia o inquietud provocada por el agotamiento diario."
    },
    {
      "type": "header",
      "content": "Beneficio 4"
    },
    {
      "type": "text",
      "id": "b4_title",
      "label": "Título Beneficio 4",
      "default": "Tránsito Intestinal Suave y Ligero"
    },
    {
      "type": "textarea",
      "id": "b4_desc",
      "label": "Descripción Beneficio 4",
      "default": "A diferencia de cápsulas pesadas, el citrato de magnesio líquido lubrica el colon y promueve evacuaciones naturales sin causar cólicos ni irritación."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cit-benefits.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cit-benefits.liquid")

upgrade_cit_benefits()

def upgrade_cit_ingredients():
    content = """<!-- 5. INGREDIENTES ACTIVOS Y FÓRMULA -->
<section class="cit-ingredients-section cit-magnesio-section" id="ingredientes" {{ section.shopify_attributes }}>
  <div class="cit-section-container">
    
    <div class="cit-section-header">
      {% if section.settings.badge != blank %}
        <span class="cit-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cit-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cit-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cit-ing-grid">
      {% if section.settings.ing1_title != blank %}
        <div class="cit-ing-card">
          {% if section.settings.ing1_image != blank %}
            <img class="cit-ing-icon-img" src="{{ section.settings.ing1_image | image_url: width: 150 }}" alt="{{ section.settings.ing1_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cit-ing-icon-img" src="{{ 'citrato_ing_magnesio.png' | asset_url }}" alt="Citrato de Magnesio" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing1_badge != blank %}
            <div class="cit-ing-badge">{{ section.settings.ing1_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing1_title }}</h3>
          {% if section.settings.ing1_desc != blank %}
            <p>{{ section.settings.ing1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing2_title != blank %}
        <div class="cit-ing-card">
          {% if section.settings.ing2_image != blank %}
            <img class="cit-ing-icon-img" src="{{ section.settings.ing2_image | image_url: width: 150 }}" alt="{{ section.settings.ing2_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cit-ing-icon-img" src="{{ 'citrato_ing_manzanilla.png' | asset_url }}" alt="Manzanilla" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing2_badge != blank %}
            <div class="cit-ing-badge">{{ section.settings.ing2_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing2_title }}</h3>
          {% if section.settings.ing2_desc != blank %}
            <p>{{ section.settings.ing2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing3_title != blank %}
        <div class="cit-ing-card">
          {% if section.settings.ing3_image != blank %}
            <img class="cit-ing-icon-img" src="{{ section.settings.ing3_image | image_url: width: 150 }}" alt="{{ section.settings.ing3_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cit-ing-icon-img" src="{{ 'citrato_ing_menta.png' | asset_url }}" alt="Menta" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing3_badge != blank %}
            <div class="cit-ing-badge">{{ section.settings.ing3_badge }}</div>
          {% endif %}
          <h3>{{ section.settings.ing3_title }}</h3>
          {% if section.settings.ing3_desc != blank %}
            <p>{{ section.settings.ing3_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.ing4_title != blank %}
        <div class="cit-ing-card">
          {% if section.settings.ing4_image != blank %}
            <img class="cit-ing-icon-img" src="{{ section.settings.ing4_image | image_url: width: 150 }}" alt="{{ section.settings.ing4_title }}" width="74" height="74" loading="lazy">
          {% else %}
            <img class="cit-ing-icon-img" src="{{ 'citrato_ing_vitaminas.png' | asset_url }}" alt="Complejo Vitamínico" width="74" height="74" loading="lazy">
          {% endif %}
          {% if section.settings.ing4_badge != blank %}
            <div class="cit-ing-badge">{{ section.settings.ing4_badge }}</div>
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
      <div class="cit-usage-banner">
        <div class="cit-usage-card">
          {% if section.settings.usage_badge != blank %}
            <span class="cit-section-badge">{{ section.settings.usage_badge }}</span>
          {% endif %}
          <h3>{{ section.settings.usage_title }}</h3>
          <ul class="cit-usage-list">
            {% if section.settings.usage_1 != blank %}
              <li><strong>Dosis:</strong> {{ section.settings.usage_1 }}</li>
            {% endif %}
            {% if section.settings.usage_2 != blank %}
              <li><strong>Momento ideal:</strong> {{ section.settings.usage_2 }}</li>
            {% endif %}
            {% if section.settings.usage_3 != blank %}
              <li><strong>Preparación:</strong> {{ section.settings.usage_3 }}</li>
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
      "default": "FÓRMULA SINÉRGICA BOTÁNICA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Sección",
      "default": "Los 4 Pilares de Alta Pureza y Máxima Absorción"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Combinamos la forma más biodisponible de magnesio orgánico con extractos naturales calmantes para potenciar el efecto sin generar pesadez estomacal."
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
      "default": "400 mg / Porción"
    },
    {
      "type": "text",
      "id": "ing1_title",
      "label": "Título Ingrediente 1",
      "default": "Citrato de Magnesio"
    },
    {
      "type": "textarea",
      "id": "ing1_desc",
      "label": "Descripción Ingrediente 1",
      "default": "La sal de magnesio orgánico con mayor tasa de absorción celular. Relaja las fibras musculares, regula el ritmo cardíaco y promueve el descanso."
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
      "default": "Apigenina Natural"
    },
    {
      "type": "text",
      "id": "ing2_title",
      "label": "Título Ingrediente 2",
      "default": "Manzanilla"
    },
    {
      "type": "textarea",
      "id": "ing2_desc",
      "label": "Descripción Ingrediente 2",
      "default": "Planta medicinal con efecto ansiolítico suave que calma la mente hiperactiva, disminuye la irritabilidad y prepara el cuerpo para un sueño reparador."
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
      "default": "Frescura Digestiva"
    },
    {
      "type": "text",
      "id": "ing3_title",
      "label": "Título Ingrediente 3",
      "default": "Menta"
    },
    {
      "type": "textarea",
      "id": "ing3_desc",
      "label": "Descripción Ingrediente 3",
      "default": "Descongestiona el tracto digestivo, previene gases y pesadez nocturna, aportando una agradable sensación de frescura y relajación estomacal."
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
      "default": "Vitamina C + Complejo B"
    },
    {
      "type": "text",
      "id": "ing4_title",
      "label": "Título Ingrediente 4",
      "default": "Complejo Vitamínico"
    },
    {
      "type": "textarea",
      "id": "ing4_desc",
      "label": "Descripción Ingrediente 4",
      "default": "Co-factores indispensables para fijar el magnesio en las neuronas y optimizar la síntesis de energía celular (ATP) durante el día."
    },
    {
      "type": "header",
      "content": "Modo de Uso"
    },
    {
      "type": "text",
      "id": "usage_badge",
      "label": "Badge Modo de Uso",
      "default": "RUTINA NOCTURNA FÁCIL"
    },
    {
      "type": "text",
      "id": "usage_title",
      "label": "Título Modo de Uso",
      "default": "¿Cómo se toma el Citrato de Magnesio?"
    },
    {
      "type": "text",
      "id": "usage_1",
      "label": "Punto 1 Dosis",
      "default": "Toma 1 porción diaria (20 ml) con la tapa dosificadora incluida."
    },
    {
      "type": "text",
      "id": "usage_2",
      "label": "Punto 2 Momento",
      "default": "En la tarde o noche, 30 a 45 minutos antes de dormir para inducir el descanso."
    },
    {
      "type": "text",
      "id": "usage_3",
      "label": "Punto 3 Preparación",
      "default": "Puedes tomarlo directo o diluirlo en medio vaso de agua o infusión tibia."
    },
    {
      "type": "text",
      "id": "usage_4",
      "label": "Punto 4 Rendimiento",
      "default": "Cada frasco rinde 25 porciones completas de 400 mg de magnesio puro."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cit-ingredients.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cit-ingredients.liquid")

def upgrade_cit_pricing():
    content = """<!-- 6. TABLA DE PAQUETES Y PRECIOS PROMOCIONALES -->
<section class="cit-pricing-section cit-magnesio-section" id="ofertas" {{ section.shopify_attributes }}>
  <div class="cit-section-container">
    <div class="cit-section-header">
      {% if section.settings.badge != blank %}
        <span class="cit-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cit-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cit-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cit-bundles-grid">
      
      <!-- PAQUETE 1: 1 FRASCO -->
      {% if section.settings.p1_title != blank %}
        <div class="cit-bundle-card" onclick="openCitratoModal('{{ section.settings.p1_variant }}', 84900, '1 Frasco (500 ml)')">
          <div class="cit-bundle-top">
            <h3>{{ section.settings.p1_title }}</h3>
            {% if section.settings.p1_subtitle != blank %}
              <p class="cit-bundle-subtitle">{{ section.settings.p1_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p1_image != blank %}
            <img class="cit-bundle-img" src="{{ section.settings.p1_image | image_url: width: 300 }}" alt="{{ section.settings.p1_title }}" width="130" height="150" loading="lazy">
          {% else %}
            <img class="cit-bundle-img" src="{{ 'citrato_x1.png' | asset_url }}" alt="1 Frasco Citrato de Magnesio" width="130" height="150" loading="lazy">
          {% endif %}
          <div class="cit-bundle-pricing">
            {% if section.settings.p1_old_price != blank %}
              <span class="cit-b-old">{{ section.settings.p1_old_price }}</span>
            {% endif %}
            <div class="cit-b-current">{{ section.settings.p1_price }} <small>COP</small></div>
            {% if section.settings.p1_save_tag != blank %}
              <span class="cit-b-tag green">{{ section.settings.p1_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="cit-bundle-perks">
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
            <button type="button" class="cit-bundle-btn secondary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 2: 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      {% if section.settings.p2_title != blank %}
        <div class="cit-bundle-card featured" onclick="openCitratoModal('{{ section.settings.p2_variant }}', 144900, 'Paquete x 2 (Más Vendido)')">
          {% if section.settings.p2_badge_top != blank %}
            <div class="cit-bundle-ribbon">{{ section.settings.p2_badge_top }}</div>
          {% endif %}
          <div class="cit-bundle-top">
            <h3>{{ section.settings.p2_title }}</h3>
            {% if section.settings.p2_subtitle != blank %}
              <p class="cit-bundle-subtitle">{{ section.settings.p2_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p2_image != blank %}
            <img class="cit-bundle-img" src="{{ section.settings.p2_image | image_url: width: 300 }}" alt="{{ section.settings.p2_title }}" width="150" height="150" loading="lazy">
          {% else %}
            <img class="cit-bundle-img" src="{{ 'citrato_x2.png' | asset_url }}" alt="2 Frascos Citrato de Magnesio" width="150" height="150" loading="lazy">
          {% endif %}
          <div class="cit-bundle-pricing">
            {% if section.settings.p2_old_price != blank %}
              <span class="cit-b-old">{{ section.settings.p2_old_price }}</span>
            {% endif %}
            <div class="cit-b-current">{{ section.settings.p2_price }} <small>COP</small></div>
            {% if section.settings.p2_unit_text != blank %}
              <span class="cit-b-unit">{{ section.settings.p2_unit_text }}</span>
            {% endif %}
            {% if section.settings.p2_save_tag != blank %}
              <span class="cit-b-tag gold">{{ section.settings.p2_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="cit-bundle-perks">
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
            <button type="button" class="cit-bundle-btn primary">{{ section.settings.btn_text }}</button>
          {% endif %}
        </div>
      {% endif %}

      <!-- PAQUETE 3: 3 FRASCOS (MÁXIMO AHORRO) -->
      {% if section.settings.p3_title != blank %}
        <div class="cit-bundle-card" onclick="openCitratoModal('{{ section.settings.p3_variant }}', 184900, 'Paquete x 3 (Mayor Ahorro)')">
          {% if section.settings.p3_badge_top != blank %}
            <div class="cit-bundle-badge-top">{{ section.settings.p3_badge_top }}</div>
          {% endif %}
          <div class="cit-bundle-top">
            <h3>{{ section.settings.p3_title }}</h3>
            {% if section.settings.p3_subtitle != blank %}
              <p class="cit-bundle-subtitle">{{ section.settings.p3_subtitle }}</p>
            {% endif %}
          </div>
          {% if section.settings.p3_image != blank %}
            <img class="cit-bundle-img" src="{{ section.settings.p3_image | image_url: width: 300 }}" alt="{{ section.settings.p3_title }}" width="165" height="150" loading="lazy">
          {% else %}
            <img class="cit-bundle-img" src="{{ 'citrato_x3.png' | asset_url }}" alt="3 Frascos Citrato de Magnesio" width="165" height="150" loading="lazy">
          {% endif %}
          <div class="cit-bundle-pricing">
            {% if section.settings.p3_old_price != blank %}
              <span class="cit-b-old">{{ section.settings.p3_old_price }}</span>
            {% endif %}
            <div class="cit-b-current">{{ section.settings.p3_price }} <small>COP</small></div>
            {% if section.settings.p3_unit_text != blank %}
              <span class="cit-b-unit">{{ section.settings.p3_unit_text }}</span>
            {% endif %}
            {% if section.settings.p3_save_tag != blank %}
              <span class="cit-b-tag emerald">{{ section.settings.p3_save_tag }}</span>
            {% endif %}
          </div>
          <ul class="cit-bundle-perks">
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
            <button type="button" class="cit-bundle-btn secondary">{{ section.settings.btn_text }}</button>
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
      "default": "Elige tu Paquete de Citrato de Magnesio"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Envío 100% gratis a cualquier ciudad o municipio de Colombia. Pagas en efectivo al mensajero únicamente cuando lo recibas en tus manos."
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
      "default": "47991926554798"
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
      "default": "Tratamiento inicial de 25 días"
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
      "default": "1 Frasco de 500 ml (400 mg magnesio/toma)"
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
      "default": "47991926522030"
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
      "default": "Tratamiento continuo de 50 días"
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
      "default": "Tratamiento Completo 1.000 ml"
    },
    {
      "type": "text",
      "id": "p2_perk2",
      "label": "Beneficio 2 P2",
      "default": "2 Frascos de 500 ml (50 tomas)"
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
      "default": "47991926489262"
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
      "default": "Renovación neuromuscular de 75 días"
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
      "default": "3 Frascos de 500 ml (1.500 ml total)"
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
    with open("shopify-theme/sections/cit-pricing.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cit-pricing.liquid")

def upgrade_cit_cod_steps():
    content = """<!-- 7. CÓMO FUNCIONA EL PAGO CONTRAENTREGA -->
<section class="cit-steps-section cit-magnesio-section" {{ section.shopify_attributes }}>
  <div class="cit-section-container">
    <div class="cit-section-header">
      {% if section.settings.badge != blank %}
        <span class="cit-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cit-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cit-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cit-steps-grid">
      {% if section.settings.step1_title != blank %}
        <div class="cit-step-card">
          <div class="cit-step-num">1</div>
          <h3>{{ section.settings.step1_title }}</h3>
          {% if section.settings.step1_desc != blank %}
            <p>{{ section.settings.step1_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step2_title != blank %}
        <div class="cit-step-card">
          <div class="cit-step-num">2</div>
          <h3>{{ section.settings.step2_title }}</h3>
          {% if section.settings.step2_desc != blank %}
            <p>{{ section.settings.step2_desc }}</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.step3_title != blank %}
        <div class="cit-step-card">
          <div class="cit-step-num">3</div>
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
      "default": "El mensajero llega a tu dirección, recibes tu Citrato de Magnesio original y pagas el valor exacto en efectivo."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cit-cod-steps.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cit-cod-steps.liquid")

def upgrade_cit_reviews():
    content = """<!-- 9. OPINIONES DE CLIENTES REALES -->
<section class="cit-reviews-section cit-magnesio-section" id="testimonios" {{ section.shopify_attributes }}>
  <div class="cit-section-container">
    <div class="cit-section-header">
      {% if section.settings.badge != blank %}
        <span class="cit-section-badge">{{ section.settings.badge }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2 class="cit-section-title">{{ section.settings.title }}</h2>
      {% endif %}
      {% if section.settings.lead != blank %}
        <p class="cit-section-lead">{{ section.settings.lead }}</p>
      {% endif %}
    </div>

    <div class="cit-reviews-grid">
      {% if section.settings.r1_author != blank %}
        <div class="cit-review-card">
          <div class="cit-rev-top">
            {% if section.settings.r1_initials != blank %}
              <div class="cit-rev-avatar">{{ section.settings.r1_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r1_author }}</h4>
              {% if section.settings.r1_city != blank %}
                <span class="cit-rev-city">{{ section.settings.r1_city }}</span>
              {% endif %}
            </div>
            <span class="cit-verified-badge">✓ Verificado</span>
          </div>
          <div class="cit-rev-stars">★★★★★</div>
          {% if section.settings.r1_text != blank %}
            <p class="cit-rev-text">"{{ section.settings.r1_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r2_author != blank %}
        <div class="cit-review-card">
          <div class="cit-rev-top">
            {% if section.settings.r2_initials != blank %}
              <div class="cit-rev-avatar">{{ section.settings.r2_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r2_author }}</h4>
              {% if section.settings.r2_city != blank %}
                <span class="cit-rev-city">{{ section.settings.r2_city }}</span>
              {% endif %}
            </div>
            <span class="cit-verified-badge">✓ Verificado</span>
          </div>
          <div class="cit-rev-stars">★★★★★</div>
          {% if section.settings.r2_text != blank %}
            <p class="cit-rev-text">"{{ section.settings.r2_text }}"</p>
          {% endif %}
        </div>
      {% endif %}

      {% if section.settings.r3_author != blank %}
        <div class="cit-review-card">
          <div class="cit-rev-top">
            {% if section.settings.r3_initials != blank %}
              <div class="cit-rev-avatar">{{ section.settings.r3_initials }}</div>
            {% endif %}
            <div>
              <h4>{{ section.settings.r3_author }}</h4>
              {% if section.settings.r3_city != blank %}
                <span class="cit-rev-city">{{ section.settings.r3_city }}</span>
              {% endif %}
            </div>
            <span class="cit-verified-badge">✓ Verificado</span>
          </div>
          <div class="cit-rev-stars">★★★★★</div>
          {% if section.settings.r3_text != blank %}
            <p class="cit-rev-text">"{{ section.settings.r3_text }}"</p>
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
      "default": "Lo Que Dicen Quienes Ya Recuperaron su Descanso"
    },
    {
      "type": "textarea",
      "id": "lead",
      "label": "Texto Introductorio",
      "default": "Más de 18.400 colombianos han transformado sus noches y su energía muscular con nuestra fórmula líquida."
    },
    {
      "type": "header",
      "content": "Reseña 1"
    },
    {
      "type": "text",
      "id": "r1_initials",
      "label": "Iniciales Reseña 1",
      "default": "LM"
    },
    {
      "type": "text",
      "id": "r1_author",
      "label": "Nombre Autor 1",
      "default": "Liliana María Ospina"
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad Autor 1",
      "default": "Medellín, Antioquia"
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Testimonio 1",
      "default": "Llevaba meses despertándome a las 3 a.m. con taquicardia y calambres horribles en las pantorrillas. Desde la primera semana tomando este citrato de magnesio líquido en la noche duermo de corrido hasta las 6 a.m. y me levanto con energía renovada."
    },
    {
      "type": "header",
      "content": "Reseña 2"
    },
    {
      "type": "text",
      "id": "r2_initials",
      "label": "Iniciales Reseña 2",
      "default": "CR"
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Nombre Autor 2",
      "default": "Carlos Rodrigo Vega"
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad Autor 2",
      "default": "Bogotá D.C."
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Testimonio 2",
      "default": "Sufro de mucha tensión en el cuello y la espalda por trabajar sentado frente al computador. Este magnesio con menta y manzanilla me relajó los hombros increíblemente y tiene un sabor delicioso a naranja, nada empalagoso. El envío contraentrega fue impecable."
    },
    {
      "type": "header",
      "content": "Reseña 3"
    },
    {
      "type": "text",
      "id": "r3_initials",
      "label": "Iniciales Reseña 3",
      "default": "AP"
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Nombre Autor 3",
      "default": "Adriana Patricia Gómez"
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad Autor 3",
      "default": "Cali, Valle del Cauca"
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Testimonio 3",
      "default": "Pedí el paquete x 2 frascos. A diferencia de las pastillas que me caían pésimo al estómago, este líquido es muy suave y me ayudó muchísimo con la digestión lenta además de quitarme la ansiedad nocturna. 100% recomendado."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cit-reviews.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cit-reviews.liquid")

upgrade_cit_ingredients()
upgrade_cit_pricing()
upgrade_cit_cod_steps()
upgrade_cit_reviews()
