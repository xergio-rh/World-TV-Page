import os
import re

print("Syncing Colasteel replica to Shopify theme...")

# 1. Update landing-colasteel.css
with open("scratch/blueline_styles.css", "r", encoding="utf-8") as f:
    blueline_css = f.read()

extra_css = """
/* Guarantee visibility for Framer Motion pre-rendered nodes */
[style*="opacity:0"], [style*="opacity: 0"] {
  opacity: 1 !important;
  transform: none !important;
}

.pkg-card-selector.border-brand {
  border-color: var(--brand) !important;
}
"""

combined_css = blueline_css + "\n" + extra_css

with open("shopify-theme/assets/landing-colasteel.css", "w", encoding="utf-8") as f:
    f.write(combined_css)

with open("assets/landing-colasteel.css", "w", encoding="utf-8") as f:
    f.write(combined_css)

print("Updated landing-colasteel.css in both directories.")

# 2. Extract body content from cloruro-de-magnesio.html
with open("cloruro-de-magnesio.html", "r", encoding="utf-8") as f:
    html = f.read()

# Extract from <body ...> to </body>
body_match = re.search(r'<body[^>]*>(.*?)</body>', html, re.DOTALL)
if body_match:
    body_content = body_match.group(1)
    
    # Replace asset paths for Shopify Liquid
    liquid_content = f"""{{% comment %}}
  Landing Page: Cloruro de Magnesio Líquido con Colágeno (Colasteel®)
  Diseño idéntico a Blue Line Colombia (100% Mobile & Desktop CRO)
{{% endcomment %}}

<link rel="stylesheet" href="{{{{ 'landing-colasteel.css' | asset_url }}}}">

<div class="colasteel-landing-root bg-noche text-foreground font-sans antialiased">
{body_content}
</div>
"""
    with open("shopify-theme/snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
        f.write(liquid_content)
    with open("snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
        f.write(liquid_content)
    print("Updated landing-colasteel.liquid in both directories.")

print("All files synchronized successfully!")

