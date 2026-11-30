import os

def upgrade_header():
    header_content = """{%- style -%}
  {% if section.settings.announcement_bg != blank %}
    .top-bar { background-color: {{ section.settings.announcement_bg }} !important; }
  {% endif %}
  {% if section.settings.announcement_color != blank %}
    .top-bar { color: {{ section.settings.announcement_color }} !important; }
  {% endif %}
  {% if section.settings.header_bg != blank %}
    .site-header { background-color: {{ section.settings.header_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- CONTENEDOR FIJO SUPERIOR (TOP BAR + HEADER) -->
<div class="header-sticky-wrapper" id="headerWrapper" {{ section.shopify_attributes }}>
  {% if section.settings.show_announcement %}
    {% if section.settings.announcement_text != blank %}
      <div class="top-bar">
        {% if section.settings.announcement_icon != false %}
          <svg class="inline-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 18H3c-.6 0-1-.4-1-1V9c0-.6.4-1 1-1h2m14 10h2c.6 0 1-.4 1-1v-4c0-.5-.2-1-.5-1.4l-3-4c-.3-.4-.8-.6-1.3-.6H15v6m-10 4h10m-10 0a2 2 0 1 0 4 0m6 0a2 2 0 1 0 4 0M7 8h8v6H7V8z"></path></svg>
        {% endif %}
        <span>{{ section.settings.announcement_text }}</span>
      </div>
    {% endif %}
  {% endif %}

  <header class="site-header">
    <div class="header-main">
      <!-- Izquierda: Menú Hamburguesa (Solo visible en móvil) -->
      <button class="mobile-menu-btn" aria-label="Menú" onclick="toggleMobileMenu()">
        <svg width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <line x1="3" y1="12" x2="21" y2="12"></line>
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <line x1="3" y1="18" x2="21" y2="18"></line>
        </svg>
      </button>

      <!-- Logo -->
      <a href="{{ routes.root_url }}" class="logo-link">
        {% if section.settings.logo != blank %}
          <img src="{{ section.settings.logo | image_url: width: 350 }}" alt="{{ shop.name | escape }}" class="site-logo" style="max-width: {{ section.settings.logo_width | default: 160 }}px;" width="280" height="280" loading="eager" fetchpriority="high" decoding="async">
        {% else %}
          <img src="{{ 'logo.png' | asset_url }}" alt="World TV" class="site-logo" style="max-width: {{ section.settings.logo_width | default: 160 }}px;" width="451" height="256" loading="eager" fetchpriority="high" decoding="async">
        {% endif %}
      </a>

      <!-- Barra de búsqueda clásica (Visible en PC) -->
      <form action="{{ routes.search_url }}" method="get" role="search" class="search-bar" onsubmit="return WTVCart.handleSearchSubmit(event, this);">
        <input type="text" name="q" value="{{ search.terms | escape }}" placeholder="{{ section.settings.search_placeholder | default: 'Buscar productos...' }}" autocomplete="off" oninput="WTVCart.handleSearchInput(this)">
        <button type="submit" aria-label="Buscar" class="search-submit-btn" style="position: absolute; right: 14px; top: 50%; transform: translateY(-50%); background:none; border:none; padding:0; margin:0; cursor:pointer; display:flex; align-items:center; justify-content:center; color:#444; width:24px; height:24px; z-index:2;">
          <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" style="position:static; transform:none; display:block; width:18px; height:18px; color:inherit;">
            <circle cx="11" cy="11" r="8"></circle>
            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
          </svg>
        </button>
      </form>

      <!-- Acciones derechas para móvil (Lupa y Carrito) -->
      <div class="header-right-actions">
        <button class="search-toggle-btn" aria-label="Buscar" onclick="toggleSearchBox()">
          <svg width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <circle cx="11" cy="11" r="8"></circle>
            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
          </svg>
        </button>
      </div>

      <!-- Botón de carrito general -->
      <button class="cart-btn" aria-label="Carrito" onclick="toggleCart()" style="position: relative;">
        <svg width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path>
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <path d="M16 10a4 4 0 0 1-8 0"></path>
        </svg>
        <span class="cart-count-badge" id="cartCountBadge" style="display: none;">0</span>
      </button>
    </div>

    <!-- Barra de búsqueda desplegable en móviles -->
    <div class="expandable-search-bar" id="expandableSearch">
      <form action="{{ routes.search_url }}" method="get" role="search" class="search-bar" onsubmit="return WTVCart.handleSearchSubmit(event, this);">
        <input type="text" name="q" value="{{ search.terms | escape }}" placeholder="{{ section.settings.search_placeholder_mobile | default: 'Buscar Melena de León, Gafas, Magnesio...' }}" autocomplete="off" oninput="WTVCart.handleSearchInput(this)">
        <button type="submit" aria-label="Buscar" class="search-submit-btn" style="position: absolute; right: 14px; top: 50%; transform: translateY(-50%); background:none; border:none; padding:0; margin:0; cursor:pointer; display:flex; align-items:center; justify-content:center; color:#444; width:24px; height:24px; z-index:2;">
          <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" style="position:static; transform:none; display:block; width:18px; height:18px; color:inherit;">
            <circle cx="11" cy="11" r="8"></circle>
            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
          </svg>
        </button>
      </form>
    </div>

    <nav>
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
    </nav>
  </header>
</div>

{% schema %}
{
  "name": "Header y Barra Superior",
  "settings": [
    {
      "type": "header",
      "content": "📢 Barra de Anuncios Superior"
    },
    {
      "type": "checkbox",
      "id": "show_announcement",
      "label": "Mostrar Barra de Anuncio",
      "default": true
    },
    {
      "type": "text",
      "id": "announcement_text",
      "label": "Texto del Anuncio",
      "default": "ENVÍO GRATIS + PAGO CONTRAENTREGA EN TODA COLOMBIA | PIDE HOY SOLO CON TUS DATOS Y PAGA AL RECIBIR EN CASA"
    },
    {
      "type": "color",
      "id": "announcement_bg",
      "label": "Fondo Barra de Anuncio"
    },
    {
      "type": "color",
      "id": "announcement_color",
      "label": "Color Texto Anuncio"
    },
    {
      "type": "header",
      "content": "🏷️ Logo y Marca"
    },
    {
      "type": "image_picker",
      "id": "logo",
      "label": "Logo de la Tienda"
    },
    {
      "type": "range",
      "id": "logo_width",
      "min": 100,
      "max": 300,
      "step": 10,
      "unit": "px",
      "label": "Ancho del Logo en Pantalla",
      "default": 160
    },
    {
      "type": "color",
      "id": "header_bg",
      "label": "Color Fondo Cabecera"
    },
    {
      "type": "header",
      "content": "🔍 Buscador"
    },
    {
      "type": "text",
      "id": "search_placeholder",
      "label": "Texto Buscador Desktop",
      "default": "Buscar productos..."
    },
    {
      "type": "text",
      "id": "search_placeholder_mobile",
      "label": "Texto Buscador Móvil",
      "default": "Buscar Melena de León, Gafas, Magnesio..."
    },
    {
      "type": "header",
      "content": "🧭 Menú de Navegación de Categorías"
    },
    {
      "type": "text",
      "id": "nav_1_label",
      "label": "Enlace 1 - Nombre",
      "default": "Todos"
    },
    {
      "type": "url",
      "id": "nav_1_url",
      "label": "Enlace 1 - Destino"
    },
    {
      "type": "text",
      "id": "nav_2_label",
      "label": "Enlace 2 - Nombre",
      "default": "Nutrición"
    },
    {
      "type": "url",
      "id": "nav_2_url",
      "label": "Enlace 2 - Destino"
    },
    {
      "type": "text",
      "id": "nav_3_label",
      "label": "Enlace 3 - Nombre",
      "default": "Salud Visual"
    },
    {
      "type": "url",
      "id": "nav_3_url",
      "label": "Enlace 3 - Destino"
    },
    {
      "type": "text",
      "id": "nav_4_label",
      "label": "Enlace 4 - Nombre",
      "default": "Belleza y Bienestar"
    },
    {
      "type": "url",
      "id": "nav_4_url",
      "label": "Enlace 4 - Destino"
    },
    {
      "type": "text",
      "id": "nav_5_label",
      "label": "Enlace 5 - Nombre",
      "default": "Outlet Prendas Moldeadoras"
    },
    {
      "type": "url",
      "id": "nav_5_url",
      "label": "Enlace 5 - Destino"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/header.liquid", "w", encoding="utf-8") as f:
        f.write(header_content)
    print("Updated header.liquid")

def upgrade_footer():
    footer_content = """{%- style -%}
  {% if section.settings.footer_bg != blank %}
    .site-footer { background-color: {{ section.settings.footer_bg }} !important; }
  {% endif %}
  {% if section.settings.footer_text_color != blank %}
    .site-footer, .site-footer a, .site-footer p { color: {{ section.settings.footer_text_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- FOOTER LIMPIO Y ELEGANTE -->
<footer class="site-footer" {{ section.shopify_attributes }}>
  <div class="footer-container">
    <div class="footer-col">
      <a href="{{ routes.root_url }}" class="footer-logo-link">
        {% if section.settings.footer_logo != blank %}
          <img src="{{ section.settings.footer_logo | image_url: width: 350 }}" alt="World TV" class="footer-logo" style="max-width: {{ section.settings.footer_logo_width | default: 160 }}px;" width="451" height="256" loading="lazy" decoding="async">
        {% else %}
          <img src="{{ 'logo.png' | asset_url }}" alt="World TV" class="footer-logo" style="max-width: {{ section.settings.footer_logo_width | default: 160 }}px;" width="451" height="256" loading="lazy" decoding="async">
        {% endif %}
      </a>

      {% if section.settings.contact_email != blank %}
        <div class="footer-contact-item">
          <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>
          <a href="mailto:{{ section.settings.contact_email }}" style="color:inherit; text-decoration:none;">{{ section.settings.contact_email }}</a>
        </div>
      {% endif %}

      {% if section.settings.contact_phone != blank %}
        <div class="footer-contact-item">
          <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
          <a href="tel:{{ section.settings.contact_phone | replace: ' ', '' }}" style="color:inherit; text-decoration:none;">{{ section.settings.contact_phone }}</a>
        </div>
      {% endif %}

      {% if section.settings.contact_location != blank %}
        <div class="footer-contact-item">
          <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>
          <span>{{ section.settings.contact_location }}</span>
        </div>
      {% endif %}
    </div>

    <div class="footer-col">
      {% if section.settings.info_heading != blank %}
        <h4>{{ section.settings.info_heading }}</h4>
      {% endif %}
      <ul>
        {% if section.settings.link1_text != blank %}
          <li><a href="{{ section.settings.link1_url | default: '#envios' }}" onclick="if(this.getAttribute('href')==='#envios'){WTVCart.openInfoModal('shipping'); return false;}">{{ section.settings.link1_text }}</a></li>
        {% endif %}
        {% if section.settings.link2_text != blank %}
          <li><a href="{{ section.settings.link2_url | default: '#devoluciones' }}" onclick="if(this.getAttribute('href')==='#devoluciones'){WTVCart.openInfoModal('returns'); return false;}">{{ section.settings.link2_text }}</a></li>
        {% endif %}
        {% if section.settings.link3_text != blank %}
          <li><a href="{{ section.settings.link3_url | default: '#calidad' }}" onclick="if(this.getAttribute('href')==='#calidad'){WTVCart.openInfoModal('quality'); return false;}">{{ section.settings.link3_text }}</a></li>
        {% endif %}
        {% if section.settings.link4_text != blank %}
          <li><a href="{{ section.settings.link4_url | default: '#privacidad' }}" onclick="if(this.getAttribute('href')==='#privacidad'){WTVCart.openInfoModal('privacy'); return false;}">{{ section.settings.link4_text }}</a></li>
        {% endif %}
        {% if section.settings.link5_text != blank %}
          <li><a href="{{ section.settings.link5_url | default: '#contacto' }}" onclick="if(this.getAttribute('href')==='#contacto'){WTVCart.openInfoModal('contact'); return false;}">{{ section.settings.link5_text }}</a></li>
        {% endif %}
      </ul>
    </div>

    <div class="footer-col footer-newsletter">
      {% if section.settings.newsletter_heading != blank %}
        <h4>{{ section.settings.newsletter_heading }}</h4>
      {% endif %}
      {% if section.settings.newsletter_subtext != blank %}
        <p style="font-size:12px; color:var(--text-muted); margin-bottom:12px;">
          {{ section.settings.newsletter_subtext }}
        </p>
      {% endif %}
      <form class="newsletter-form" onsubmit="return WTVCart.submitNewsletter(event, this);">
        <input type="email" name="email" placeholder="{{ section.settings.newsletter_placeholder | default: 'Correo electrónico' }}" required>
        <button type="submit" class="btn-primary" style="display:block; width:100%; border:none; cursor:pointer; text-align:center; padding:10px;">
          {{ section.settings.newsletter_btn_text | default: 'SUSCRIBIRME' }}
        </button>
      </form>
    </div>
  </div>

  <div class="footer-bottom">
    <div>{{ section.settings.copyright_text | default: '© 2026 World TV Colombia • Todos los derechos reservados' }}</div>
    {% if section.settings.payments_text != blank %}
      <div class="footer-payments">
        <svg class="inline-icon" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"></rect><line x1="2" y1="10" x2="22" y2="10"></line></svg>
        <span>{{ section.settings.payments_text }}</span>
      </div>
    {% endif %}
  </div>
</footer>

{% schema %}
{
  "name": "Footer",
  "settings": [
    {
      "type": "header",
      "content": "🎨 Estilo y Fondo"
    },
    {
      "type": "color",
      "id": "footer_bg",
      "label": "Color Fondo Footer"
    },
    {
      "type": "color",
      "id": "footer_text_color",
      "label": "Color Textos Footer"
    },
    {
      "type": "header",
      "content": "🏷️ Logo y Contacto"
    },
    {
      "type": "image_picker",
      "id": "footer_logo",
      "label": "Logo del Footer"
    },
    {
      "type": "range",
      "id": "footer_logo_width",
      "min": 100,
      "max": 300,
      "step": 10,
      "unit": "px",
      "label": "Ancho del Logo",
      "default": 160
    },
    {
      "type": "text",
      "id": "contact_email",
      "label": "Correo de Contacto",
      "default": "worldtvcolombia@gmail.com"
    },
    {
      "type": "text",
      "id": "contact_phone",
      "label": "Teléfono de Contacto",
      "default": "+57 317 066 2156"
    },
    {
      "type": "text",
      "id": "contact_location",
      "label": "Ubicación / Ciudad",
      "default": "Medellín, Antioquia, Colombia"
    },
    {
      "type": "header",
      "content": "ℹ️ Columna Enlaces de Información"
    },
    {
      "type": "text",
      "id": "info_heading",
      "label": "Título de la Columna",
      "default": "Información"
    },
    {
      "type": "text",
      "id": "link1_text",
      "label": "Enlace 1 - Texto",
      "default": "Términos y condiciones de envío"
    },
    {
      "type": "url",
      "id": "link1_url",
      "label": "Enlace 1 - URL"
    },
    {
      "type": "text",
      "id": "link2_text",
      "label": "Enlace 2 - Texto",
      "default": "Devoluciones y retracto"
    },
    {
      "type": "url",
      "id": "link2_url",
      "label": "Enlace 2 - URL"
    },
    {
      "type": "text",
      "id": "link3_text",
      "label": "Enlace 3 - Texto",
      "default": "Calidad de nuestros productos"
    },
    {
      "type": "url",
      "id": "link3_url",
      "label": "Enlace 3 - URL"
    },
    {
      "type": "text",
      "id": "link4_text",
      "label": "Enlace 4 - Texto",
      "default": "Política de Tratamiento de Datos"
    },
    {
      "type": "url",
      "id": "link4_url",
      "label": "Enlace 4 - URL"
    },
    {
      "type": "text",
      "id": "link5_text",
      "label": "Enlace 5 - Texto",
      "default": "Contáctenos"
    },
    {
      "type": "url",
      "id": "link5_url",
      "label": "Enlace 5 - URL"
    },
    {
      "type": "header",
      "content": "📬 Boletín de Suscripción"
    },
    {
      "type": "text",
      "id": "newsletter_heading",
      "label": "Título Boletín",
      "default": "Suscríbete a nuestro correo"
    },
    {
      "type": "textarea",
      "id": "newsletter_subtext",
      "label": "Descripción Boletín",
      "default": "Descubre antes que nadie nuestras nuevas colecciones y promociones exclusivas."
    },
    {
      "type": "text",
      "id": "newsletter_placeholder",
      "label": "Placeholder Correo",
      "default": "Correo electrónico"
    },
    {
      "type": "text",
      "id": "newsletter_btn_text",
      "label": "Texto Botón Boletín",
      "default": "SUSCRIBIRME"
    },
    {
      "type": "header",
      "content": "🛡️ Pie Inferior y Medios de Pago"
    },
    {
      "type": "text",
      "id": "copyright_text",
      "label": "Texto Copyright",
      "default": "© 2026 World TV Colombia • Todos los derechos reservados"
    },
    {
      "type": "text",
      "id": "payments_text",
      "label": "Texto Métodos de Pago",
      "default": "Pagos Seguros | PSE | Tarjetas | Pago Contraentrega"
    }
  ]
}
{% endschema %}
"""
    with open("shopify-theme/sections/footer.liquid", "w", encoding="utf-8") as f:
        f.write(footer_content)
    print("Updated footer.liquid")

upgrade_header()
upgrade_footer()

