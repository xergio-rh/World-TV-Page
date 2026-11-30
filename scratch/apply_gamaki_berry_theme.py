import os, re

# 1. Update landing-amalaki.css with Velvet Berry Noir palette
css_path = "shopify-theme/assets/landing-amalaki.css"
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Replace root variables
css = re.sub(r'--ama-bg:\s*#[0-9a-fA-F]+;', '--ama-bg: #12070A;', css)
css = re.sub(r'--ama-bg-alt:\s*#[0-9a-fA-F]+;', '--ama-bg-alt: #1A0C10;', css)
css = re.sub(r'--ama-card-border:\s*rgba\([^)]+\);', '--ama-card-border: rgba(229, 57, 53, 0.22);', css)
css = re.sub(r'--ama-card-hover-border:\s*rgba\([^)]+\);', '--ama-card-hover-border: rgba(229, 57, 53, 0.55);', css)
css = re.sub(r'--ama-emerald:\s*#[0-9a-fA-F]+;', '--ama-coral: #E53935;', css)
css = re.sub(r'--ama-green-light:\s*#[0-9a-fA-F]+;', '--ama-berry: #FF2A4D;', css)
css = re.sub(r'--ama-glow:\s*rgba\([^)]+\);', '--ama-glow: rgba(229, 57, 53, 0.35);', css)

# Replace all occurrences of green colors with Berry / Coral / Amber
# Ticker bg: #061A12 -> #160508
css = css.replace('#061A12', '#160508')
css = css.replace('#061a12', '#160508')
# Ticker border / glow
css = css.replace('rgba(16, 185, 129, 0.25)', 'rgba(229, 57, 53, 0.30)')
css = css.replace('rgba(16,185,129,.25)', 'rgba(229, 57, 53, 0.30)')
css = css.replace('#D1FAE5', '#FFE4E6')
css = css.replace('#d1fae5', '#FFE4E6')
css = css.replace('#A7F3D0', '#FECDD3')
css = css.replace('#a7f3d0', '#FECDD3')
css = css.replace('#34D399', '#F43F5E')
css = css.replace('#34d399', '#F43F5E')
css = css.replace('#10B981', '#E53935')
css = css.replace('#10b981', '#E53935')
css = css.replace('#059669', '#BE123C')
css = css.replace('#14B8A6', '#FB7185')

# Nav background
css = css.replace('rgba(11, 20, 17, 0.95)', 'rgba(18, 7, 10, 0.95)')
css = css.replace('#0b1411f2', 'rgba(18, 7, 10, 0.95)')
css = css.replace('rgba(11, 20, 17', 'rgba(18, 7, 10')
css = css.replace('#0B1411', '#12070A')
css = css.replace('#0b1411', '#12070A')

# Glow around bottle
css = css.replace('rgba(16, 185, 129, 0.35)', 'rgba(229, 57, 53, 0.40)')
css = css.replace('rgba(16, 185, 129, 0.45)', 'rgba(229, 57, 53, 0.50)')
css = css.replace('rgba(16, 185, 129, 0.40)', 'rgba(229, 57, 53, 0.45)')
css = css.replace('rgba(16, 185, 129, 0.20)', 'rgba(229, 57, 53, 0.25)')
css = css.replace('rgba(16, 185, 129, 0.15)', 'rgba(229, 57, 53, 0.20)')
css = css.replace('rgba(16, 185, 129, 0.12)', 'rgba(229, 57, 53, 0.15)')
css = css.replace('rgba(16, 185, 129, 0.10)', 'rgba(229, 57, 53, 0.15)')
css = css.replace('rgba(16, 185, 129, 0.08)', 'rgba(229, 57, 53, 0.12)')
css = css.replace('rgba(16, 185, 129, 0.06)', 'rgba(229, 57, 53, 0.08)')
css = css.replace('rgba(16, 185, 129, 0.30)', 'rgba(229, 57, 53, 0.35)')

# Card backgrounds: from dark green #102019 to #1A0C10
css = css.replace('#102019', '#1A0C10')
css = css.replace('#10201966', 'rgba(26, 12, 16, 0.70)')
css = css.replace('rgba(16, 32, 25', 'rgba(26, 12, 16')

# Check button text color
css = css.replace('color: #0B1411;', 'color: #12070A;')

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("landing-amalaki.css updated with Velvet Berry Noir palette!")

# 2. Update all sections in shopify-theme/sections/ama-*.liquid
section_files = [f for f in os.listdir("shopify-theme/sections") if f.startswith("ama-")]

for sf in section_files:
    fpath = os.path.join("shopify-theme/sections", sf)
    with open(fpath, "r", encoding="utf-8") as f:
        sec = f.read()

    # Replace colors
    sec = sec.replace('#061A12', '#160508')
    sec = sec.replace('#0B1411', '#12070A')
    sec = sec.replace('#10B981', '#E53935')
    sec = sec.replace('#34D399', '#F43F5E')
    sec = sec.replace('#059669', '#BE123C')
    sec = sec.replace('Fórmula Antioxidante Certificada', 'Sabor Frutos Rojos · Fórmula Certificada')
    sec = sec.replace('Elixir líquido con extracto puro', 'Concentrado funcional con extractos botánicos y Sabor Frutos Rojos')
    sec = sec.replace('Bebida Funcional · 500g', 'Sabor Frutos Rojos · 500g')
    
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(sec)

print(f"Updated {len(section_files)} ama-*.liquid sections!")

# 3. Rebuild shopify-theme/snippets/landing-amalaki.liquid
sections_order = [
    'ama-header.liquid',
    'ama-hero.liquid',
    'ama-credentials.liquid',
    'ama-benefits.liquid',
    'ama-ingredients.liquid',
    'ama-pricing.liquid',
    'ama-cod-steps.liquid',
    'ama-order-form.liquid',
    'ama-reviews.liquid',
    'ama-faq.liquid',
    'ama-sticky-bar.liquid'
]

compiled_body = []
for sec_file in sections_order:
    path = f'shopify-theme/sections/{sec_file}'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    # Strip {% schema %} block
    content_clean = re.sub(r'\{%\s*schema\s*%\}.*?\{%\s*endschema\s*%\}', '', content, flags=re.DOTALL)
    compiled_body.append(content_clean.strip())

# Read previous modal_and_js from snippets/landing-amalaki.liquid
with open('shopify-theme/snippets/landing-amalaki.liquid', 'r', encoding='utf-8') as f:
    old_snippet = f.read()

modal_idx = old_snippet.find('<!-- MODAL DE PEDIDO RÁPIDO')
if modal_idx != -1:
    modal_and_js = old_snippet[modal_idx:]
    # Replace green in modal_and_js
    modal_and_js = modal_and_js.replace('#0B1411', '#12070A')
    modal_and_js = modal_and_js.replace('#10B981', '#E53935')
    modal_and_js = modal_and_js.replace('#34D399', '#F43F5E')
    modal_and_js = modal_and_js.replace('🌿 *¡HOLA WORLD TV! Deseo realizar mi pedido Contraentrega de AMALAKI:*', '🍓 *¡HOLA WORLD TV! Deseo realizar mi pedido Contraentrega de GAMAKY (Amalaki Frutos Rojos):*')
else:
    modal_and_js = ""

full_snippet = "\n\n".join(compiled_body) + "\n\n" + modal_and_js

with open("shopify-theme/snippets/landing-amalaki.liquid", "w", encoding="utf-8") as f:
    f.write(full_snippet.strip() + "\n")

print(f"Recompiled landing-amalaki.liquid ({len(full_snippet)} bytes)!")
