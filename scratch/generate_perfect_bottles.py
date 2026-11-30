from PIL import Image, ImageDraw, ImageFilter

# 1. Load clean bottle
b_raw = Image.open('assets/cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png')
# Crop tightly: bottle is (177, 29, 321, 413)
b = b_raw.crop((177, 29, 321, 413))
bw, bh = b.size
print("Base bottle size:", bw, bh)

# Target dimensions:
# We want crisp, perfectly proportioned images on a 600x450 canvas (supersampled 2x: 1200x900)
SCALE = 2
CW = 600 * SCALE
CH = 450 * SCALE

# Make bottle height 300px (600px at 2x) on a 450px canvas -> 66% canvas height, leaving 75px (at 1x) top and bottom padding!
TARGET_H = 300 * SCALE
TARGET_W = int(bw * (TARGET_H / bh))

b_scaled = b.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
bsw, bsh = b_scaled.size
print("Scaled bottle size:", bsw, bsh)

BASELINE_Y = int(370 * SCALE)

def make_shadow(w, h):
    s = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.ellipse([int(w * 0.05), int(h * 0.15), int(w * 0.95), int(h * 0.85)], fill=(15, 23, 42, 60))
    return s.filter(ImageFilter.GaussianBlur(int(5 * SCALE)))

shadow = make_shadow(int(bsw * 1.05), int(22 * SCALE))
sw_w, sw_h = shadow.size

# ========================================================
# PKG 1: 1 FRASCO (Perfectamente centrado con sombra)
# ========================================================
c1 = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
c1_x = (CW - bsw) // 2
c1_y = BASELINE_Y - bsh

# Sombra suave de contacto
c1.paste(shadow, (c1_x + (bsw - sw_w)//2, BASELINE_Y - int(8 * SCALE)), shadow)
# Botella
c1.paste(b_scaled, (c1_x, c1_y), b_scaled)

c1_out = c1.resize((600, 450), Image.Resampling.LANCZOS)
c1_out.save('scratch/cloruro_pkg_1_perfect.png')
print("Saved PKG 1")

# ========================================================
# PKG 2: 2 FRASCOS (DUO PERFECTO, AMBAS BOTELLAS VISIBLES)
# ========================================================
c2 = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
# Let's place bottle 1 on left, bottle 2 on right with ~30% overlap
# Total width will be bsw + bsw * 0.65 = 1.65 * bsw
overlap_offset = int(bsw * 0.62)
c2_left_x = (CW - (bsw + overlap_offset)) // 2
c2_right_x = c2_left_x + overlap_offset

# Left bottle (slightly back, resting 4px higher)
c2_left_y = BASELINE_Y - bsh - int(6 * SCALE)
c2.paste(shadow, (c2_left_x + (bsw - sw_w)//2, BASELINE_Y - int(12 * SCALE)), shadow)
c2.paste(b_scaled, (c2_left_x, c2_left_y), b_scaled)

# Right bottle (in front, full glory)
c2_right_y = BASELINE_Y - bsh
c2.paste(shadow, (c2_right_x + (bsw - sw_w)//2, BASELINE_Y - int(8 * SCALE)), shadow)
# Drop shadow onto left bottle
cast_mask = b_scaled.split()[-1].filter(ImageFilter.GaussianBlur(int(8 * SCALE)))
cast_layer = Image.new('RGBA', (bsw, bsh), (0, 0, 0, 45))
c2.paste(cast_layer, (c2_right_x - int(12 * SCALE), c2_right_y), cast_mask)
c2.paste(b_scaled, (c2_right_x, c2_right_y), b_scaled)

c2_out = c2.resize((600, 450), Image.Resampling.LANCZOS)
c2_out.save('scratch/cloruro_pkg_2_perfect.png')
print("Saved PKG 2")

# ========================================================
# PKG 3: 3 FRASCOS (TRIO ARMONIOSO Y COMPLETO)
# ========================================================
c3 = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
# Left, Right, Center (Center in foreground)
trio_spread = int(bsw * 0.68)
c3_center_x = (CW - bsw) // 2
c3_left_x = c3_center_x - trio_spread
c3_right_x = c3_center_x + trio_spread

back_y = BASELINE_Y - bsh - int(8 * SCALE)
front_y = BASELINE_Y - bsh

# Left & Right shadows & bottles
c3.paste(shadow, (c3_left_x + (bsw - sw_w)//2, BASELINE_Y - int(14 * SCALE)), shadow)
c3.paste(shadow, (c3_right_x + (bsw - sw_w)//2, BASELINE_Y - int(14 * SCALE)), shadow)
c3.paste(b_scaled, (c3_left_x, back_y), b_scaled)
c3.paste(b_scaled, (c3_right_x, back_y), b_scaled)

# Center bottle shadow & cast shadow
c3.paste(shadow, (c3_center_x + (bsw - sw_w)//2, BASELINE_Y - int(8 * SCALE)), shadow)
c3.paste(cast_layer, (c3_center_x - int(10 * SCALE), front_y), cast_mask)
c3.paste(cast_layer, (c3_center_x + int(10 * SCALE), front_y), cast_mask)
c3.paste(b_scaled, (c3_center_x, front_y), b_scaled)

c3_out = c3.resize((600, 450), Image.Resampling.LANCZOS)
c3_out.save('scratch/cloruro_pkg_3_perfect.png')
print("Saved PKG 3")

