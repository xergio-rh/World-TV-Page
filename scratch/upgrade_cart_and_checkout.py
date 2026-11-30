import json

def upgrade_settings_schema():
    with open("shopify-theme/config/settings_schema.json", "r", encoding="utf-8") as f:
        schemas = json.load(f)

    for section in schemas:
        if section.get("name") == "Carrito y Checkout":
            existing_ids = {s.get("id") for s in section.get("settings", [])}
            new_settings = [
                {
                    "type": "text",
                    "id": "checkout_modal_title",
                    "label": "Título Ventana Pantalla de Pago",
                    "default": "FINALIZAR PEDIDO — ELIGE CÓMO PAGAR"
                },
                {
                    "type": "text",
                    "id": "checkout_cod_tab_title",
                    "label": "Pestaña Pago Contraentrega - Título",
                    "default": "Pago Contraentrega"
                },
                {
                    "type": "text",
                    "id": "checkout_cod_tab_desc",
                    "label": "Pestaña Pago Contraentrega - Subtítulo",
                    "default": "Solo tus datos • Pagas al recibir en casa"
                },
                {
                    "type": "text",
                    "id": "checkout_online_tab_title",
                    "label": "Pestaña Pago Online - Título",
                    "default": "Pagar Ahora al Instante"
                },
                {
                    "type": "text",
                    "id": "checkout_online_tab_desc",
                    "label": "Pestaña Pago Online - Subtítulo",
                    "default": "Tarjeta Crédito/Débito, PSE, Nequi"
                },
                {
                    "type": "text",
                    "id": "checkout_btn_cod_text",
                    "label": "Texto Botón Confirmar Contraentrega",
                    "default": "CONFIRMAR PEDIDO CONTRAENTREGA"
                },
                {
                    "type": "text",
                    "id": "checkout_btn_online_text",
                    "label": "Texto Botón Pago Online",
                    "default": "CONTINUAR AL PAGO SEGURO"
                },
                {
                    "type": "text",
                    "id": "checkout_guarantee_text",
                    "label": "Texto Garantía y Seguridad",
                    "default": "Despachos asegurados con Servientrega, Coordinadora, Interrapidísimo o Envía."
                }
            ]
            for ns in new_settings:
                if ns["id"] not in existing_ids:
                    section["settings"].append(ns)
            break

    with open("shopify-theme/config/settings_schema.json", "w", encoding="utf-8") as f:
        json.dump(schemas, f, indent=2, ensure_ascii=False)
    print("Updated settings_schema.json")

def upgrade_main_cart():
    content = """{%- style -%}
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .bestsellers-section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
{%- endstyle -%}

<section class="bestsellers-section" style="padding: 60px 24px; max-width: 960px; margin: 0 auto;" {{ section.shopify_attributes }}>
  <div class="section-header">
    <h1>{{ section.settings.title | default: 'TU CARRITO DE COMPRAS' }}</h1>
  </div>
  {% if cart.item_count > 0 %}
    <form action="{{ routes.cart_url }}" method="post" novalidate>
      <div style="display: flex; flex-direction: column; gap: 16px; margin-bottom: 30px;">
        {% for item in cart.items %}
          <div class="cart-item" style="background: #fff; padding: 18px; border-radius: 16px; border: 1px solid var(--border-soft);">
            <img src="{{ item.image | image_url: width: 160 }}" alt="{{ item.title | escape }}" class="cart-item-img" width="160" height="160" loading="lazy" decoding="async">
            <div class="cart-item-info">
              <h4>{{ item.product.title }}</h4>
              <div class="cart-item-price">{{ item.final_line_price | money }}</div>
            </div>
          </div>
        {% endfor %}
      </div>
      <div style="text-align: right;">
        <p style="font-size: 18px; font-weight: 800; margin-bottom: 16px;">Total: {{ cart.total_price | money }}</p>
        <button type="submit" name="checkout" class="btn-primary">{{ section.settings.checkout_btn_label | default: 'FINALIZAR COMPRA' }}</button>
      </div>
    </form>
  {% else %}
    <div style="text-align: center; padding: 40px 0;">
      <p style="margin-bottom: 20px; color: var(--text-muted);">{{ section.settings.empty_msg | default: 'Tu carrito está vacío actualmente.' }}</p>
      <a href="{{ routes.all_products_collection_url }}" class="btn-primary">{{ section.settings.empty_btn_label | default: 'EXPLORAR PRODUCTOS' }}</a>
    </div>
  {% endif %}
</section>

{% schema %}
{
  "name": "Carrito Principal",
  "settings": [
    {
      "type": "text",
      "id": "title",
      "label": "Título de la Página de Carrito",
      "default": "TU CARRITO DE COMPRAS"
    },
    {
      "type": "text",
      "id": "checkout_btn_label",
      "label": "Texto Botón Finalizar Compra",
      "default": "FINALIZAR COMPRA"
    },
    {
      "type": "text",
      "id": "empty_msg",
      "label": "Mensaje de Carrito Vacío",
      "default": "Tu carrito está vacío actualmente."
    },
    {
      "type": "text",
      "id": "empty_btn_label",
      "label": "Texto Botón Ver Productos",
      "default": "EXPLORAR PRODUCTOS"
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
    with open("shopify-theme/sections/main-cart.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated main-cart.liquid")

def upgrade_snippet_checkout():
    with open("shopify-theme/snippets/cart-and-checkout.liquid", "r", encoding="utf-8") as f:
        content = f.read()

    # Make modal header title dynamic
    old_h2 = '<h2 id="chkModalHeaderTitle"><svg class="inline-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:6px;"><path d="M5 18H3c-.6 0-1-.4-1-1V9c0-.6.4-1 1-1h2m14 10h2c.6 0 1-.4 1-1v-4c0-.5-.2-1-.5-1.4l-3-4c-.3-.4-.8-.6-1.3-.6H15v6m-10 4h10m-10 0a2 2 0 1 0 4 0m6 0a2 2 0 1 0 4 0M7 8h8v6H7V8z"></path></svg> FINALIZAR PEDIDO — ELIGE CÓMO PAGAR</h2>'
    new_h2 = '<h2 id="chkModalHeaderTitle"><svg class="inline-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:6px;"><path d="M5 18H3c-.6 0-1-.4-1-1V9c0-.6.4-1 1-1h2m14 10h2c.6 0 1-.4 1-1v-4c0-.5-.2-1-.5-1.4l-3-4c-.3-.4-.8-.6-1.3-.6H15v6m-10 4h10m-10 0a2 2 0 1 0 4 0m6 0a2 2 0 1 0 4 0M7 8h8v6H7V8z"></path></svg> {{ settings.checkout_modal_title | default: "FINALIZAR PEDIDO — ELIGE CÓMO PAGAR" }}</h2>'
    if old_h2 in content:
        content = content.replace(old_h2, new_h2)

    # Make COD tab title dynamic
    content = content.replace("<strong>Pago Contraentrega</strong>\n            <span>Solo tus datos • Pagas al recibir en casa</span>", "<strong>{{ settings.checkout_cod_tab_title | default: 'Pago Contraentrega' }}</strong>\n            <span>{{ settings.checkout_cod_tab_desc | default: 'Solo tus datos • Pagas al recibir en casa' }}</span>")
    content = content.replace("<strong>Pagar Ahora al Instante</strong>\n            <span>Tarjeta Crédito/Débito, PSE, Nequi</span>", "<strong>{{ settings.checkout_online_tab_title | default: 'Pagar Ahora al Instante' }}</strong>\n            <span>{{ settings.checkout_online_tab_desc | default: 'Tarjeta Crédito/Débito, PSE, Nequi' }}</span>")

    with open("shopify-theme/snippets/cart-and-checkout.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated cart-and-checkout.liquid")

upgrade_settings_schema()
upgrade_main_cart()
upgrade_snippet_checkout()

