import re

def upgrade_main_product():
    with open("shopify-theme/sections/main-product.liquid", "r", encoding="utf-8") as f:
        content = f.read()

    # Add style tag at the very top for customizer colors
    style_tag = """{%- style -%}
  {% if section.settings.btn_online_bg != blank %}
    .btn-pay-now-main, .btn-pay-now-sticky { background-color: {{ section.settings.btn_online_bg }} !important; }
  {% endif %}
  {% if section.settings.btn_cod_bg != blank %}
    .btn-cod-main, .btn-sticky-buy:not(.btn-pay-now-sticky) { background-color: {{ section.settings.btn_cod_bg }} !important; }
  {% endif %}
{%- endstyle -%}
"""
    if "{%- style -%}" not in content:
        content = style_tag + content

    # Replace hardcoded CTA button texts in main buy actions
    content = content.replace("COMPRAR AHORA", "{{ section.settings.btn_online_text | default: 'COMPRAR AHORA' }}")
    content = content.replace("PAGO CONTRAENTREGA", "{{ section.settings.btn_cod_text | default: 'PAGO CONTRAENTREGA' }}")

    # Replace Related products title and subtitle
    content = content.replace("PRODUCTOS RELACIONADOS", "{{ section.settings.related_title | default: 'PRODUCTOS RELACIONADOS' }}")
    content = content.replace("Completa tu rutina de salud y bienestar con nuestras fórmulas recomendadas.", "{{ section.settings.related_subtitle | default: 'Completa tu rutina de salud y bienestar con nuestras fórmulas recomendadas.' }}")

    # Schema
    schema_code = """{% schema %}
{
  "name": "Producto Principal",
  "settings": [
    {
      "type": "header",
      "content": "🔘 Botones de Compra"
    },
    {
      "type": "text",
      "id": "btn_online_text",
      "label": "Texto Botón Compra Online",
      "default": "COMPRAR AHORA"
    },
    {
      "type": "text",
      "id": "btn_cod_text",
      "label": "Texto Botón Contraentrega",
      "default": "PAGO CONTRAENTREGA"
    },
    {
      "type": "color",
      "id": "btn_online_bg",
      "label": "Color Botón Compra Online"
    },
    {
      "type": "color",
      "id": "btn_cod_bg",
      "label": "Color Botón Contraentrega"
    },
    {
      "type": "header",
      "content": "📦 Confianza y Despacho"
    },
    {
      "type": "text",
      "id": "shipping_notice",
      "label": "Nota de Envío",
      "default": "Despacho prioritario hoy en 24-48 horas a toda Colombia"
    },
    {
      "type": "text",
      "id": "trust_1",
      "label": "Sello 1",
      "default": "Registro Sanitario INVIMA"
    },
    {
      "type": "text",
      "id": "trust_2",
      "label": "Sello 2",
      "default": "Envío 100% Gratis a Colombia"
    },
    {
      "type": "text",
      "id": "trust_3",
      "label": "Sello 3",
      "default": "Pagas en Efectivo al Recibir"
    },
    {
      "type": "header",
      "content": "💬 Asesoría WhatsApp"
    },
    {
      "type": "checkbox",
      "id": "show_whatsapp_banner",
      "label": "Mostrar Banner Asesoría WhatsApp",
      "default": true
    },
    {
      "type": "text",
      "id": "whatsapp_text",
      "label": "Texto Asesoría",
      "default": "¿Tienes dudas sobre el producto? Chatea con un asesor oficial por WhatsApp"
    },
    {
      "type": "header",
      "content": "🔄 Productos Relacionados"
    },
    {
      "type": "text",
      "id": "related_title",
      "label": "Título Sección Relacionados",
      "default": "PRODUCTOS RELACIONADOS"
    },
    {
      "type": "textarea",
      "id": "related_subtitle",
      "label": "Subtítulo Sección Relacionados",
      "default": "Completa tu rutina de salud y bienestar con nuestras fórmulas recomendadas."
    }
  ]
}
{% endschema %}"""

    content = re.sub(r"\{%\s*schema\s*%\}.*?\{%\s*endschema\s*%\}", schema_code, content, flags=re.DOTALL)

    with open("shopify-theme/sections/main-product.liquid", "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated main-product.liquid")

upgrade_main_product()

