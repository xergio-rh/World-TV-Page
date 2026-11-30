import os, json, re

# 1. TEMPLATES: page.colageno-marino.json and page.landing-colageno-marino.json
template_json = {
  "sections": {
    "header": { "type": "cm-header" },
    "hero": { "type": "cm-hero" },
    "credentials": { "type": "cm-credentials" },
    "benefits": { "type": "cm-benefits" },
    "ingredients": { "type": "cm-ingredients" },
    "pricing": { "type": "cm-pricing" },
    "cod_steps": { "type": "cm-cod-steps" },
    "order_form": { "type": "cm-order-form" },
    "reviews": { "type": "cm-reviews" },
    "faq": { "type": "cm-faq" },
    "sticky_bar": { "type": "cm-sticky-bar" }
  },
  "order": [
    "header",
    "hero",
    "credentials",
    "benefits",
    "ingredients",
    "pricing",
    "cod_steps",
    "order_form",
    "reviews",
    "faq",
    "sticky_bar"
  ]
}

with open("shopify-theme/templates/page.colageno-marino.json", "w", encoding="utf-8") as f:
    json.dump(template_json, f, indent=2)

with open("shopify-theme/templates/page.landing-colageno-marino.json", "w", encoding="utf-8") as f:
    json.dump(template_json, f, indent=2)

print("Created page.colageno-marino.json & page.landing-colageno-marino.json!")
