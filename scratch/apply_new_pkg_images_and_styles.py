import shutil

# 1. Copy new images
shutil.copy('scratch/cloruro_pkg_1_new.png', 'assets/cloruro_pkg_1.png')
shutil.copy('scratch/cloruro_pkg_2_new.png', 'assets/cloruro_pkg_2.png')
shutil.copy('scratch/cloruro_pkg_3_new.png', 'assets/cloruro_pkg_3.png')
shutil.copy('scratch/cloruro_pkg_1_new.png', 'shopify-theme/assets/cloruro_pkg_1.png')
shutil.copy('scratch/cloruro_pkg_2_new.png', 'shopify-theme/assets/cloruro_pkg_2.png')
shutil.copy('scratch/cloruro_pkg_3_new.png', 'shopify-theme/assets/cloruro_pkg_3.png')
print("Copied new package images to assets and shopify-theme/assets!")

# 2. Update snippets/landing-colasteel.liquid to use h-40 and max-h-36 for balanced scale
with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace image containers in seccion-paquetes
content = content.replace('my-5 flex h-48 items-center justify-center', 'my-3 sm:my-4 flex h-36 sm:h-40 items-center justify-center')
content = content.replace('class="max-h-44 w-auto object-contain"', 'class="max-h-32 sm:max-h-36 w-auto object-contain"')

with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

with open('shopify-theme/snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated snippets/landing-colasteel.liquid with balanced image heights!")

