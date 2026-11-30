import json, re, os

# 1. Load parsed sections and styles
with open("scratch/blueline_parsed_sections.json", "r", encoding="utf-8") as f:
    parsed = json.load(f)

with open("scratch/blueline_styles.css", "r", encoding="utf-8") as f:
    blueline_css = f.read()

def clean_anim_styles(html):
    # Remove inline opacities and zero-scales from Nuxt/Motion animations
    html = re.sub(r'style="[^"]*opacity:\s*0[^"]*"', '', html)
    html = re.sub(r'style="[^"]*transform:\s*scale\(0\)[^"]*"', '', html)
    html = re.sub(r'style="[^"]*translateY\([^)]+\)[^"]*"', '', html)
    html = re.sub(r'style="[^"]*translateX\([^)]+\)[^"]*"', '', html)
    return html

def build_landing(is_liquid=True):
    def asset(name):
        if is_liquid:
            return "{{ '" + name + "' | asset_url }}"
        else:
            return "shopify-theme/assets/" + name

    logo_url = asset("logo-trimmed.png")
    banner_url = asset("colasteel_banner_hero.png")
    pkg1_url = asset("cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png")
    pkg2_url = asset("cloruroX2.png")
    pkg3_url = asset("cloruroX3.png")

    img_cloruro = asset("cloruro.png")
    img_colageno = asset("colageno.png")
    img_complejob = asset("complejoB.png")
    img_extracto = asset("extractodete.png")
    img_uva = asset("uba.png")

    # Header
    header_html = f"""
<div class="overflow-hidden bg-brand py-2 text-xs font-bold tracking-wide text-primary-foreground sm:text-sm">
  <div class="flex w-max animate-marquee whitespace-nowrap [--marquee-dur:45s] gap-8">
    <span>🚚 ENVÍO GRATIS A TODA COLOMBIA</span>
    <span>🛡️ COMPRA 100% SEGURA · PAGO CONTRA ENTREGA</span>
    <span>✨ FÓRMULA LÍQUIDA DE RÁPIDA ABSORCIÓN</span>
    <span>🏆 REGISTRO SANITARIO INVIMA OFICIAL</span>
    <span>🚚 ENVÍO GRATIS A TODA COLOMBIA</span>
    <span>🛡️ COMPRA 100% SEGURA · PAGO CONTRA ENTREGA</span>
  </div>
</div>
<header class="sticky top-0 z-40 h-14 border-b border-on-dark/8 bg-noche transition-transform duration-300 md:h-16">
  <div class="mx-auto flex h-full max-w-6xl items-center justify-center px-4">
    <img src="{logo_url}" alt="World TV Colombia" class="h-8 md:h-9 w-auto object-contain mx-auto" style="max-height: 38px !important; width: auto !important; display: block;">
  </div>
</header>
"""

    # Section 0: Hero
    sec0_raw = clean_anim_styles(parsed["sections"][0]["html"])
    # Replace Hero Image with User's Banner
    sec0 = re.sub(
        r'<div data-testid="hero-image"[^>]*>.*?</div>',
        f'<div data-testid="hero-image" class="min-w-0 self-start md:sticky md:top-20"><div class="relative overflow-hidden rounded-3xl shadow-glow"><img src="{banner_url}" alt="Colasteel Cloruro de Magnesio" width="1200" height="1200" fetchpriority="high" class="mx-auto aspect-square w-full max-w-[460px] rounded-3xl object-cover md:max-w-none"></div></div>',
        sec0_raw,
        flags=re.DOTALL
    )

    # Replace texts in Hero
    sec0 = sec0.replace("RSA-0089-2025", "RSA-0012879-2021")
    sec0 = sec0.replace("7.492 opiniones", "12.450 opiniones")
    sec0 = sec0.replace("el jarabe con colágeno hidrolizado que acompaña tus articulaciones todos los días", "la fórmula líquida con Cloruro de Magnesio y Colágeno que acompaña tus articulaciones todos los días")
    sec0 = sec0.replace("Colágeno hidrolizado 100% líquido que acompaña tus articulaciones todos los días", "Bebida funcional líquida con Cloruro de Magnesio, Colágeno y Complejo B para aliviar rigidez y regenerar cartílagos.")
    sec0 = sec0.replace("Natural, endulzado con yacón", "Sabor a Uva, sin azúcar añadida")
    sec0 = sec0.replace("$50.000", "$101.031")
    sec0 = sec0.replace("$77.900", "$127.500")
    sec0 = sec0.replace("-36%", "-21%")
    sec0 = sec0.replace("$27.900", "$26.469")
    sec0 = re.sub(r'<button [^>]*>', '<button type="button" onclick="openOrderModal(2)" class="cursor-pointer focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:cursor-not-allowed [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0 inline-flex h-auto min-h-14 w-full items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-3 py-4 text-center font-display text-[14px] font-extrabold uppercase text-cta-foreground shadow-cta transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] sm:text-lg shine animate-wiggle md:max-w-none">', sec0)

    # Section 1: Por qué somos tu mejor opción
    sec1 = clean_anim_styles(parsed["sections"][1]["html"])
    sec1 = sec1.replace("CONFIANZA BLUE LINE", "CALIDAD Y CONFIANZA")
    sec1 = sec1.replace("Blue Line es", "Colasteel es")
    sec1 = sec1.replace("Blue Line líquido", "Colasteel líquido")
    sec1 = sec1.replace("RSA-0089-2025", "RSA-0012879-2021")

    # Section 2: Te pasa esto
    sec2 = clean_anim_styles(parsed["sections"][2]["html"])
    sec2 = sec2.replace("Sin Blue Line", "Sin Colasteel")
    sec2 = sec2.replace("Con Blue Line", "Con Colasteel")
    sec2 = sec2.replace("Blue Line fue creado", "Colasteel fue creado")

    # Section 3: Vuelve a disfrutar cada paso
    sec3 = clean_anim_styles(parsed["sections"][3]["html"])
    sec3 = sec3.replace("su jarabe Blue Line", "Colasteel")
    sec3 = sec3.replace("QUIERO BLUE LINE", "QUIERO COLASTEEL AHORA")
    sec3 = re.sub(r'<button class="[^"]*cursor-pointer[^"]*"', '<button type="button" onclick="openOrderModal(2)" class="cursor-pointer inline-flex h-auto min-h-14 w-full items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-3 py-4 text-center font-display text-[14px] font-extrabold uppercase text-cta-foreground shadow-cta transition-transform hover:scale-[1.02] active:scale-[0.98] sm:text-lg shine md:max-w-md"', sec3)
    # Replace image with a clean lifestyle or colasteel image
    sec3 = re.sub(r'src="/__l5e/assets-v1/[^"]*"', f'src="{banner_url}"', sec3)

    # Section 4: Ingredientes (5 ingredientes de Colasteel)
    sec4 = f"""
<section data-testid="ingredients" class="bg-noche py-16 md:py-24">
  <div class="mx-auto max-w-6xl px-4">
    <div class="mx-auto mb-12 max-w-3xl text-center">
      <p class="eyebrow mb-4">COMPOSICIÓN DE ÉLITE</p>
      <h2 class="break-words text-[30px] font-extrabold leading-[1.15] md:text-5xl text-on-dark">
        Lo que hay en <span class="text-gradient">cada cucharada</span>
      </h2>
      <p class="mt-4 text-lg text-on-dark-muted">
        5 ingredientes de alto poder funcional combinados en sinergia líquida para nutrir tus articulaciones desde el primer día.
      </p>
    </div>
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <!-- 1 -->
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="{img_cloruro}" alt="Cloruro de Magnesio" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Cloruro de Magnesio</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Mineral iónico de rápida absorción que fija el calcio en los huesos, relaja las fibras musculares y calma la rigidez y calambres.</p>
      </div>
      <!-- 2 -->
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="{img_colageno}" alt="Colágeno Hidrolizado" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Colágeno Hidrolizado</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Proteína biodisponible que promueve la elasticidad, amortiguación y regeneración natural de cartílagos, tendones y ligamentos.</p>
      </div>
      <!-- 3 -->
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="{img_complejob}" alt="Complejo B" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Complejo B (B1, B2, B6, B12)</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Sinergia vitamínica que cuida y desinflama las terminaciones nerviosas, reduce el cansancio y apoya el metabolismo celular.</p>
      </div>
      <!-- 4 -->
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="{img_extracto}" alt="Extracto de Té Verde" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Extracto de Té Verde</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Poderoso fitonutriente antioxidante que neutraliza los radicales libres y protege las articulaciones frente al desgaste celular.</p>
      </div>
      <!-- 5 -->
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft sm:col-span-2 lg:col-span-1">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="{img_uva}" alt="Delicioso Sabor a Uva" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Delicioso Sabor a Uva Natural</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Agradable y refrescante. Cero sabor amargo a medicina, cero polvos que se apelmazan y sin maltratar tu estómago.</p>
      </div>
    </div>
  </div>
</section>
"""

    # Section 5: Cómo se toma
    sec5 = clean_anim_styles(parsed["sections"][5]["html"])
    sec5 = sec5.replace("jarabe Blue Line", "Colasteel Líquido")
    sec5 = sec5.replace("Al ser colágeno líquido se mezcla fácil", "Al ser fórmula líquida con cloruro y colágeno se asimila al 98%")

    # Section 6: Evolución
    sec6 = clean_anim_styles(parsed["sections"][6]["html"])
    sec6 = sec6.replace("Blue Line", "Colasteel")

    # Section 7: Pricing / Combos
    sec7 = f"""
<section data-testid="pricing" class="bg-ice py-16 md:py-24">
  <div class="mx-auto max-w-6xl px-4">
    <div class="mx-auto mb-12 max-w-3xl text-center">
      <p class="eyebrow mb-4">AHORRO POR COMBO</p>
      <h2 class="break-words text-[30px] font-extrabold leading-[1.15] md:text-5xl text-navy">
        Mientras más llevas, <span class="text-gradient">menos pagas</span> por frasco
      </h2>
      <p class="mt-4 text-lg text-muted-foreground">Todos los paquetes incluyen Envío Gratis a Colombia y Pago Contra Entrega en efectivo.</p>
    </div>
    
    <div class="grid grid-cols-1 gap-6 md:grid-cols-3">
      <!-- 1 Frasco -->
      <div class="relative flex flex-col rounded-3xl bg-card p-6 shadow-soft border border-border">
        <span class="inline-block self-start rounded-full bg-muted px-3 py-1 text-xs font-bold text-muted-foreground uppercase tracking-wider mb-4">Tratamiento Básico</span>
        <h3 class="font-display text-2xl font-extrabold text-navy">1 Frasco Colasteel</h3>
        <p class="text-sm text-muted-foreground">Tratamiento para 20 días (500 ml)</p>
        <div class="my-6 flex h-44 items-center justify-center">
          <img src="{pkg1_url}" alt="1 Frasco Colasteel" class="max-h-40 w-auto object-contain">
        </div>
        <div class="mt-auto">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-extrabold text-navy">$101.031</span>
            <span class="text-sm font-medium text-muted-foreground line-through">$127.500</span>
          </div>
          <p class="text-xs font-semibold text-cta-dark mt-1">Envío Gratis Incluido</p>
          <button type="button" onclick="openOrderModal(1)" class="mt-4 w-full rounded-2xl bg-navy py-3.5 text-center font-display text-sm font-extrabold uppercase text-white shadow-soft transition-transform hover:scale-[1.02] active:scale-[0.98]">
            Pedir 1 Frasco
          </button>
        </div>
      </div>

      <!-- 2 Frascos (Destacado) -->
      <div class="relative flex flex-col rounded-3xl bg-card p-6 shadow-glow border-2 border-brand scale-100 md:scale-105 z-10">
        <div class="absolute -top-3.5 left-1/2 -translate-x-1/2 rounded-full bg-cta-gradient px-4 py-1 text-xs font-extrabold uppercase tracking-wider text-white shadow-md">
          🔥 MÁS VENDIDO · 40 DÍAS
        </div>
        <span class="inline-block self-start rounded-full bg-brand/10 px-3 py-1 text-xs font-bold text-brand uppercase tracking-wider mb-4">Recomendado</span>
        <h3 class="font-display text-2xl font-extrabold text-navy">Paquete x 2 Frascos</h3>
        <p class="text-sm text-muted-foreground">Tratamiento para 40 días ($89.900 c/u)</p>
        <div class="my-6 flex h-44 items-center justify-center">
          <img src="{pkg2_url}" alt="Paquete 2 Frascos Colasteel" class="max-h-40 w-auto object-contain">
        </div>
        <div class="mt-auto">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-extrabold text-brand">$179.800</span>
            <span class="text-sm font-medium text-muted-foreground line-through">$202.062</span>
          </div>
          <p class="text-xs font-bold text-cta-dark mt-1">¡Ahorras $22.262 + Envío Gratis!</p>
          <button type="button" onclick="openOrderModal(2)" class="mt-4 w-full rounded-2xl bg-cta-gradient py-4 text-center font-display text-sm font-extrabold uppercase text-white shadow-cta transition-transform hover:scale-[1.02] active:scale-[0.98]">
            Quiero el Paquete x 2
          </button>
        </div>
      </div>

      <!-- 3 Frascos -->
      <div class="relative flex flex-col rounded-3xl bg-card p-6 shadow-soft border border-border">
        <span class="inline-block self-start rounded-full bg-emerald-100 px-3 py-1 text-xs font-bold text-emerald-800 uppercase tracking-wider mb-4">Máximo Ahorro</span>
        <h3 class="font-display text-2xl font-extrabold text-navy">Paquete x 3 Frascos</h3>
        <p class="text-sm text-muted-foreground">Tratamiento para 60 días ($73.750 c/u)</p>
        <div class="my-6 flex h-44 items-center justify-center">
          <img src="{pkg3_url}" alt="Paquete 3 Frascos Colasteel" class="max-h-40 w-auto object-contain">
        </div>
        <div class="mt-auto">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-extrabold text-navy">$221.250</span>
            <span class="text-sm font-medium text-muted-foreground line-through">$303.093</span>
          </div>
          <p class="text-xs font-semibold text-emerald-600 mt-1">¡Ahorras $81.843 + Envío Gratis!</p>
          <button type="button" onclick="openOrderModal(3)" class="mt-4 w-full rounded-2xl bg-navy py-3.5 text-center font-display text-sm font-extrabold uppercase text-white shadow-soft transition-transform hover:scale-[1.02] active:scale-[0.98]">
            Pedir el Paquete x 3
          </button>
        </div>
      </div>
    </div>
  </div>
</section>
"""

    # Section 8: Testimonios
    sec8 = clean_anim_styles(parsed["sections"][8]["html"])
    sec8 = sec8.replace("Blue Line", "Colasteel")
    sec8 = sec8.replace("jarabe", "fórmula líquida")

    # Section 9: Comparativa
    sec9 = clean_anim_styles(parsed["sections"][9]["html"])
    sec9 = sec9.replace("¿Por qué Blue Line y no cápsulas comunes?", "¿Por qué Colasteel y no cápsulas comunes?")
    sec9 = sec9.replace(">Blue Line<", ">Colasteel Líquido<")
    sec9 = sec9.replace("7 activos en una sola toma", "5 activos esenciales en una sola toma")
    sec9 = sec9.replace("Endulzado natural con yacón", "Delicioso sabor natural a uva, sin azúcar")
    sec9 = sec9.replace("Registro INVIMA", "Registro INVIMA RSA-0012879-2021")

    # Section 10: Garantía y Envío
    sec10 = clean_anim_styles(parsed["sections"][10]["html"])
    sec10 = sec10.replace("Blue Line", "Colasteel")

    # Section 11: FAQ
    sec11 = clean_anim_styles(parsed["sections"][11]["html"])
    sec11 = sec11.replace("Blue Line", "Colasteel")
    sec11 = sec11.replace("RSA-0089-2025", "RSA-0012879-2021")
    sec11 = sec11.replace("jarabe", "fórmula líquida")

    # Section 12: Banner Final CTA
    sec12 = clean_anim_styles(parsed["sections"][12]["html"])
    sec12 = sec12.replace("QUIERO PROBAR BLUE LINE", "QUIERO COLASTEEL AHORA")
    sec12 = sec12.replace("Blue Line", "Colasteel")
    sec12 = re.sub(r'<button class="[^"]*cursor-pointer[^"]*"', '<button type="button" onclick="openOrderModal(2)" class="cursor-pointer inline-flex h-auto min-h-14 w-full items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-3 py-4 text-center font-display text-[14px] font-extrabold uppercase text-cta-foreground shadow-cta transition-transform hover:scale-[1.02] active:scale-[0.98] sm:text-lg shine md:max-w-md"', sec12)

    # Footer
    footer_html = f"""
<footer class="border-t border-on-dark/10 bg-noche px-4 py-12 text-center">
  <img src="{logo_url}" alt="World TV Colombia" class="w-auto object-contain mx-auto h-10" style="max-height: 40px !important;">
  <p class="mx-auto mt-6 max-w-2xl text-xs leading-relaxed text-on-dark-muted">
    World TV Colombia · Registro Sanitario INVIMA RSA-0012879-2021.<br>
    Este producto es un suplemento dietario, no es un medicamento y no suple una alimentación equilibrada.<br>
    Despachos seguros a toda Colombia con pago contra entrega en efectivo.
  </p>
  <p class="mt-4 text-xs text-on-dark-muted/60">
    © 2026 World TV Colombia. Todos los derechos reservados.
  </p>
</footer>
"""

    # Sticky Bottom Bar
    sticky_html = f"""
<div id="csStickyBar" class="fixed bottom-0 left-0 right-0 z-50 flex items-center justify-between border-t border-on-dark/10 bg-noche/95 px-4 py-3 backdrop-blur-md">
  <div class="flex flex-col">
    <span class="text-[11px] font-semibold uppercase text-cyan">Envío Gratis a Colombia</span>
    <span id="stickyBarPrice" class="font-display text-lg font-extrabold text-white">$179.800 COP</span>
  </div>
  <button type="button" onclick="openOrderModal(2)" class="cursor-pointer inline-flex items-center gap-2 rounded-xl bg-cta-gradient px-5 py-2.5 font-display text-sm font-extrabold uppercase text-white shadow-cta transition-transform hover:scale-105 active:scale-95">
    Pedir Contra Entrega →
  </button>
</div>
"""

    # Interactive Order Modal
    modal_html = f"""
<div id="csOrderModal" class="hidden fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/75 backdrop-blur-sm">
  <div class="relative w-full max-w-md rounded-3xl bg-noche border border-on-dark/15 p-6 shadow-2xl text-white max-h-[90vh] overflow-y-auto">
    <button type="button" onclick="closeOrderModal()" class="absolute top-4 right-4 text-gray-400 hover:text-white text-2xl font-bold leading-none">&times;</button>
    <div class="text-center mb-4">
      <img src="{logo_url}" alt="World TV" class="h-8 mx-auto object-contain mb-2" style="max-height: 32px !important;">
      <h3 class="font-display text-lg font-bold">Completa tu orden contraentrega</h3>
      <p class="text-xs text-cyan">🚚 Envío Gratis a Colombia · Pagas al recibir en efectivo</p>
    </div>

    <!-- Package options -->
    <div class="space-y-2 mb-4">
      <div class="cs-mod-pkg flex items-center justify-between p-3 rounded-xl border border-on-dark/15 cursor-pointer bg-on-dark/5" data-pkg="1" onclick="modalSelectPkg(1)">
        <div class="flex items-center gap-2.5">
          <span class="cs-mod-radio size-4 rounded-full border border-on-dark/40 flex items-center justify-center"></span>
          <span class="text-xs font-bold">1 Frasco Colasteel (500 ml)</span>
        </div>
        <span class="text-xs font-extrabold text-white">$101.031</span>
      </div>

      <div class="cs-mod-pkg selected flex items-center justify-between p-3 rounded-xl border-2 border-brand cursor-pointer bg-brand/10" data-pkg="2" onclick="modalSelectPkg(2)">
        <div class="flex items-center gap-2.5">
          <span class="cs-mod-radio checked size-4 rounded-full border border-brand bg-brand flex items-center justify-center"></span>
          <div>
            <span class="text-xs font-bold block">Paquete x 2 Frascos</span>
            <span class="text-[10px] text-cyan font-semibold">MÁS VENDIDO · Ahorras $22.262</span>
          </div>
        </div>
        <span class="text-xs font-extrabold text-brand">$179.800</span>
      </div>

      <div class="cs-mod-pkg flex items-center justify-between p-3 rounded-xl border border-on-dark/15 cursor-pointer bg-on-dark/5" data-pkg="3" onclick="modalSelectPkg(3)">
        <div class="flex items-center gap-2.5">
          <span class="cs-mod-radio size-4 rounded-full border border-on-dark/40 flex items-center justify-center"></span>
          <div>
            <span class="text-xs font-bold block">Paquete x 3 Frascos</span>
            <span class="text-[10px] text-emerald-400 font-semibold">MÁXIMO AHORRO · Ahorras $81.843</span>
          </div>
        </div>
        <span class="text-xs font-extrabold text-white">$221.250</span>
      </div>
    </div>

    <!-- Form -->
    <form id="csOrderForm" onsubmit="handleModalSubmit(event)" class="space-y-3 text-left">
      <div>
        <label class="block text-[11px] font-bold text-on-dark-muted uppercase mb-1">Nombre y Apellido *</label>
        <input type="text" id="csName" required placeholder="Ej: Marcela Gómez" class="w-full rounded-xl border border-on-dark/20 bg-on-dark/10 px-3 py-2 text-sm text-white focus:outline-none focus:border-cyan">
      </div>
      <div>
        <label class="block text-[11px] font-bold text-on-dark-muted uppercase mb-1">Teléfono WhatsApp *</label>
        <input type="tel" id="csPhone" required placeholder="Ej: 310 123 4567" class="w-full rounded-xl border border-on-dark/20 bg-on-dark/10 px-3 py-2 text-sm text-white focus:outline-none focus:border-cyan">
      </div>
      <div>
        <label class="block text-[11px] font-bold text-on-dark-muted uppercase mb-1">Dirección y Barrio *</label>
        <input type="text" id="csAddress" required placeholder="Ej: Cra 15 # 85-20 Apto 402, Barrio El Poblado" class="w-full rounded-xl border border-on-dark/20 bg-on-dark/10 px-3 py-2 text-sm text-white focus:outline-none focus:border-cyan">
      </div>
      <div class="grid grid-cols-2 gap-2">
        <div>
          <label class="block text-[11px] font-bold text-on-dark-muted uppercase mb-1">Departamento *</label>
          <select id="csDepto" required onchange="handleDeptoChange(this.value)" class="w-full rounded-xl border border-on-dark/20 bg-noche px-2 py-2 text-xs text-white focus:outline-none focus:border-cyan">
            <option value="">Selecciona...</option>
            <option value="ANT">Antioquia</option>
            <option value="BOG">Bogotá D.C.</option>
            <option value="VAC">Valle del Cauca</option>
            <option value="ATL">Atlántico</option>
            <option value="SAN">Santander</option>
            <option value="CUN">Cundinamarca</option>
            <option value="BOL">Bolívar</option>
            <option value="CAL">Caldas</option>
            <option value="RIS">Risaralda</option>
            <option value="QUI">Quindío</option>
            <option value="TOL">Tolima</option>
            <option value="HUI">Huila</option>
            <option value="MET">Meta</option>
            <option value="COR">Córdoba</option>
            <option value="MAG">Magdalena</option>
            <option value="CES">Cesar</option>
            <option value="NAR">Nariño</option>
            <option value="CAU">Cauca</option>
            <option value="BOY">Boyacá</option>
            <option value="NSA">Norte de Santander</option>
          </select>
        </div>
        <div>
          <label class="block text-[11px] font-bold text-on-dark-muted uppercase mb-1">Ciudad *</label>
          <select id="csCity" required disabled class="w-full rounded-xl border border-on-dark/20 bg-noche px-2 py-2 text-xs text-white focus:outline-none focus:border-cyan opacity-50">
            <option value="">Primero depto</option>
          </select>
        </div>
      </div>
      <div class="p-2.5 rounded-xl bg-on-dark/5 border border-on-dark/10 text-[11px] text-cyan">
        💵 <strong>Pago Seguro:</strong> Pagas en efectivo al repartidor cuando recibas tu pedido en la puerta de tu casa.
      </div>
      <button type="submit" id="csSubmitBtn" class="cursor-pointer w-full rounded-2xl bg-cta-gradient py-3.5 text-center font-display text-sm font-extrabold uppercase text-white shadow-cta transition-transform hover:scale-[1.02] active:scale-[0.98]">
        🚚 Confirmar Pedido Contraentrega - $179.800 COP
      </button>
    </form>
  </div>
</div>

<script>
(function() {{
  var packages = {{
    1: {{ name: '1 Frasco Colasteel (500 ml)', price: '$101.031 COP' }},
    2: {{ name: 'Paquete x 2 Frascos Colasteel [MÁS VENDIDO]', price: '$179.800 COP' }},
    3: {{ name: 'Paquete x 3 Frascos Colasteel [MÁXIMO AHORRO]', price: '$221.250 COP' }}
  }};

  var currentPkg = 2;

  window.openOrderModal = function(pkgId) {{
    if (window.Shopify && window.Shopify.designMode) {{
      console.log('Modal deshabilitado en editor de Shopify para facilitar edición');
      return;
    }}
    var modal = document.getElementById('csOrderModal');
    if (modal) {{
      modal.classList.remove('hidden');
      document.body.style.overflow = 'hidden';
      if (pkgId) modalSelectPkg(pkgId);
    }}
  }};

  window.closeOrderModal = function() {{
    var modal = document.getElementById('csOrderModal');
    if (modal) {{
      modal.classList.add('hidden');
      document.body.style.overflow = '';
    }}
  }};

  window.modalSelectPkg = function(pkgId) {{
    currentPkg = pkgId;
    var pkgData = packages[pkgId] || packages[2];

    document.querySelectorAll('.cs-mod-pkg').forEach(function(el) {{
      var p = parseInt(el.getAttribute('data-pkg'));
      var radio = el.querySelector('.cs-mod-radio');
      if (p === pkgId) {{
        el.classList.add('selected', 'border-brand', 'bg-brand/10');
        el.classList.remove('border-on-dark/15', 'bg-on-dark/5');
        if (radio) {{
          radio.classList.add('checked', 'border-brand', 'bg-brand');
          radio.classList.remove('border-on-dark/40');
        }}
      }} else {{
        el.classList.remove('selected', 'border-brand', 'bg-brand/10');
        el.classList.add('border-on-dark/15', 'bg-on-dark/5');
        if (radio) {{
          radio.classList.remove('checked', 'border-brand', 'bg-brand');
          radio.classList.add('border-on-dark/40');
        }}
      }}
    }});

    var submitBtn = document.getElementById('csSubmitBtn');
    if (submitBtn) {{
      submitBtn.innerText = '🚚 Confirmar Pedido Contraentrega - ' + pkgData.price;
    }}

    var stPrice = document.getElementById('stickyBarPrice');
    if (stPrice) {{
      stPrice.innerText = pkgData.price;
    }}
  }};

  var ciudadesPorDepto = {{
    "ANT": ["Medellín", "Bello", "Itagüí", "Envigado", "Rionegro", "Apartadó", "Sabaneta", "Caldas"],
    "BOG": ["Bogotá D.C."],
    "VAC": ["Cali", "Buenaventura", "Palmira", "Tuluá", "Yumbo", "Cartago", "Buga", "Jamundí"],
    "ATL": ["Barranquilla", "Soledad", "Malambo", "Sabanalarga", "Baranoa", "Puerto Colombia"],
    "SAN": ["Bucaramanga", "Floridablanca", "Girón", "Piedecuesta", "Barrancabermeja", "San Gil"],
    "CUN": ["Soacha", "Chía", "Zipaquirá", "Facatativá", "Mosquera", "Madrid", "Funza", "Fusagasugá", "Girardot"],
    "BOL": ["Cartagena", "Magangué", "Turbaco", "Arjona", "El Carmen de Bolívar"],
    "CAL": ["Manizales", "La Dorada", "Villamaría", "Chinchiná", "Riosucio"],
    "RIS": ["Pereira", "Dosquebradas", "Santa Rosa de Cabal"],
    "QUI": ["Armenia", "Calarcá", "La Tebaida", "Montenegro", "Quimbaya"],
    "TOL": ["Ibagué", "Espinal", "Melgar", "Chaparral", "Líbano"],
    "HUI": ["Neiva", "Pitalito", "Garzón", "La Plata"],
    "MET": ["Villavicencio", "Acacías", "Granada", "Puerto López"],
    "COR": ["Montería", "Lorica", "Cereté", "Sahagún", "Montelíbano"],
    "MAG": ["Santa Marta", "Ciénaga", "Fundación", "El Banco", "Plato"],
    "CES": ["Valledupar", "Aguachica", "Agustín Codazzi", "Bosconia"],
    "NAR": ["Pasto", "Tumaco", "Ipiales", "Túquerres"],
    "CAU": ["Popayán", "Santander de Quilichao", "Puerto Tejada", "Patía"],
    "BOY": ["Tunja", "Duitama", "Sogamoso", "Chiquinquirá", "Paipa"],
    "NSA": ["Cúcuta", "Ocaña", "Villa del Rosario", "Los Patios", "Pamplona"]
  }};

  window.handleDeptoChange = function(depto) {{
    var citySelect = document.getElementById('csCity');
    if (!citySelect) return;
    citySelect.innerHTML = '';
    if (ciudadesPorDepto[depto]) {{
      citySelect.disabled = false;
      citySelect.classList.remove('opacity-50');
      ciudadesPorDepto[depto].forEach(function(c) {{
        var opt = document.createElement('option');
        opt.value = c;
        opt.textContent = c;
        citySelect.appendChild(opt);
      }});
    }} else {{
      citySelect.disabled = true;
      citySelect.classList.add('opacity-50');
      var defOpt = document.createElement('option');
      defOpt.value = '';
      defOpt.textContent = 'Primero depto';
      citySelect.appendChild(defOpt);
    }}
  }};

  window.handleModalSubmit = function(e) {{
    e.preventDefault();
    var name = document.getElementById('csName').value;
    var phone = document.getElementById('csPhone').value;
    var addr = document.getElementById('csAddress').value;
    var deptoEl = document.getElementById('csDepto');
    var depto = deptoEl.options[deptoEl.selectedIndex].text;
    var city = document.getElementById('csCity').value;
    var pkg = packages[currentPkg];

    if (!name || !phone || !addr || !city) {{
      alert('Por favor completa todos los campos requeridos (*)');
      return;
    }}

    var text = encodeURIComponent(
      '¡Hola World TV! 🌟 Quiero confirmar mi pedido contraentrega:\\n\\n' +
      '📦 *Producto:* ' + pkg.name + '\\n' +
      '💰 *Total a Pagar:* ' + pkg.price + ' (Envío Gratis)\\n\\n' +
      '👤 *Nombre:* ' + name + '\\n' +
      '📱 *Teléfono:* ' + phone + '\\n' +
      '📍 *Dirección:* ' + addr + '\\n' +
      '🏙️ *Ciudad/Dpto:* ' + city + ', ' + depto + '\\n\\n' +
      '✅ Confirmo que recibiré y pagaré en efectivo al repartidor.'
    );

    window.open('https://wa.me/573170662156?text=' + text, '_blank');
    closeOrderModal();
  }};

  // Accordion FAQ toggle logic
  document.addEventListener('click', function(e) {{
    var trigger = e.target.closest('button[data-state]');
    if (trigger) {{
      var state = trigger.getAttribute('data-state');
      var contentId = trigger.getAttribute('aria-controls');
      var content = contentId ? document.getElementById(contentId) : trigger.nextElementSibling;
      if (state === 'closed') {{
        trigger.setAttribute('data-state', 'open');
        if (content) content.removeAttribute('hidden');
      }} else {{
        trigger.setAttribute('data-state', 'closed');
        if (content) content.setAttribute('hidden', '');
      }}
    }}
    
    var modal = document.getElementById('csOrderModal');
    if (modal && e.target === modal) {{
      closeOrderModal();
    }}
  }});
}})();
</script>
"""

    return header_html + sec0 + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + sec7 + sec8 + sec9 + sec10 + sec11 + sec12 + footer_html + sticky_html + modal_html

# Write the exact compiled CSS
with open("shopify-theme/assets/landing-colasteel.css", "w", encoding="utf-8") as f:
    f.write(blueline_css)
with open("assets/landing-colasteel.css", "w", encoding="utf-8") as f:
    f.write(blueline_css)
print("Updated landing-colasteel.css with full Blue Line compiled CSS (102KB)")

# Write the Liquid snippet
liquid_snippet = """{% comment %}
  Colasteel® - Cloruro de Magnesio Líquido con Colágeno
  Réplica Exacta 1:1 de Blue Line Colombia
{% endcomment %}

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{ 'landing-colasteel.css' | asset_url }}">

<div class="blueline-scope overflow-x-clip font-sans text-foreground antialiased selection:bg-brand selection:text-white">
""" + build_landing(is_liquid=True) + "\n</div>"

with open("shopify-theme/snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
    f.write(liquid_snippet)
with open("snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
    f.write(liquid_snippet)
print("Updated landing-colasteel.liquid")

# Write local test HTML
local_html = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Colasteel® – Cloruro de Magnesio Líquido con Colágeno | World TV Colombia</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
""" + blueline_css + """
  </style>
</head>
<body class="overflow-x-clip font-sans text-foreground antialiased selection:bg-brand selection:text-white" style="margin: 0; padding: 0;">
""" + build_landing(is_liquid=False) + "\n</body>\n</html>"

with open("cloruro-de-magnesio.html", "w", encoding="utf-8") as f:
    f.write(local_html)
print("Updated local cloruro-de-magnesio.html")
print("ALL TRUE BLUELINE CLONE FILES GENERATED SUCCESSFULLY!")
