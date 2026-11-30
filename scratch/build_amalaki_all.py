import os, json, re

# 1. TEMPLATES: page.amalaki.json and page.landing-amalaki.json
template_json = {
  "sections": {
    "header": { "type": "ama-header" },
    "hero": { "type": "ama-hero" },
    "credentials": { "type": "ama-credentials" },
    "benefits": { "type": "ama-benefits" },
    "ingredients": { "type": "ama-ingredients" },
    "pricing": { "type": "ama-pricing" },
    "cod_steps": { "type": "ama-cod-steps" },
    "order_form": { "type": "ama-order-form" },
    "reviews": { "type": "ama-reviews" },
    "faq": { "type": "ama-faq" },
    "sticky_bar": { "type": "ama-sticky-bar" }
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

with open("shopify-theme/templates/page.amalaki.json", "w", encoding="utf-8") as f:
    json.dump(template_json, f, indent=2)

with open("shopify-theme/templates/page.landing-amalaki.json", "w", encoding="utf-8") as f:
    json.dump(template_json, f, indent=2)

print("Templates page.amalaki.json & page.landing-amalaki.json created!")
