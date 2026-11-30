import os

def upgrade_cnx():
    # 1. CNX-HERO
    cnx_hero = """<!-- 2. HERO PRINCIPAL DE ALTA CONVERSIÓN -->
<section class="cnx-hero-section" {{ section.shopify_attributes }}>
  <div class="cnx-hero-grid">
    
    <!-- COLUMNA VISUAL DEL PRODUCTO -->
    <div class="cnx-hero-visual">
      <div class="cnx-visual-glow"></div>
      
      <div class="cnx-visual-img-container">
        {% if section.settings.badge_left != blank %}
          <div class="cnx-badge-floating top-left">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
            <span>{{ section.settings.badge_left }}</span>
          </div>
        {% endif %}

        {% if section.settings.hero_image != blank %}
          <img id="cnxHeroImg" class="cnx-main-product-img" src="{{ section.settings.hero_image | image_url: width: 900 }}" alt="{{ section.settings.hero_image.alt | default: 'Cannabix Crema Tópica World TV' }}" width="600" height="600" loading="eager">
        {% else %}
          <img id="cnxHeroImg" class="cnx-main-product-img" src="{{ 'cannabix_x2.png' | asset_url }}" alt="Cannabix Crema Tópica World TV" width="600" height="600" loading="eager">
        {% endif %}

        {% if section.settings.badge_right != blank %}
          <div class="cnx-badge-floating bottom-right">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
            <span>{{ section.settings.badge_right }}</span>
          </div>
        {% endif %}
      </div>

      <!-- SELECTOR RÁPIDO DE KITS EN EL HERO -->
      <div class="cnx-hero-pack-switcher">
        <button type="button" class="cnx-switcher-btn" data-pack-id="47994652721326" data-price="77231" data-old-price="85000" data-save="9%" data-name="1 Crema (100g)" onclick="setCannabixHeroPack(this)">
          <strong>1 Unidad</strong>
          <span>100g Individual</span>
        </button>
        <button type="button" class="cnx-switcher-btn active" data-pack-id="47994652688558" data-price="134900" data-old-price="170000" data-save="21%" data-name="Dúo Alivio (2 Cremas - 200g)" onclick="setCannabixHeroPack(this)">
          <span class="cnx-switcher-tag">MÁS POPULAR</span>
          <strong>2 Unidades</strong>
          <span>Dúo Alivio</span>
        </button>
        <button type="button" class="cnx-switcher-btn" data-pack-id="47994652655790" data-price="179900" data-old-price="255000" data-save="29%" data-name="Tratamiento Pro (3 Cremas - 300g)" onclick="setCannabixHeroPack(this)">
          <span class="cnx-switcher-tag" style="background:#059669;">MÁX AHORRO</span>
          <strong>3 Unidades</strong>
          <span>Tratamiento Pro</span>
        </button>
      </div>
    </div>

    <!-- COLUMNA COPY PERSUASIVO -->
    <div class="cnx-hero-copy">
      
      <!-- SOCIAL PROOF RATING -->
      {% if section.settings.rating_text != blank or section.settings.verified_tag != blank %}
        <div class="cnx-rating-pill">
          <div class="cnx-stars">★★★★★</div>
          {% if section.settings.rating_text != blank %}
            <span class="cnx-rating-text">{{ section.settings.rating_text }}</span>
          {% endif %}
          {% if section.settings.verified_tag != blank %}
            <span class="cnx-tag-verified">{{ section.settings.verified_tag }}</span>
          {% endif %}
        </div>
      {% endif %}

      <!-- TITULAR DE IMPACTO -->
      {% if section.settings.headline != blank %}
        <h1 class="cnx-hero-headline">
          {{ section.settings.headline }}
        </h1>
      {% endif %}

      {% if section.settings.subhead != blank %}
        <p class="cnx-hero-subhead">
          {{ section.settings.subhead }}
        </p>
      {% endif %}

      <!-- CAJA DE PRECIOS DINÁMICA -->
      {% if section.settings.hero_price != blank %}
        <div class="cnx-hero-price-box">
          <div class="cnx-price-row">
            <span class="cnx-price-current" id="cnxHeroPrice">{{ section.settings.hero_price }}</span>
            {% if section.settings.hero_old_price != blank %}
              <span class="cnx-price-old" id="cnxHeroOldPrice">{{ section.settings.hero_old_price }}</span>
            {% endif %}
            {% if section.settings.hero_save_tag != blank %}
              <span class="cnx-price-save-badge" id="cnxHeroSaveTag">{{ section.settings.hero_save_tag }}</span>
            {% endif %}
          </div>

          {% if section.settings.shipping_note != blank %}
            <div class="cnx-price-shipping-note">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.shipping_note }}</span>
            </div>
          {% endif %}
        </div>
      {% endif %}

      <!-- BOTÓN MAESTRO DE ACCIÓN -->
      <button type="button" class="cnx-btn-cta-master" onclick="openCannabixModal(cnxActivePackId, cnxActivePrice, cnxActivePackName)">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
        {% if section.settings.btn_text != blank %}
          <span>{{ section.settings.btn_text }}</span>
        {% endif %}
      </button>

      <!-- TRUST HIGHLIGHTS -->
      {% if section.settings.trust_1 != blank or section.settings.trust_2 != blank or section.settings.trust_3 != blank or section.settings.trust_4 != blank %}
        <div class="cnx-trust-grid">
          {% if section.settings.trust_1 != blank %}
            <div class="cnx-trust-item">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
              <span>{{ section.settings.trust_1 }}</span>
            </div>
          {% endif %}
          {% if section.settings.trust_2 != blank %}
            <div class="cnx-trust-item">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.trust_2 }}</span>
            </div>
          {% endif %}
          {% if section.settings.trust_3 != blank %}
            <div class="cnx-trust-item">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
              <span>{{ section.settings.trust_3 }}</span>
            </div>
          {% endif %}
          {% if section.settings.trust_4 != blank %}
            <div class="cnx-trust-item">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
              <span>{{ section.settings.trust_4 }}</span>
            </div>
          {% endif %}
        </div>
      {% endif %}

    </div>

  </div>
</section>

{% schema %}
{
  "name": "Cannabix - Hero",
  "settings": [
    {
      "type": "image_picker",
      "id": "hero_image",
      "label": "Imagen del Producto"
    },
    {
      "type": "text",
      "id": "rating_text",
      "label": "Texto Valoración",
      "default": "4.9/5 · Más de 18.400 clientes aliviados"
    },
    {
      "type": "text",
      "id": "verified_tag",
      "label": "Etiqueta Verificado",
      "default": "VERIFICADO"
    },
    {
      "type": "text",
      "id": "headline",
      "label": "Titular Principal (HTML permitido)",
      "default": "Alivio inmediato y bienestar muscular profundo con <span class=\"highlight\">Cannabix Crema</span>"
    },
    {
      "type": "textarea",
      "id": "subhead",
      "label": "Subtítulo Descriptivo",
      "default": "Fórmula botánica tópica avanzada que combina el poder relajante del Cannabidiol (CBD), extracto puro de Árnica Montana, Cloruro de Magnesio y Colágeno Hidrolizado con un reconfortante toque de Vainilla."
    },
    {
      "type": "text",
      "id": "badge_left",
      "label": "Insignia Flotante Izquierda",
      "default": "Efecto Calmante Rápido"
    },
    {
      "type": "text",
      "id": "badge_right",
      "label": "Insignia Flotante Derecha",
      "default": "Pagas Solo al Recibir"
    },
    {
      "type": "text",
      "id": "hero_price",
      "label": "Precio Destacado",
      "default": "$134.900 COP"
    },
    {
      "type": "text",
      "id": "hero_old_price",
      "label": "Precio Anterior Destacado",
      "default": "$170.000 COP"
    },
    {
      "type": "text",
      "id": "hero_save_tag",
      "label": "Tag Ahorro Hero",
      "default": "AHORRAS 21%"
    },
    {
      "type": "text",
      "id": "shipping_note",
      "label": "Nota de Envío",
      "default": "Envío Gratis a toda Colombia + Pago Contraentrega"
    },
    {
      "type": "text",
      "id": "btn_text",
      "label": "Texto Botón Principal",
      "default": "PEDIR AHORA · PAGO CONTRAENTREGA"
    },
    {
      "type": "text",
      "id": "trust_1",
      "label": "Confianza 1",
      "default": "Registro Sanitario INVIMA"
    },
    {
      "type": "text",
      "id": "trust_2",
      "label": "Confianza 2",
      "default": "Pagas al recibir en casa"
    },
    {
      "type": "text",
      "id": "trust_3",
      "label": "Confianza 3",
      "default": "Absorción ultra rápida"
    },
    {
      "type": "text",
      "id": "trust_4",
      "label": "Confianza 4",
      "default": "No deja sensación grasosa"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cnx-hero.liquid", "w", encoding="utf-8") as f:
        f.write(cnx_hero)
    print("Updated cnx-hero.liquid")

    # 2. CNX-BENEFITS
    cnx_benefits = """<!-- 4. BENEFICIOS Y ALIVIO FOCALIZADO -->
<section class="cnx-section" {{ section.shopify_attributes }}>
  <div class="cnx-section-header">
    {% if section.settings.badge_text != blank %}
      <span class="cnx-section-badge">{{ section.settings.badge_text }}</span>
    {% endif %}
    {% if section.settings.title != blank %}
      <h2 class="cnx-section-title">{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.lead_text != blank %}
      <p class="cnx-section-lead">
        {{ section.settings.lead_text }}
      </p>
    {% endif %}
  </div>

  <div class="cnx-problem-grid">
    {% if section.settings.card_1_title != blank or section.settings.card_1_text != blank %}
      <div class="cnx-problem-card">
        <div class="cnx-problem-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
        </div>
        {% if section.settings.card_1_title != blank %}
          <h3>{{ section.settings.card_1_title }}</h3>
        {% endif %}
        {% if section.settings.card_1_text != blank %}
          <p>{{ section.settings.card_1_text }}</p>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.card_2_title != blank or section.settings.card_2_text != blank %}
      <div class="cnx-problem-card">
        <div class="cnx-problem-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
        </div>
        {% if section.settings.card_2_title != blank %}
          <h3>{{ section.settings.card_2_title }}</h3>
        {% endif %}
        {% if section.settings.card_2_text != blank %}
          <p>{{ section.settings.card_2_text }}</p>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.card_3_title != blank or section.settings.card_3_text != blank %}
      <div class="cnx-problem-card">
        <div class="cnx-problem-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
        </div>
        {% if section.settings.card_3_title != blank %}
          <h3>{{ section.settings.card_3_title }}</h3>
        {% endif %}
        {% if section.settings.card_3_text != blank %}
          <p>{{ section.settings.card_3_text }}</p>
        {% endif %}
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Cannabix - Beneficios",
  "settings": [
    {
      "type": "text",
      "id": "badge_text",
      "label": "Etiqueta Superior",
      "default": "ALIVIO FOCALIZADO & RECUPERACIÓN"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título Principal",
      "default": "Recupera tu bienestar y libertad de movimiento"
    },
    {
      "type": "textarea",
      "id": "lead_text",
      "label": "Párrafo Introductorio",
      "default": "Fórmula botánica con CBD, Árnica y Magnesio diseñada para absorberse profundamente en la zona afectada y generar un alivio reconfortante desde la primera aplicación."
    },
    {
      "type": "text",
      "id": "card_1_title",
      "label": "Título Beneficio 1",
      "default": "Alivio Inmediato en Cuello, Hombros y Espalda"
    },
    {
      "type": "textarea",
      "id": "card_1_text",
      "label": "Texto Beneficio 1",
      "default": "Libera la rigidez acumulada por malas posturas o jornadas intensas, devolviendo soltura, confort y descanso a tu musculatura."
    },
    {
      "type": "text",
      "id": "card_2_title",
      "label": "Título Beneficio 2",
      "default": "Mayor Flexibilidad en Rodillas y Articulaciones"
    },
    {
      "type": "textarea",
      "id": "card_2_text",
      "label": "Texto Beneficio 2",
      "default": "Calma la sensación de crujidos y pesadez articular, permitiéndote subir escaleras, caminar y moverte con total ligereza y confianza."
    },
    {
      "type": "text",
      "id": "card_3_title",
      "label": "Título Beneficio 3",
      "default": "Recuperación Muscular y Piernas Livianas"
    },
    {
      "type": "textarea",
      "id": "card_3_text",
      "label": "Texto Beneficio 3",
      "default": "Desactiva calambres nocturnos y la sobrecarga al final del día, ayudándote a conciliar un sueño reparador y despertar con energía renovada."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cnx-benefits.liquid", "w", encoding="utf-8") as f:
        f.write(cnx_benefits)
    print("Updated cnx-benefits.liquid")

    # 3. CNX-USAGE
    cnx_usage = """<!-- 6. RUTINA DE USO -->
<section class="cnx-section" {{ section.shopify_attributes }}>
  <div class="cnx-usage-block">
    <div class="cnx-usage-visual">
      {% if section.settings.usage_image != blank %}
        <img src="{{ section.settings.usage_image | image_url: width: 600 }}" alt="Rutina de masaje con Cannabix" width="600" height="340" loading="lazy">
      {% else %}
        <img src="{{ 'canabis_back.jpeg' | asset_url }}" alt="Rutina de masaje con Cannabix" width="600" height="340" loading="lazy">
      {% endif %}
    </div>
    <div class="cnx-usage-content">
      {% if section.settings.badge_text != blank %}
        <span class="cnx-section-badge">{{ section.settings.badge_text }}</span>
      {% endif %}
      {% if section.settings.title != blank %}
        <h2>{{ section.settings.title }}</h2>
      {% endif %}
      
      <div class="cnx-usage-steps">
        {% if section.settings.step_1_title != blank or section.settings.step_1_desc != blank %}
          <div class="cnx-step-item">
            <span class="cnx-step-num">1</span>
            <div>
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
          <div class="cnx-step-item">
            <span class="cnx-step-num">2</span>
            <div>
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
          <div class="cnx-step-item">
            <span class="cnx-step-num">3</span>
            <div>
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
  "name": "Cannabix - Modo de Uso",
  "settings": [
    {
      "type": "image_picker",
      "id": "usage_image",
      "label": "Imagen Guía de Uso"
    },
    {
      "type": "text",
      "id": "badge_text",
      "label": "Etiqueta Superior",
      "default": "FÁCIL APLICACIÓN DIARIA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título de Sección",
      "default": "Cómo Aplicar Cannabix para Maximizar el Alivio"
    },
    {
      "type": "text",
      "id": "step_1_title",
      "label": "Título Paso 1",
      "default": "Dosifica una cantidad generosa"
    },
    {
      "type": "textarea",
      "id": "step_1_desc",
      "label": "Detalle Paso 1",
      "default": "Limpia la zona afectada y aplica una porción equivalente al tamaño de una moneda."
    },
    {
      "type": "text",
      "id": "step_2_title",
      "label": "Título Paso 2",
      "default": "Masajea con movimientos circulares"
    },
    {
      "type": "textarea",
      "id": "step_2_desc",
      "label": "Detalle Paso 2",
      "default": "Frota suavemente durante 2 a 3 minutos hasta que la crema se absorba por completo y sientas el efecto térmico."
    },
    {
      "type": "text",
      "id": "step_3_title",
      "label": "Título Paso 3",
      "default": "Repite 2 a 3 veces al día"
    },
    {
      "type": "textarea",
      "id": "step_3_desc",
      "label": "Detalle Paso 3",
      "default": "Ideal por las mañanas al levantarte y por las noches antes de dormir para un descanso libre de tensiones."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cnx-usage.liquid", "w", encoding="utf-8") as f:
        f.write(cnx_usage)
    print("Updated cnx-usage.liquid")

    # 4. CNX-PRICING
    cnx_pricing = """<!-- 7. SELECCIÓN DE PAQUETES -->
<section class="cnx-section" id="cnxBundlesSection" {{ section.shopify_attributes }}>
  <div class="cnx-section-header">
    {% if section.settings.badge_text != blank %}
      <span class="cnx-section-badge">{{ section.settings.badge_text }}</span>
    {% endif %}
    {% if section.settings.title != blank %}
      <h2 class="cnx-section-title">{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.lead_text != blank %}
      <p class="cnx-section-lead">{{ section.settings.lead_text }}</p>
    {% endif %}
  </div>

  <div class="cnx-bundles-grid">
    <!-- PAQUETE 1: 1 UNIDAD -->
    {% if section.settings.p1_title != blank %}
      <div class="cnx-bundle-card" onclick="openCannabixModal('{{ section.settings.p1_variant | default: '47994652721326' }}', 77231, '{{ section.settings.p1_title | escape }}')">
        <div class="cnx-bundle-top">
          <h3>{{ section.settings.p1_title }}</h3>
          {% if section.settings.p1_subtitle != blank %}
            <p class="cnx-bundle-subtitle">{{ section.settings.p1_subtitle }}</p>
          {% endif %}
        </div>

        {% if section.settings.p1_image != blank %}
          <img class="cnx-bundle-img" src="{{ section.settings.p1_image | image_url: width: 400 }}" alt="{{ section.settings.p1_title }}" width="200" height="200" loading="eager">
        {% else %}
          <img class="cnx-bundle-img" src="{{ 'cannabix_x1.png' | asset_url }}" alt="Cannabix 1 Crema" width="200" height="200" loading="eager">
        {% endif %}

        <div class="cnx-bundle-pricing">
          {% if section.settings.p1_price != blank %}
            <span class="cnx-bundle-price-main">{{ section.settings.p1_price }}</span>
          {% endif %}
          {% if section.settings.p1_old_price != blank %}
            <span class="cnx-bundle-price-strikethrough">{{ section.settings.p1_old_price }}</span>
          {% endif %}
          <br>
          {% if section.settings.p1_save_tag != blank %}
            <span class="cnx-bundle-savings-tag">{{ section.settings.p1_save_tag }}</span>
          {% endif %}
        </div>

        <ul class="cnx-bundle-features">
          {% if section.settings.p1_perk1 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p1_perk1 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p1_perk2 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p1_perk2 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p1_perk3 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p1_perk3 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p1_perk4 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p1_perk4 }}</span>
            </li>
          {% endif %}
        </ul>

        {% if section.settings.p1_btn_text != blank %}
          <button type="button" class="cnx-bundle-btn secondary">{{ section.settings.p1_btn_text }}</button>
        {% endif %}
      </div>
    {% endif %}

    <!-- PAQUETE 2: 2 UNIDADES -->
    {% if section.settings.p2_title != blank %}
      <div class="cnx-bundle-card featured" onclick="openCannabixModal('{{ section.settings.p2_variant | default: '47994652688558' }}', 134900, '{{ section.settings.p2_title | escape }}')">
        {% if section.settings.p2_ribbon != blank %}
          <div class="cnx-bundle-ribbon">{{ section.settings.p2_ribbon }}</div>
        {% endif %}

        <div class="cnx-bundle-top">
          <h3>{{ section.settings.p2_title }}</h3>
          {% if section.settings.p2_subtitle != blank %}
            <p class="cnx-bundle-subtitle">{{ section.settings.p2_subtitle }}</p>
          {% endif %}
        </div>

        {% if section.settings.p2_image != blank %}
          <img class="cnx-bundle-img" src="{{ section.settings.p2_image | image_url: width: 400 }}" alt="{{ section.settings.p2_title }}" width="200" height="200" loading="eager">
        {% else %}
          <img class="cnx-bundle-img" src="{{ 'cannabix_x2.png' | asset_url }}" alt="Cannabix 2 Cremas Dúo" width="200" height="200" loading="eager">
        {% endif %}

        <div class="cnx-bundle-pricing">
          {% if section.settings.p2_price != blank %}
            <span class="cnx-bundle-price-main">{{ section.settings.p2_price }}</span>
          {% endif %}
          {% if section.settings.p2_old_price != blank %}
            <span class="cnx-bundle-price-strikethrough">{{ section.settings.p2_old_price }}</span>
          {% endif %}
          <br>
          {% if section.settings.p2_save_tag != blank %}
            <span class="cnx-bundle-savings-tag">{{ section.settings.p2_save_tag }}</span>
          {% endif %}
        </div>

        <ul class="cnx-bundle-features">
          {% if section.settings.p2_perk1 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p2_perk1 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p2_perk2 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p2_perk2 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p2_perk3 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p2_perk3 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p2_perk4 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p2_perk4 }}</span>
            </li>
          {% endif %}
        </ul>

        {% if section.settings.p2_btn_text != blank %}
          <button type="button" class="cnx-bundle-btn primary">{{ section.settings.p2_btn_text }}</button>
        {% endif %}
      </div>
    {% endif %}

    <!-- PAQUETE 3: 3 UNIDADES -->
    {% if section.settings.p3_title != blank %}
      <div class="cnx-bundle-card" onclick="openCannabixModal('{{ section.settings.p3_variant | default: '47994652655790' }}', 179900, '{{ section.settings.p3_title | escape }}')">
        {% if section.settings.p3_ribbon != blank %}
          <div class="cnx-bundle-ribbon" style="background: linear-gradient(135deg, #059669, #047857);">{{ section.settings.p3_ribbon }}</div>
        {% endif %}

        <div class="cnx-bundle-top">
          <h3>{{ section.settings.p3_title }}</h3>
          {% if section.settings.p3_subtitle != blank %}
            <p class="cnx-bundle-subtitle">{{ section.settings.p3_subtitle }}</p>
          {% endif %}
        </div>

        {% if section.settings.p3_image != blank %}
          <img class="cnx-bundle-img" src="{{ section.settings.p3_image | image_url: width: 400 }}" alt="{{ section.settings.p3_title }}" width="200" height="200" loading="eager">
        {% else %}
          <img class="cnx-bundle-img" src="{{ 'cannabix_x3.png' | asset_url }}" alt="Cannabix 3 Cremas Pack" width="200" height="200" loading="eager">
        {% endif %}

        <div class="cnx-bundle-pricing">
          {% if section.settings.p3_price != blank %}
            <span class="cnx-bundle-price-main">{{ section.settings.p3_price }}</span>
          {% endif %}
          {% if section.settings.p3_old_price != blank %}
            <span class="cnx-bundle-price-strikethrough">{{ section.settings.p3_old_price }}</span>
          {% endif %}
          <br>
          {% if section.settings.p3_save_tag != blank %}
            <span class="cnx-bundle-savings-tag">{{ section.settings.p3_save_tag }}</span>
          {% endif %}
        </div>

        <ul class="cnx-bundle-features">
          {% if section.settings.p3_perk1 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p3_perk1 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p3_perk2 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p3_perk2 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p3_perk3 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p3_perk3 }}</span>
            </li>
          {% endif %}
          {% if section.settings.p3_perk4 != blank %}
            <li>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
              <span>{{ section.settings.p3_perk4 }}</span>
            </li>
          {% endif %}
        </ul>

        {% if section.settings.p3_btn_text != blank %}
          <button type="button" class="cnx-bundle-btn secondary">{{ section.settings.p3_btn_text }}</button>
        {% endif %}
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Cannabix - Paquetes",
  "settings": [
    {
      "type": "text",
      "id": "badge_text",
      "label": "Etiqueta Superior",
      "default": "PROMOCIÓN EXCLUSIVA"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título de Sección",
      "default": "Elige tu Paquete de Cannabix con Envío Gratis"
    },
    {
      "type": "textarea",
      "id": "lead_text",
      "label": "Descripción Introductoria",
      "default": "Selecciona el tratamiento ideal para ti. Despacho inmediato y pago 100% contraentrega en efectivo."
    },
    {
      "type": "header",
      "content": "Paquete 1 (1 Unidad)"
    },
    {
      "type": "text",
      "id": "p1_variant",
      "label": "ID Variante Paquete 1",
      "default": "47994652721326"
    },
    {
      "type": "text",
      "id": "p1_title",
      "label": "Título Paquete 1",
      "default": "1 Unidad (100g)"
    },
    {
      "type": "text",
      "id": "p1_subtitle",
      "label": "Subtítulo Paquete 1",
      "default": "Alivio individual y prueba inicial"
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
      "default": "$85.000 COP"
    },
    {
      "type": "text",
      "id": "p1_price",
      "label": "Precio Actual P1",
      "default": "$77.231 COP"
    },
    {
      "type": "text",
      "id": "p1_save_tag",
      "label": "Tag Ahorro P1",
      "default": "Ahorras $7.769 COP"
    },
    {
      "type": "text",
      "id": "p1_perk1",
      "label": "Beneficio 1 P1",
      "default": "1 Tubo de 100g con CBD y Árnica"
    },
    {
      "type": "text",
      "id": "p1_perk2",
      "label": "Beneficio 2 P1",
      "default": "Envío Gratis a toda Colombia"
    },
    {
      "type": "text",
      "id": "p1_perk3",
      "label": "Beneficio 3 P1",
      "default": "Pagas al recibir en efectivo"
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
      "default": "ELEGIR 1 UNIDAD"
    },
    {
      "type": "header",
      "content": "Paquete 2 (2 Unidades - Dúo)"
    },
    {
      "type": "text",
      "id": "p2_variant",
      "label": "ID Variante Paquete 2",
      "default": "47994652688558"
    },
    {
      "type": "text",
      "id": "p2_ribbon",
      "label": "Ribbon Superior P2",
      "default": "★ MÁS POPULAR · RECOMENDADO"
    },
    {
      "type": "text",
      "id": "p2_title",
      "label": "Título Paquete 2",
      "default": "2 Unidades (200g)"
    },
    {
      "type": "text",
      "id": "p2_subtitle",
      "label": "Subtítulo Paquete 2",
      "default": "Dúo Alivio Continuo (Tratamiento Ideal)"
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
      "default": "$170.000 COP"
    },
    {
      "type": "text",
      "id": "p2_price",
      "label": "Precio Actual P2",
      "default": "$134.900 COP"
    },
    {
      "type": "text",
      "id": "p2_save_tag",
      "label": "Tag Ahorro P2",
      "default": "Ahorras $35.100 COP"
    },
    {
      "type": "text",
      "id": "p2_perk1",
      "label": "Beneficio 1 P2",
      "default": "2 Tubos de 100g (200g Total)"
    },
    {
      "type": "text",
      "id": "p2_perk2",
      "label": "Beneficio 2 P2",
      "default": "Tratamiento completo 60 a 90 días"
    },
    {
      "type": "text",
      "id": "p2_perk3",
      "label": "Beneficio 3 P2",
      "default": "Envío Gratis Prioritario"
    },
    {
      "type": "text",
      "id": "p2_perk4",
      "label": "Beneficio 4 P2",
      "default": "Pagas al recibir en efectivo"
    },
    {
      "type": "text",
      "id": "p2_btn_text",
      "label": "Texto Botón P2",
      "default": "ELEGIR DÚO ALIVIO"
    },
    {
      "type": "header",
      "content": "Paquete 3 (3 Unidades - Pro Familiar)"
    },
    {
      "type": "text",
      "id": "p3_variant",
      "label": "ID Variante Paquete 3",
      "default": "47994652655790"
    },
    {
      "type": "text",
      "id": "p3_ribbon",
      "label": "Ribbon Superior P3",
      "default": "MAYOR AHORRO"
    },
    {
      "type": "text",
      "id": "p3_title",
      "label": "Título Paquete 3",
      "default": "3 Unidades (300g)"
    },
    {
      "type": "text",
      "id": "p3_subtitle",
      "label": "Subtítulo Paquete 3",
      "default": "Tratamiento Pro Familiar (Máxima Economía)"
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
      "default": "$255.000 COP"
    },
    {
      "type": "text",
      "id": "p3_price",
      "label": "Precio Actual P3",
      "default": "$179.900 COP"
    },
    {
      "type": "text",
      "id": "p3_save_tag",
      "label": "Tag Ahorro P3",
      "default": "Ahorras $75.100 COP"
    },
    {
      "type": "text",
      "id": "p3_perk1",
      "label": "Beneficio 1 P3",
      "default": "3 Tubos de 100g (300g Total)"
    },
    {
      "type": "text",
      "id": "p3_perk2",
      "label": "Beneficio 2 P3",
      "default": "Ideal para compartir en familia"
    },
    {
      "type": "text",
      "id": "p3_perk3",
      "label": "Beneficio 3 P3",
      "default": "Envío Gratis a toda Colombia"
    },
    {
      "type": "text",
      "id": "p3_perk4",
      "label": "Beneficio 4 P3",
      "default": "Pagas al recibir en efectivo"
    },
    {
      "type": "text",
      "id": "p3_btn_text",
      "label": "Texto Botón P3",
      "default": "ELEGIR PAQUETE X 3"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cnx-pricing.liquid", "w", encoding="utf-8") as f:
        f.write(cnx_pricing)
    print("Updated cnx-pricing.liquid")

    # 5. CNX-REVIEWS
    cnx_reviews = """<!-- 10. RESEÑAS -->
<section class="cnx-section" {{ section.shopify_attributes }}>
  <div class="cnx-section-header">
    {% if section.settings.badge_text != blank %}
      <span class="cnx-section-badge">{{ section.settings.badge_text }}</span>
    {% endif %}
    {% if section.settings.title != blank %}
      <h2 class="cnx-section-title">{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.lead_text != blank %}
      <p class="cnx-section-lead">
        {{ section.settings.lead_text }}
      </p>
    {% endif %}
  </div>

  <div class="cnx-reviews-grid">
    {% if section.settings.r1_author != blank or section.settings.r1_text != blank %}
      <div class="cnx-rev-card">
        <div class="cnx-rev-stars">★★★★★</div>
        {% if section.settings.r1_text != blank %}
          <p class="cnx-rev-text">"{{ section.settings.r1_text }}"</p>
        {% endif %}
        <div class="cnx-rev-author">
          {% if section.settings.r1_author != blank %}
            <strong>{{ section.settings.r1_author }}</strong>
          {% endif %}
          {% if section.settings.r1_city != blank %}
            <span>{{ section.settings.r1_city }} · Comprador Verificado</span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.r2_author != blank or section.settings.r2_text != blank %}
      <div class="cnx-rev-card">
        <div class="cnx-rev-stars">★★★★★</div>
        {% if section.settings.r2_text != blank %}
          <p class="cnx-rev-text">"{{ section.settings.r2_text }}"</p>
        {% endif %}
        <div class="cnx-rev-author">
          {% if section.settings.r2_author != blank %}
            <strong>{{ section.settings.r2_author }}</strong>
          {% endif %}
          {% if section.settings.r2_city != blank %}
            <span>{{ section.settings.r2_city }} · Compradora Verificada</span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.r3_author != blank or section.settings.r3_text != blank %}
      <div class="cnx-rev-card">
        <div class="cnx-rev-stars">★★★★★</div>
        {% if section.settings.r3_text != blank %}
          <p class="cnx-rev-text">"{{ section.settings.r3_text }}"</p>
        {% endif %}
        <div class="cnx-rev-author">
          {% if section.settings.r3_author != blank %}
            <strong>{{ section.settings.r3_author }}</strong>
          {% endif %}
          {% if section.settings.r3_city != blank %}
            <span>{{ section.settings.r3_city }} · Comprador Verificado</span>
          {% endif %}
        </div>
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Cannabix - Reseñas",
  "settings": [
    {
      "type": "text",
      "id": "badge_text",
      "label": "Etiqueta Superior",
      "default": "CLIENTES SATISFECHOS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título de Sección",
      "default": "Lo que Dicen Quienes Ya Disfrutan del Alivio"
    },
    {
      "type": "textarea",
      "id": "lead_text",
      "label": "Descripción Introductoria",
      "default": "Opiniones reales de colombianos que han transformado sus días gracias al poder botánico de Cannabix Crema."
    },
    {
      "type": "text",
      "id": "r1_author",
      "label": "Autor 1",
      "default": "Gonzalo Morales"
    },
    {
      "type": "text",
      "id": "r1_city",
      "label": "Ciudad 1",
      "default": "Bogotá"
    },
    {
      "type": "textarea",
      "id": "r1_text",
      "label": "Testimonio 1",
      "default": "Trabajo manejando taxi todo el día y los dolores de espalda baja y cintura no me dejaban dormir. Esta crema se absorbe rápido y en 10 minutos se siente cómo afloja el músculo. La recomiendo a ojos cerrados."
    },
    {
      "type": "text",
      "id": "r2_author",
      "label": "Autor 2",
      "default": "Marta Cecilia López"
    },
    {
      "type": "text",
      "id": "r2_city",
      "label": "Ciudad 2",
      "default": "Medellín"
    },
    {
      "type": "textarea",
      "id": "r2_text",
      "label": "Testimonio 2",
      "default": "Tengo 62 años y las rodillas me crujían al bajar escaleras. El frío de la mañana me dolía mucho. Con el combo de 2 frascos me ha rendido un montón y ya puedo caminar por el parque sin que me punce."
    },
    {
      "type": "text",
      "id": "r3_author",
      "label": "Autor 3",
      "default": "Camilo Rengifo"
    },
    {
      "type": "text",
      "id": "r3_city",
      "label": "Ciudad 3",
      "default": "Cali"
    },
    {
      "type": "textarea",
      "id": "r3_text",
      "label": "Testimonio 3",
      "default": "Entreno crossfit 4 días a la semana y las contracturas en los hombros eran constantes. Me aplico Cannabix después de entrenar y antes de dormir y amanezco sin pesadez. El pago contraentrega fue súper rápido."
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cnx-reviews.liquid", "w", encoding="utf-8") as f:
        f.write(cnx_reviews)
    print("Updated cnx-reviews.liquid")

    # 6. CNX-FAQ
    cnx_faq = """<!-- 11. FAQ -->
<section class="cnx-section" style="background: #08140E; border-top: 1px solid var(--cnx-border); border-bottom: 1px solid var(--cnx-border);" {{ section.shopify_attributes }}>
  <div class="cnx-section-header">
    {% if section.settings.badge_text != blank %}
      <span class="cnx-section-badge">{{ section.settings.badge_text }}</span>
    {% endif %}
    {% if section.settings.title != blank %}
      <h2 class="cnx-section-title">{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.lead_text != blank %}
      <p class="cnx-section-lead">
        {{ section.settings.lead_text }}
      </p>
    {% endif %}
  </div>

  <div class="cnx-faq-grid">
    {% if section.settings.q1 != blank and section.settings.a1 != blank %}
      <div class="cnx-faq-item active">
        <button type="button" class="cnx-faq-q" onclick="toggleCannabixFaq(this)">
          <span>{{ section.settings.q1 }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="cnx-faq-a">
          <p>{{ section.settings.a1 }}</p>
        </div>
      </div>
    {% endif %}

    {% if section.settings.q2 != blank and section.settings.a2 != blank %}
      <div class="cnx-faq-item">
        <button type="button" class="cnx-faq-q" onclick="toggleCannabixFaq(this)">
          <span>{{ section.settings.q2 }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="cnx-faq-a">
          <p>{{ section.settings.a2 }}</p>
        </div>
      </div>
    {% endif %}

    {% if section.settings.q3 != blank and section.settings.a3 != blank %}
      <div class="cnx-faq-item">
        <button type="button" class="cnx-faq-q" onclick="toggleCannabixFaq(this)">
          <span>{{ section.settings.q3 }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="cnx-faq-a">
          <p>{{ section.settings.a3 }}</p>
        </div>
      </div>
    {% endif %}

    {% if section.settings.q4 != blank and section.settings.a4 != blank %}
      <div class="cnx-faq-item">
        <button type="button" class="cnx-faq-q" onclick="toggleCannabixFaq(this)">
          <span>{{ section.settings.q4 }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="cnx-faq-a">
          <p>{{ section.settings.a4 }}</p>
        </div>
      </div>
    {% endif %}

    {% if section.settings.q5 != blank and section.settings.a5 != blank %}
      <div class="cnx-faq-item">
        <button type="button" class="cnx-faq-q" onclick="toggleCannabixFaq(this)">
          <span>{{ section.settings.q5 }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="cnx-faq-a">
          <p>{{ section.settings.a5 }}</p>
        </div>
      </div>
    {% endif %}
  </div>
</section>

{% schema %}
{
  "name": "Cannabix - FAQ",
  "settings": [
    {
      "type": "text",
      "id": "badge_text",
      "label": "Etiqueta Superior",
      "default": "RESOLVEMOS TUS DUDAS"
    },
    {
      "type": "text",
      "id": "title",
      "label": "Título de Sección",
      "default": "Preguntas Frecuentes sobre Cannabix Crema"
    },
    {
      "type": "textarea",
      "id": "lead_text",
      "label": "Descripción Introductoria",
      "default": "Todo lo que necesitas saber antes de iniciar tu tratamiento de alivio tópico."
    },
    {
      "type": "text",
      "id": "q1",
      "label": "Pregunta 1",
      "default": "¿Contiene THC o produce efectos psicoactivos?"
    },
    {
      "type": "textarea",
      "id": "a1",
      "label": "Respuesta 1",
      "default": "Absolutamente NO. Cannabix está formulada exclusivamente con Cannabidiol (CBD) purificado libre de THC (0.0%). Es un producto cosmecéutico tópico totalmente seguro, 100% legal en Colombia y autorizado por el INVIMA. No altera los sentidos ni ingresa al torrente sanguíneo de forma sistémica."
    },
    {
      "type": "text",
      "id": "q2",
      "label": "Pregunta 2",
      "default": "¿En cuánto tiempo se empieza a sentir el efecto?"
    },
    {
      "type": "textarea",
      "id": "a2",
      "label": "Respuesta 2",
      "default": "Gracias a su base dermocosmética de penetración rápida con extracto de vainilla y árnica, se percibe una agradable sensación reconfortante entre los primeros 5 y 15 minutos tras el masaje circular. Con el uso diario continuo, la acción desinflamatoria se acumula logrando bienestar sostenido."
    },
    {
      "type": "text",
      "id": "q3",
      "label": "Pregunta 3",
      "default": "¿Deja la piel pegajosa o mancha la ropa?"
    },
    {
      "type": "textarea",
      "id": "a3",
      "label": "Respuesta 3",
      "default": "No. Su textura es ligera y emoliente, desarrollada para absorberse por completo en 2 a 3 minutos sin dejar película grasa, pegajosa ni brillo oleoso. Puedes vestirte inmediatamente después de la aplicación sin temor a manchar tus prendas."
    },
    {
      "type": "text",
      "id": "q4",
      "label": "Pregunta 4",
      "default": "¿Cómo funciona el pago contraentrega?"
    },
    {
      "type": "textarea",
      "id": "a4",
      "label": "Respuesta 4",
      "default": "Diligencias el formulario con tu dirección y teléfono. Despachamos tu pedido por Servientrega, Coordinadora o Envía. Cuando el mensajero llegue a tu casa o trabajo, le pagas el valor exacto en efectivo. El envío es 100% GRATIS a nivel nacional."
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
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/cnx-faq.liquid", "w", encoding="utf-8") as f:
        f.write(cnx_faq)
    print("Updated cnx-faq.liquid")

upgrade_cnx()

