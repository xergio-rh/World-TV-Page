import json, os

os.chdir('/home/camper/Escritorio/World-TV-Page/shopify-theme')

# Fix index.json
d = json.load(open('templates/index.json'))
if 'button_text' in d['sections']['outlet_banner'].get('settings', {}):
    del d['sections']['outlet_banner']['settings']['button_text']
json.dump(d, open('templates/index.json', 'w'), indent=2)

# Fix hero-banner.liquid
content = open('sections/hero-banner.liquid', encoding='utf-8').read()
if '{%- else -%}' in content:
    idx = content.find('{%- else -%}')
    idx_end = content.find('{%- endif -%}', idx)
    content = content[:idx] + content[idx_end:]
    open('sections/hero-banner.liquid', 'w', encoding='utf-8').write(content)

print("Cleaned hero-banner fallback and index.json.")

