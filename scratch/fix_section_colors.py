import os
import re

sections_dir = "shopify-theme/sections"

# List of Colasteel sections
cs_sections = [
    "cs-hero.liquid",
    "cs-badges.liquid",
    "cs-absorption.liquid",
    "cs-comparison.liquid",
    "cs-ingredients.liquid",
    "cs-routine.liquid",
    "cs-pricing.liquid",
    "cs-reviews.liquid",
    "cs-table.liquid",
    "cs-faq.liquid"
]

def enhance_section(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Pattern to find existing {%- style -%} ... {%- endstyle -%}
    style_pattern = re.compile(r'({%-?\s*style\s*-?%})(.*?)({%-?\s*endstyle\s*-?%})', re.DOTALL)
    
    css_injection = """
  {% if section.settings.sec_bg != blank %}
    #shopify-section-{{ section.id }} .cs-franja-white,
    #shopify-section-{{ section.id }} .cs-franja-light,
    #shopify-section-{{ section.id }} section { background-color: {{ section.settings.sec_bg }} !important; }
  {% endif %}
  {% if section.settings.wtv_bg != blank %}
    #shopify-section-{{ section.id }} .cs-franja-white,
    #shopify-section-{{ section.id }} .cs-franja-light,
    #shopify-section-{{ section.id }} section { background-color: {{ section.settings.wtv_bg }} !important; }
  {% endif %}
  {% if section.settings.title_color != blank %}
    #shopify-section-{{ section.id }} .cs-section-title,
    #shopify-section-{{ section.id }} .cs-hero-title,
    #shopify-section-{{ section.id }} h1,
    #shopify-section-{{ section.id }} h2 { color: {{ section.settings.title_color }} !important; }
  {% endif %}
  {% if section.settings.wtv_heading != blank %}
    #shopify-section-{{ section.id }} .cs-section-title,
    #shopify-section-{{ section.id }} .cs-hero-title,
    #shopify-section-{{ section.id }} h1,
    #shopify-section-{{ section.id }} h2,
    #shopify-section-{{ section.id }} h3 { color: {{ section.settings.wtv_heading }} !important; }
  {% endif %}
  {% if section.settings.lead_color != blank %}
    #shopify-section-{{ section.id }} .cs-section-lead,
    #shopify-section-{{ section.id }} p { color: {{ section.settings.lead_color }} !important; }
  {% endif %}
  {% if section.settings.wtv_text != blank %}
    #shopify-section-{{ section.id }} .cs-section-lead,
    #shopify-section-{{ section.id }} p,
    #shopify-section-{{ section.id }} li,
    #shopify-section-{{ section.id }} span { color: {{ section.settings.wtv_text }} !important; }
  {% endif %}
"""

    if style_pattern.search(content):
        # Append inside existing style block
        def repl(match):
            existing = match.group(2)
            # avoid duplicating if already present
            if "wtv_heading" in existing and "wtv_text" in existing:
                return match.group(0)
            return f"{match.group(1)}{existing}{css_injection}{match.group(3)}"
        new_content = style_pattern.sub(repl, content, count=1)
    else:
        # Prepend new style block
        new_content = f"{{%- style -%}}{css_injection}{{%- endstyle -%}}\n" + content

    if new_content != content:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {file_path}")
    else:
        print(f"No changes for {file_path}")

for sec in cs_sections:
    p = os.path.join(sections_dir, sec)
    if os.path.exists(p):
        enhance_section(p)

