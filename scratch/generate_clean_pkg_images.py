from PIL import Image, ImageDraw, ImageFilter

# 1. Load clean single bottle
b_raw = Image.open('assets/cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png')
# Crop tightly to bottle
b = b_raw.crop((177, 29, 321, 413))
bw, bh = b.size
print("Single bottle cropped:", bw, bh)

# Round the bottom corners slightly so the base curves naturally
# Create rounded mask for bottle bottom
mask = b.split()[-1]
draw_mask = ImageDraw.Draw(mask)
# Soften bottom edge slightly
# We can blend a subtle contact shadow directly into the image canvas

# Scale 2x for supersampled rendering
SCALE = 2
b_hi = b.resize((bw * SCALE, bh * SCALE), Image.Resampling.LANCZOS)
bwh, bhh = b_hi.size

# Target canvas: 500 x 400 (at 2x: 1000 x 800)
CW = 500 * SCALE
CH = 400 * SCALE
BASELINE_Y = int(320 * SCALE)  # Gives 80px (at 1x: 40px) bottom padding!
# Bottle height scaled to fit comfortably: let's scale bottle so height is around 250px (at 1x)
TARGET_BOTTLE_H = int(250 * SCALE)
TARGET_BOTTLE_W = int(bw * (TARGET_BOTTLE_H / bh))
b_scaled = b.resize((TARGET_BOTTLE_W, TARGET_BOTTLE_H), Image.Resampling.LANCZOS)
bsw, bsh = b_scaled.size
print("Scaled bottle:", bsw, bsh)

def create_contact_shadow(width, height):
    # Elliptical soft contact shadow
    s = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.ellipse([int(width*0.05), int(height*0.2), int(width*0.95), int(height*0.8)], fill=(15, 23, 42, 75))
    return s.filter(ImageFilter.GaussianBlur(int(4 * SCALE)))

shadow_single = create_contact_shadow(int(bsw * 1.1), int(20 * SCALE))
ssw, ssh = shadow_single.size

# ==========================================
# 1. PKG 1: 1 BOTTLE CENTERED
# ==========================================
c1 = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
# Shadow
c1.paste(shadow_single, ((CW - ssw) // 2, BASELINE_Y - int(6 * SCALE)), shadow_single)
# Bottle
c1.paste(b_scaled, ((CW - bsw) // 2, BASELINE_Y - bsh), b_scaled)
c1_final = c1.resize((500, 400), Image.Resampling.LANCZOS)
c1_final.save('scratch/cloruro_pkg_1_new.png')
print("Saved scratch/cloruro_pkg_1_new.png")

# ==========================================
# 2. PKG 2: 2 BOTTLES BALANCED & CENTERED
# ==========================================
c2 = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
# Two bottles with slight overlap
spacing_x = int(bsw * 0.55)
left_x = (CW // 2) - spacing_x
right_x = (CW // 2) + spacing_x - bsw

# Back bottle shadow
c2.paste(shadow_single, (left_x + (bsw - ssw)//2, BASELINE_Y - int(10 * SCALE)), shadow_single)
# Back bottle (left, slightly behind and higher)
c2.paste(b_scaled, (left_x, BASELINE_Y - bsh - int(6 * SCALE)), b_scaled)

# Shadow cast by front bottle onto back bottle
cast_shadow = Image.new('RGBA', (bsw, bsh), (0, 0, 0, 50))
cast_mask = b_scaled.split()[-1].filter(ImageFilter.GaussianBlur(int(6 * SCALE)))
c2.paste(cast_shadow, (right_x - int(10 * SCALE), BASELINE_Y - bsh), cast_mask)

# Front bottle shadow
c2.paste(shadow_single, (right_x + (bsw - ssw)//2, BASELINE_Y - int(6 * SCALE)), shadow_single)
# Front bottle
c2.paste(b_scaled, (right_x, BASELINE_Y - bsh), b_scaled)

c2_final = c2.resize((500, 400), Image.Resampling.LANCZOS)
c2_final.save('scratch/cloruro_pkg_2_new.png')
print("Saved scratch/cloruro_pkg_2_new.png")

# ==========================================
# 3. PKG 3: 3 BOTTLES BALANCED & CENTERED
# ==========================================
c3 = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
# Left, Right, Center (Center in front)
offset_3 = int(bsw * 0.65)
b_left_x = (CW // 2) - offset_3 - (bsw // 2)
b_right_x = (CW // 2) + offset_3 - (bsw // 2)
b_center_x = (CW - bsw) // 2

# Left & Right back bottles shadows
c3.paste(shadow_single, (b_left_x + (bsw - ssw)//2, BASELINE_Y - int(10 * SCALE)), shadow_single)
c3.paste(shadow_single, (b_right_x + (bsw - ssw)//2, BASELINE_Y - int(10 * SCALE)), shadow_single)

# Left & Right back bottles
c3.paste(b_scaled, (b_left_x, BASELINE_Y - bsh - int(8 * SCALE)), b_scaled)
c3.paste(b_scaled, (b_right_x, BASELINE_Y - bsh - int(8 * SCALE)), b_scaled)

# Center front bottle shadow
c3.paste(shadow_single, (b_center_x + (bsw - ssw)//2, BASELINE_Y - int(6 * SCALE)), shadow_single)
# Center front bottle
c3.paste(b_scaled, (b_center_x, BASELINE_Y - bsh), b_scaled)

c3_final = c3.resize((500, 400), Image.Resampling.LANCZOS)
c3_final.save('scratch/cloruro_pkg_3_new.png')
print("Saved scratch/cloruro_pkg_3_new.png")

print("All 3 package images successfully created with natural shadows and generous padding!")

