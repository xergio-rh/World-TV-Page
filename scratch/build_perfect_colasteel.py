import os
import json
import re

print("Starting generation of perfect Colasteel replica...")

# Read the blueline stylesheet
with open("scratch/blueline_styles.css", "r", encoding="utf-8") as f:
    blueline_css = f.read()

# Read the parsed sections
with open("scratch/blueline_parsed_sections.json", "r", encoding="utf-8") as f:
    parsed = json.load(f)

# Helper function to generate both Liquid version and Local HTML version
def generate_templates():
    # -------------------------------------------------------------
    # HERO SECTION (Section 0)
    # -------------------------------------------------------------
    hero = parsed["sections"][0]["html"]
    
    # Text replacements for Hero
    hero = re.sub(r'Blue Line jarabe con colágeno hidrolizado', 'Cloruro de Magnesio Líquido con Colágeno Colasteel', hero)
    hero = re.sub(r'Blue Line', 'Colasteel', hero)
    hero = re.sub(r'blue-line', 'colasteel', hero)
    hero = re.sub(r'jarabe con colágeno hidrolizado que acompaña tus articulaciones todos los días', 'fórmula líquida con Cloruro de Magnesio puro, Colágeno y Complejo B para el bienestar de tus articulaciones', hero)
    hero = re.sub(r'\$50\.000', '$101.031', hero)
    hero = re.sub(r'\$70\.000', '$127.500', hero)
    hero = re.sub(r'RSA-0089-2025', 'RSA-0012879-2021', hero)
    
    # -------------------------------------------------------------
    # SECTION 1: ¿Por qué somos tu mejor opción?
    # -------------------------------------------------------------
    sec1 = parsed["sections"][1]["html"]
    sec1 = re.sub(r'Blue Line', 'Colasteel', sec1)
    sec1 = re.sub(r'blue-line', 'colasteel', sec1)
    sec1 = re.sub(r'CONFIANZA BLUE LINE', 'MÁXIMA ABSORCIÓN LÍQUIDA', sec1)

    # -------------------------------------------------------------
    # SECTION 2: ¿Te pasa esto? (Dolor vs Solución)
    # -------------------------------------------------------------
    sec2 = parsed["sections"][2]["html"]
    sec2 = re.sub(r'Blue Line', 'Colasteel', sec2)
    sec2 = re.sub(r'blue-line', 'colasteel', sec2)

    # -------------------------------------------------------------
    # SECTION 3: Vuelve a disfrutar cada paso (Lifestyle / Movimiento)
    # -------------------------------------------------------------
    sec3 = parsed["sections"][3]["html"]
    sec3 = re.sub(r'Blue Line', 'Colasteel', sec3)
    sec3 = re.sub(r'blue-line', 'colasteel', sec3)

    # -------------------------------------------------------------
    # SECTION 4: INGREDIENTES REALES DE COLASTEEL (5 ACTIVOS)
    # -------------------------------------------------------------
    # Replace the whole ingredients grid with World TV's exact 5 ingredients
    sec4 = """
<section data-testid="ingredients" class="bg-noche py-16 md:py-24">
  <div class="mx-auto max-w-6xl px-4">
    <div class="mx-auto mb-10 max-w-3xl text-center">
      <p class="eyebrow mb-4">COMPOSICIÓN DE ÉLITE</p>
      <h2 class="break-words text-[30px] font-extrabold leading-[1.15] md:text-5xl text-on-dark">
        Lo que hay en <span class="text-gradient">cada cucharada</span>
      </h2>
      <p class="mx-auto mt-3 max-w-xl text-base md:text-lg text-on-dark-muted">
        5 ingredientes de alto poder funcional combinados en sinergia líquida para nutrir tus articulaciones desde el primer día.
      </p>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
      <!-- 1. Cloruro de Magnesio -->
      <div class="rounded-2xl border border-on-dark/15 bg-on-dark/[0.04] p-6 text-center hover:border-brand/40 transition-colors flex flex-col items-center">
        <div class="size-24 rounded-full bg-brand/10 p-2 mb-4 flex items-center justify-center">
          <img src="__IMG_CLORURO__" alt="Cloruro de Magnesio" class="size-20 object-contain drop-shadow-md">
        </div>
        <h3 class="text-lg font-bold text-on-dark mb-2">Cloruro de Magnesio</h3>
        <p class="text-sm text-on-dark-muted leading-relaxed">
          Mineral iónico de rápida absorción que fija el calcio en los huesos, relaja las fibras musculares y ayuda a calmar la rigidez y calambres.
        </p>
      </div>

      <!-- 2. Colágeno Hidrolizado -->
      <div class="rounded-2xl border border-on-dark/15 bg-on-dark/[0.04] p-6 text-center hover:border-brand/40 transition-colors flex flex-col items-center">
        <div class="size-24 rounded-full bg-cyan/10 p-2 mb-4 flex items-center justify-center">
          <img src="__IMG_COLAGENO__" alt="Colágeno Hidrolizado" class="size-20 object-contain drop-shadow-md">
        </div>
        <h3 class="text-lg font-bold text-on-dark mb-2">Colágeno Hidrolizado</h3>
        <p class="text-sm text-on-dark-muted leading-relaxed">
          Proteína biodisponible que promueve la elasticidad, amortiguación y regeneración natural de cartílagos, tendones y ligamentos.
        </p>
      </div>

      <!-- 3. Complejo B -->
      <div class="rounded-2xl border border-on-dark/15 bg-on-dark/[0.04] p-6 text-center hover:border-brand/40 transition-colors flex flex-col items-center">
        <div class="size-24 rounded-full bg-gold/10 p-2 mb-4 flex items-center justify-center">
          <img src="__IMG_COMPLEJOB__" alt="Complejo B" class="size-20 object-contain drop-shadow-md">
        </div>
        <h3 class="text-lg font-bold text-on-dark mb-2">Complejo B (B1, B2, B6, B12)</h3>
        <p class="text-sm text-on-dark-muted leading-relaxed">
          Sinergia vitamínica que cuida y desinflama las terminaciones nerviosas, reduce el cansancio y apoya el metabolismo celular.
        </p>
      </div>

      <!-- 4. Extracto de Té -->
      <div class="rounded-2xl border border-on-dark/15 bg-on-dark/[0.04] p-6 text-center hover:border-brand/40 transition-colors flex flex-col items-center">
        <div class="size-24 rounded-full bg-cta/10 p-2 mb-4 flex items-center justify-center">
          <img src="__IMG_EXTRACTODETE__" alt="Extracto de Té" class="size-20 object-contain drop-shadow-md">
        </div>
        <h3 class="text-lg font-bold text-on-dark mb-2">Extracto de Té</h3>
        <p class="text-sm text-on-dark-muted leading-relaxed">
          Poderoso fitonutriente antioxidante que neutraliza los radicales libres y protege las articulaciones frente al desgaste celular.
        </p>
      </div>

      <!-- 5. Sabor Natural a Uva -->
      <div class="rounded-2xl border border-on-dark/15 bg-on-dark/[0.04] p-6 text-center hover:border-brand/40 transition-colors flex flex-col items-center sm:col-span-2 lg:col-span-1">
        <div class="size-24 rounded-full bg-brand/10 p-2 mb-4 flex items-center justify-center">
          <img src="__IMG_UBA__" alt="Delicioso Sabor a Uva" class="size-20 object-contain drop-shadow-md">
        </div>
        <h3 class="text-lg font-bold text-on-dark mb-2">Delicioso Sabor a Uva</h3>
        <p class="text-sm text-on-dark-muted leading-relaxed">
          Agradable y refrescante. Cero sabor amargo a medicina, cero polvos que se apelmazan y sin maltratar tu estómago.
        </p>
      </div>
    </div>
  </div>
</section>
"""

    # -------------------------------------------------------------
    # SECTION 5: Cómo se toma
    # -------------------------------------------------------------
    sec5 = parsed["sections"][5]["html"]
    sec5 = re.sub(r'Blue Line', 'Colasteel', sec5)
    sec5 = re.sub(r'blue-line', 'colasteel', sec5)

    # -------------------------------------------------------------
    # SECTION 6: Así evoluciona tu experiencia
    # -------------------------------------------------------------
    sec6 = parsed["sections"][6]["html"]
    sec6 = re.sub(r'Blue Line', 'Colasteel', sec6)
    sec6 = re.sub(r'blue-line', 'colasteel', sec6)

    # -------------------------------------------------------------
    # SECTION 7: Mientras más llevas, menos pagas (COMBOS CON IMÁGENES PROVISIONALES)
    # -------------------------------------------------------------
    sec7 = """
<section class="bg-ice py-16 md:py-24">
  <div class="mx-auto max-w-6xl px-4">
    <div class="mx-auto mb-10 max-w-3xl text-center">
      <p class="eyebrow mb-4">PROMOCIÓN EXCLUSIVA</p>
      <h2 class="break-words text-[30px] font-extrabold leading-[1.15] md:text-5xl text-navy">
        Mientras más llevas, <span class="text-gradient">menos pagas</span> por frasco
      </h2>
      <p class="mx-auto mt-3 max-w-xl text-base md:text-lg text-muted-foreground">
        Aprovecha los descuentos por combo con envío 100% gratis a toda Colombia y pago contra entrega.
      </p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 items-stretch">
      <!-- 1 Frasco -->
      <div class="rounded-3xl border border-form-line bg-background p-6 shadow-sm hover:shadow-md transition-shadow flex flex-col justify-between">
        <div>
          <span class="inline-block rounded-full bg-muted px-3 py-1 text-xs font-bold text-muted-foreground mb-3">INICIAL</span>
          <h3 class="text-xl font-bold text-navy mb-1">1 Frasco Colasteel</h3>
          <p class="text-xs text-muted-foreground mb-4">Tratamiento para 20 días</p>
          <div class="relative h-48 w-full flex items-center justify-center p-2 mb-4 bg-muted/30 rounded-2xl">
            <img src="__IMG_CLORURO__" alt="1 Frasco Colasteel" class="max-h-40 w-auto object-contain">
          </div>
          <div class="mb-4">
            <div class="text-sm text-muted-foreground line-through">$127.500 COP</div>
            <div class="text-3xl font-extrabold text-navy">$101.031 COP</div>
            <div class="text-xs text-form-ok font-semibold mt-1">Envío Gratis Incluido</div>
          </div>
        </div>
        <button onclick="selectPackage(1); document.getElementById('orderModalOverlay').classList.remove('hidden');" class="w-full rounded-xl bg-navy py-3 text-sm font-bold text-white hover:bg-navy/90 transition-colors cursor-pointer">
          PEDIR 1 FRASCO
        </button>
      </div>

      <!-- 2 Frascos (Featured) -->
      <div class="rounded-3xl border-2 border-brand bg-gradient-to-b from-form-blue-soft/50 to-background p-6 shadow-xl relative flex flex-col justify-between">
        <span class="absolute -top-3.5 right-6 rounded-full bg-brand px-3 py-1 text-xs font-extrabold uppercase text-white tracking-wide shadow-md">
          MÁS VENDIDO · 40 DÍAS
        </span>
        <div>
          <span class="inline-block rounded-full bg-brand/20 px-3 py-1 text-xs font-bold text-brand mb-3">RECOMENDADO</span>
          <h3 class="text-xl font-bold text-navy mb-1">Paquete x 2 Frascos</h3>
          <p class="text-xs text-muted-foreground mb-4">Tratamiento 40 días ($89.900 c/u)</p>
          <div class="relative h-48 w-full flex items-center justify-center p-2 mb-4 bg-white/60 rounded-2xl">
            <img src="__IMG_CLORUROX2__" alt="2 Frascos Colasteel" class="max-h-40 w-auto object-contain">
          </div>
          <div class="mb-4">
            <div class="text-sm text-muted-foreground line-through">$202.062 COP</div>
            <div class="text-3xl font-extrabold text-brand">$179.800 COP</div>
            <div class="text-xs text-form-ok font-bold mt-1">¡Ahorras $22.262 COP + Envío Gratis!</div>
          </div>
        </div>
        <button onclick="selectPackage(2); document.getElementById('orderModalOverlay').classList.remove('hidden');" class="w-full rounded-xl bg-buy-gradient py-3.5 text-base font-bold text-white shadow-lg active:scale-98 transition-transform cursor-pointer shine animate-buy">
          QUIERO EL PAQUETE X 2
        </button>
      </div>

      <!-- 3 Frascos (Máximo Ahorro) -->
      <div class="rounded-3xl border border-form-line bg-background p-6 shadow-sm hover:shadow-md transition-shadow flex flex-col justify-between">
        <div>
          <span class="inline-block rounded-full bg-form-ok-soft px-3 py-1 text-xs font-bold text-form-ok mb-3">MÁXIMO AHORRO</span>
          <h3 class="text-xl font-bold text-navy mb-1">Paquete x 3 Frascos</h3>
          <p class="text-xs text-muted-foreground mb-4">Tratamiento 60 días ($73.750 c/u)</p>
          <div class="relative h-48 w-full flex items-center justify-center p-2 mb-4 bg-muted/30 rounded-2xl">
            <img src="__IMG_COLASTEEL3__" alt="3 Frascos Colasteel" class="max-h-40 w-auto object-contain">
          </div>
          <div class="mb-4">
            <div class="text-sm text-muted-foreground line-through">$303.093 COP</div>
            <div class="text-3xl font-extrabold text-navy">$221.250 COP</div>
            <div class="text-xs text-form-ok font-bold mt-1">¡Ahorras $81.843 COP + Envío Gratis!</div>
          </div>
        </div>
        <button onclick="selectPackage(3); document.getElementById('orderModalOverlay').classList.remove('hidden');" class="w-full rounded-xl bg-navy py-3 text-sm font-bold text-white hover:bg-navy/90 transition-colors cursor-pointer">
          PEDIR EL PAQUETE X 3
        </button>
      </div>
    </div>
  </div>
</section>
"""

    # -------------------------------------------------------------
    # SECTION 8: Testimonios
    # -------------------------------------------------------------
    sec8 = parsed["sections"][8]["html"]
    sec8 = re.sub(r'Blue Line', 'Colasteel', sec8)
    sec8 = re.sub(r'blue-line', 'colasteel', sec8)

    # -------------------------------------------------------------
    # SECTION 9: Comparativa
    # -------------------------------------------------------------
    sec9 = parsed["sections"][9]["html"]
    sec9 = re.sub(r'¿Por qué Blue Line y no cápsulas comunes\?', '¿Por qué Colasteel frente a otras opciones?', sec9)
    sec9 = re.sub(r'Blue Line', 'Colasteel', sec9)
    sec9 = re.sub(r'blue-line', 'colasteel', sec9)

    # -------------------------------------------------------------
    # SECTION 10: Garantía
    # -------------------------------------------------------------
    sec10 = parsed["sections"][10]["html"]
    sec10 = re.sub(r'Blue Line', 'Colasteel', sec10)
    sec10 = re.sub(r'blue-line', 'colasteel', sec10)

    # -------------------------------------------------------------
    # SECTION 11: FAQ
    # -------------------------------------------------------------
    sec11 = parsed["sections"][11]["html"]
    sec11 = re.sub(r'Blue Line', 'Colasteel', sec11)
    sec11 = re.sub(r'blue-line', 'colasteel', sec11)

    # -------------------------------------------------------------
    # SECTION 12: Final CTA
    # -------------------------------------------------------------
    sec12 = parsed["sections"][12]["html"]
    sec12 = re.sub(r'Blue Line', 'Colasteel', sec12)
    sec12 = re.sub(r'blue-line', 'colasteel', sec12)

    # -------------------------------------------------------------
    # HEADER & FOOTER
    # -------------------------------------------------------------
    header = """
<header class="sticky top-0 z-40 h-14 border-b border-on-dark/8 bg-noche transition-transform duration-300 md:h-16">
  <div class="mx-auto flex h-full max-w-6xl items-center justify-between px-4">
    <div class="flex items-center gap-2">
      <img src="__IMG_LOGO__" alt="World TV Colombia" class="h-8 md:h-10 w-auto object-contain">
    </div>
    <div class="hidden md:flex items-center gap-4 text-xs font-semibold text-on-dark-muted">
      <span class="inline-flex items-center gap-1.5">
        <svg class="size-4 text-cyan" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg> 
        Registro INVIMA RSA-0012879-2021
      </span>
      <span class="inline-flex items-center gap-1.5">
        <svg class="size-4 text-form-ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="1" y="3" width="15" height="13"/><polygon points="16 8 20 8 23 11 23 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg> 
        Pago Contra Entrega
      </span>
    </div>
    <button onclick="document.getElementById('orderModalOverlay').classList.remove('hidden');" class="rounded-full bg-buy-gradient px-4 py-2 text-xs md:text-sm font-bold text-white shadow-md active:scale-95 cursor-pointer shine">
      PEDIR AHORA
    </button>
  </div>
</header>
"""

    footer = """
<footer class="border-t border-on-dark/10 bg-noche px-4 py-12 text-center pb-24 md:pb-16">
  <img src="__IMG_LOGO__" alt="World TV Colombia" class="w-auto object-contain mx-auto h-10 mb-6">
  <p class="mx-auto max-w-2xl text-xs leading-relaxed text-on-dark-muted">
    Colasteel® es un suplemento dietario líquido a base de Cloruro de Magnesio, Colágeno Hidrolizado, Complejo B y Extracto de Té. Registro Sanitario INVIMA No. RSA-0012879-2021. Este producto no pretende diagnosticar, tratar, curar o prevenir ninguna enfermedad.
  </p>
  <div class="mt-6 flex flex-wrap justify-center gap-6 text-xs text-on-dark-muted">
    <span>© 2026 World TV Colombia · Todos los derechos reservados</span>
    <span>Línea Oficial: (+57) 317 066 2156</span>
  </div>
</footer>
"""

    # -------------------------------------------------------------
    # MODAL & STICKY BAR
    # -------------------------------------------------------------
    modal = """
<!-- RADIX DIALOG ORDER MODAL (100% BLUELINE COD DESIGN) -->
<div id="orderModalOverlay" class="fixed inset-0 z-50 flex items-center justify-center bg-black/80 p-4 overflow-y-auto hidden">
  <div class="relative w-full max-w-lg rounded-2xl bg-background shadow-2xl border border-form-line overflow-hidden my-auto max-h-[92dvh] flex flex-col">
    <!-- Modal Header -->
    <div class="relative flex h-14 shrink-0 items-center justify-center border-b border-form-line bg-background px-4">
      <img alt="World TV Colombia" class="h-8 w-auto object-contain" src="__IMG_LOGO__">
      <button id="closeModalBtn" onclick="document.getElementById('orderModalOverlay').classList.add('hidden');" type="button" class="absolute right-4 top-4 rounded-full p-1 text-muted-foreground hover:text-foreground transition-colors cursor-pointer">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
      </button>
    </div>

    <!-- Modal Scroll Content -->
    <div class="overflow-y-auto overscroll-contain px-4 py-4 flex flex-col gap-3.5">
      <!-- Social Proof Badge -->
      <div class="flex items-center gap-3 rounded-2xl bg-form-gradient p-3.5 text-primary-foreground shadow-soft">
        <div class="flex shrink-0 -space-x-2">
          <div class="size-8 rounded-full border-2 border-background bg-brand flex items-center justify-center text-xs font-bold text-white">⭐</div>
          <div class="size-8 rounded-full border-2 border-background bg-cyan flex items-center justify-center text-xs font-bold text-navy">4.9</div>
          <div class="size-8 rounded-full border-2 border-background bg-cta flex items-center justify-center text-xs font-bold text-white">✓</div>
        </div>
        <div class="min-w-0 flex-1">
          <div class="text-[13px] font-bold leading-tight">Más de 12.450 clientes satisfechos</div>
          <div class="text-[11px] opacity-90">Envío gratis · Pagas al recibir en tu casa</div>
        </div>
      </div>

      <!-- Package Selection -->
      <div class="flex flex-col gap-2">
        <label class="text-[13px] font-bold text-navy">Selecciona tu paquete:</label>
        
        <!-- Pkg 1 -->
        <div data-pkg-id="1" onclick="selectPackage(1)" class="pkg-card-selector flex items-center justify-between p-3 rounded-xl border border-form-line cursor-pointer hover:border-brand transition-all">
          <div class="flex items-center gap-2.5">
            <input type="radio" name="pkg_radio" class="size-4 accent-form-blue cursor-pointer">
            <div>
              <div class="text-[14px] font-bold text-navy">1 Frasco Colasteel (500 ml)</div>
              <div class="text-[11px] text-muted-foreground">Tratamiento 20 días</div>
            </div>
          </div>
          <div class="text-right">
            <div class="text-[15px] font-extrabold text-navy">$101.031</div>
          </div>
        </div>

        <!-- Pkg 2 (Featured) -->
        <div data-pkg-id="2" onclick="selectPackage(2)" class="pkg-card-selector flex items-center justify-between p-3 rounded-xl border-2 border-brand bg-form-blue-soft/60 cursor-pointer transition-all relative">
          <span class="absolute -top-2.5 right-3 rounded-full bg-brand px-2 py-0.5 text-[10px] font-extrabold uppercase text-white tracking-wide shadow-sm">MÁS VENDIDO</span>
          <div class="flex items-center gap-2.5">
            <input type="radio" name="pkg_radio" class="size-4 accent-form-blue cursor-pointer" checked>
            <div>
              <div class="text-[14px] font-bold text-navy">Paquete x 2 Frascos</div>
              <div class="text-[11px] text-muted-foreground">Tratamiento 40 días ($89.900 c/u)</div>
            </div>
          </div>
          <div class="text-right">
            <div class="text-[15px] font-extrabold text-brand">$179.800</div>
            <div class="text-[10px] text-form-ok font-bold">Ahorras $22.262</div>
          </div>
        </div>

        <!-- Pkg 3 -->
        <div data-pkg-id="3" onclick="selectPackage(3)" class="pkg-card-selector flex items-center justify-between p-3 rounded-xl border border-form-line cursor-pointer hover:border-brand transition-all relative">
          <span class="absolute -top-2.5 right-3 rounded-full bg-cta px-2 py-0.5 text-[10px] font-extrabold uppercase text-white tracking-wide shadow-sm">MÁXIMO AHORRO</span>
          <div class="flex items-center gap-2.5">
            <input type="radio" name="pkg_radio" class="size-4 accent-form-blue cursor-pointer">
            <div>
              <div class="text-[14px] font-bold text-navy">Paquete x 3 Frascos</div>
              <div class="text-[11px] text-muted-foreground">Tratamiento 60 días ($73.750 c/u)</div>
            </div>
          </div>
          <div class="text-right">
            <div class="text-[15px] font-extrabold text-navy">$221.250</div>
            <div class="text-[10px] text-form-ok font-bold">Ahorras $81.843</div>
          </div>
        </div>
      </div>

      <!-- Form Fields -->
      <form id="colasteelOrderForm" class="flex flex-col gap-3">
        <div>
          <label class="text-[13px] font-bold text-navy">Nombre y Apellido <span class="text-form-strike">*</span></label>
          <input id="nombreInput" type="text" required placeholder="Ej: Marcela Gómez" class="mt-1 h-11 w-full rounded-lg border border-form-line bg-background px-3 text-sm outline-none focus:border-brand">
        </div>

        <div>
          <label class="text-[13px] font-bold text-navy">Teléfono Celular / WhatsApp <span class="text-form-strike">*</span></label>
          <input id="telefonoInput" type="tel" required placeholder="Ej: 310 123 4567" class="mt-1 h-11 w-full rounded-lg border border-form-line bg-background px-3 text-sm outline-none focus:border-brand">
        </div>

        <div>
          <label class="text-[13px] font-bold text-navy">Dirección de Entrega y Barrio <span class="text-form-strike">*</span></label>
          <input id="direccionInput" type="text" required placeholder="Ej: Cra 15 # 85-20 Apto 402, Barrio El Poblado" class="mt-1 h-11 w-full rounded-lg border border-form-line bg-background px-3 text-sm outline-none focus:border-brand">
        </div>

        <div class="grid grid-cols-2 gap-2.5">
          <div>
            <label class="text-[13px] font-bold text-navy">Departamento <span class="text-form-strike">*</span></label>
            <select id="departamentoSelect" required class="mt-1 h-11 w-full rounded-lg border border-form-line bg-background px-2 text-sm outline-none focus:border-brand">
              <option value="">Selecciona...</option>
              <option value="ANT">ANTIOQUIA</option>
              <option value="BOG">BOGOTÁ D.C.</option>
              <option value="VAC">VALLE DEL CAUCA</option>
              <option value="ATL">ATLÁNTICO</option>
              <option value="SAN">SANTANDER</option>
              <option value="CUN">CUNDINAMARCA</option>
              <option value="BOL">BOLÍVAR</option>
              <option value="CAL">CALDAS</option>
              <option value="RIS">RISARALDA</option>
              <option value="QUI">QUINDÍO</option>
              <option value="TOL">TOLIMA</option>
              <option value="HUI">HUILA</option>
              <option value="MET">META</option>
              <option value="COR">CÓRDOBA</option>
              <option value="MAG">MAGDALENA</option>
              <option value="CES">CESAR</option>
              <option value="NAR">NARIÑO</option>
              <option value="CAU">CAUCA</option>
              <option value="BOY">BOYACÁ</option>
              <option value="NSA">NORTE DE SANTANDER</option>
            </select>
          </div>

          <div>
            <label class="text-[13px] font-bold text-navy">Ciudad <span class="text-form-strike">*</span></label>
            <select id="ciudadSelect" required disabled class="mt-1 h-11 w-full rounded-lg border border-form-line bg-background px-2 text-sm outline-none focus:border-brand opacity-50 cursor-not-allowed">
              <option value="">Primero depto</option>
            </select>
          </div>
        </div>

        <div class="rounded-xl border border-form-ok/50 bg-form-ok-soft p-3 text-center text-[12px] leading-snug text-navy">
          <strong>Pago Contra Entrega Garantizado:</strong> Pagas en efectivo al repartidor al recibir tu pedido en la puerta de tu casa.
        </div>

        <button id="submitOrderBtn" type="submit" class="flex h-[54px] w-full shrink-0 items-center justify-center gap-2 whitespace-nowrap rounded-xl bg-buy-gradient px-4 font-display text-[15px] font-bold text-white shadow-[0_10px_24px_-10px_var(--form-ok)] transition-transform active:scale-[0.98] cursor-pointer shine animate-buy">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-5 shrink-0"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg>
          <span>Confirmar Pedido Contraentrega - $179.800 COP</span>
        </button>

        <p class="text-center text-[11px] text-muted-foreground mt-1">
          🛡️ Despacho asegurado por Coordinadora / Servientrega · Calidad INVIMA garantizada
        </p>
      </form>
    </div>
  </div>
</div>

<!-- STICKY BOTTOM BAR -->
<div class="fixed bottom-0 inset-x-0 z-40 bg-noche/95 backdrop-blur-md border-t border-on-dark/15 px-4 py-2.5 flex items-center justify-between gap-3 shadow-2xl">
  <div class="flex flex-col">
    <div class="text-[11px] text-on-dark-muted font-medium">Envío Gratis a Toda Colombia</div>
    <div id="stickyPriceText" class="text-[18px] md:text-[22px] font-extrabold text-white leading-tight">$179.800 COP</div>
  </div>
  <button onclick="document.getElementById('orderModalOverlay').classList.remove('hidden');" type="button" class="flex h-11 md:h-12 items-center justify-center gap-2 rounded-xl bg-buy-gradient px-5 font-display text-sm md:text-base font-bold text-white shadow-lg shadow-form-ok/30 active:scale-95 cursor-pointer shine animate-buy">
    <span>PEDIR CONTRA ENTREGA</span>
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
  </button>
</div>
"""

    # Interactive JS
    interactive_js = """
<script>
document.addEventListener('DOMContentLoaded', function() {
  const packages = {
    1: { name: '1 Frasco Colasteel (500 ml)', priceText: '$101.031 COP', price: 101031 },
    2: { name: 'Paquete x 2 Frascos [MÁS VENDIDO]', priceText: '$179.800 COP', price: 179800 },
    3: { name: 'Paquete x 3 Frascos [MÁXIMO AHORRO]', priceText: '$221.250 COP', price: 221250 }
  };

  let currentPkg = 2;

  window.selectPackage = function(pkgId) {
    currentPkg = pkgId;
    const pkgData = packages[pkgId] || packages[2];
    
    document.querySelectorAll('.pkg-card-selector').forEach(card => {
      const id = card.getAttribute('data-pkg-id');
      const radio = card.querySelector('input[type="radio"]');
      if (id == pkgId) {
        card.classList.add('border-brand', 'bg-form-blue-soft/60');
        card.classList.remove('border-form-line');
        if (radio) radio.checked = true;
      } else {
        card.classList.remove('border-brand', 'bg-form-blue-soft/60');
        card.classList.add('border-form-line');
        if (radio) radio.checked = false;
      }
    });

    const submitBtn = document.getElementById('submitOrderBtn');
    if (submitBtn) {
      submitBtn.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-5 shrink-0"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg> <span>Confirmar Pedido Contraentrega - ' + pkgData.priceText + '</span>';
    }

    const stickyPrice = document.getElementById('stickyPriceText');
    if (stickyPrice) stickyPrice.innerText = pkgData.priceText;
  };

  // Depto & City
  const deptoSelect = document.getElementById('departamentoSelect');
  const ciudadSelect = document.getElementById('ciudadSelect');
  const ciudadesPorDepto = {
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
  };

  if (deptoSelect && ciudadSelect) {
    deptoSelect.addEventListener('change', function() {
      const code = this.value;
      ciudadSelect.innerHTML = '';
      if (ciudadesPorDepto[code]) {
        ciudadSelect.disabled = false;
        ciudadSelect.classList.remove('opacity-50', 'cursor-not-allowed');
        ciudadesPorDepto[code].forEach(ciudad => {
          const opt = document.createElement('option');
          opt.value = ciudad;
          opt.textContent = ciudad;
          ciudadSelect.appendChild(opt);
        });
      } else {
        ciudadSelect.disabled = true;
        ciudadSelect.classList.add('opacity-50', 'cursor-not-allowed');
        const opt = document.createElement('option');
        opt.value = '';
        opt.textContent = 'Primero depto';
        ciudadSelect.appendChild(opt);
      }
    });
  }

  // Form Submit
  const orderForm = document.getElementById('colasteelOrderForm');
  if (orderForm) {
    orderForm.addEventListener('submit', function(e) {
      e.preventDefault();
      const name = document.getElementById('nombreInput')?.value || '';
      const tel = document.getElementById('telefonoInput')?.value || '';
      const dir = document.getElementById('direccionInput')?.value || '';
      const depto = deptoSelect?.options[deptoSelect.selectedIndex]?.text || '';
      const ciudad = ciudadSelect?.value || '';
      const pkg = packages[currentPkg];

      if (!name || !tel || !dir || !ciudad) {
        alert('Por favor completa todos los campos requeridos (*)');
        return;
      }

      const text = encodeURIComponent(
        '¡Hola World TV! 🌟 Quiero confirmar mi pedido contraentrega:\\n\\n' +
        '📦 *Producto:* ' + pkg.name + '\\n' +
        '💰 *Total a Pagar:* ' + pkg.priceText + ' (Envío Gratis)\\n\\n' +
        '👤 *Nombre:* ' + name + '\\n' +
        '📱 *Teléfono:* ' + tel + '\\n' +
        '📍 *Dirección:* ' + dir + '\\n' +
        '🏙️ *Ciudad/Dpto:* ' + ciudad + ', ' + depto + '\\n\\n' +
        '✅ Confirmo que recibiré y pagaré en efectivo al repartidor.'
      );

      window.open('https://wa.me/573170662156?text=' + text, '_blank');
      document.getElementById('orderModalOverlay').classList.add('hidden');
    });
  }

  // FAQ Accordion
  document.querySelectorAll('button[class*="cursor-pointer"]').forEach(btn => {
    const text = btn.innerText || '';
    if (text.includes('¿') || btn.closest('section.bg-ice')) {
      const container = btn.closest('.border');
      if (container && container.querySelector('p')) {
        btn.addEventListener('click', function() {
          const p = container.querySelector('p');
          if (p) {
            p.classList.toggle('hidden');
          }
        });
      }
    }
  });

  // Make all Framer Motion elements visible
  document.querySelectorAll('[style*="opacity:0"], [style*="opacity: 0"]').forEach(el => {
    el.style.opacity = '1';
    el.style.transform = 'none';
  });
});
</script>
"""

    # Assemble Body Content
    raw_body = f"""
{header}
<main>
  {hero}
  {sec1}
  {sec2}
  {sec3}
  {sec4}
  {sec5}
  {sec6}
  {sec7}
  {sec8}
  {sec9}
  {sec10}
  {sec11}
  {sec12}
</main>
{footer}
{modal}
{interactive_js}
"""

    # 1. VERSION LIQUID (FOR SHOPIFY)
    liquid_body = raw_body
    liquid_body = liquid_body.replace('__IMG_LOGO__', "{{ 'logo-trimmed.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_CLORURO__', "{{ 'cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_COLAGENO__', "{{ 'colageno.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_COMPLEJOB__', "{{ 'complejoB.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_EXTRACTODETE__', "{{ 'extractodete.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_UBA__', "{{ 'uba.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_CLORUROX2__', "{{ 'cloruroX2.png' | asset_url }}")
    liquid_body = liquid_body.replace('__IMG_COLASTEEL3__', "{{ 'colasteel3_1.png' | asset_url }}")
    
    # Also replace any remaining broken blueline image paths in Liquid
    liquid_body = re.sub(r'src="/__l5e/assets-v1/[^"]+"', 'src="{{ \'cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png\' | asset_url }}"', liquid_body)
    liquid_body = re.sub(r'src="/assets/[^"]+"', 'src="{{ \'cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png\' | asset_url }}"', liquid_body)
    liquid_body = re.sub(r'src="https://cdn\.shopify\.com/s/files/1/0696/0267/2825/[^"]+"', 'src="{{ \'colasteel3_1.png\' | asset_url }}"', liquid_body)

    # 2. VERSION LOCAL HTML (FOR LOCAL DEV & VERIFICATION)
    local_body = raw_body
    local_body = local_body.replace('__IMG_LOGO__', "shopify-theme/assets/logo-trimmed.png")
    local_body = local_body.replace('__IMG_CLORURO__', "shopify-theme/assets/cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png")
    local_body = local_body.replace('__IMG_COLAGENO__', "shopify-theme/assets/colageno.png")
    local_body = local_body.replace('__IMG_COMPLEJOB__', "shopify-theme/assets/complejoB.png")
    local_body = local_body.replace('__IMG_EXTRACTODETE__', "shopify-theme/assets/extractodete.png")
    local_body = local_body.replace('__IMG_UBA__', "shopify-theme/assets/uba.png")
    local_body = local_body.replace('__IMG_CLORUROX2__', "shopify-theme/assets/cloruroX2.png")
    local_body = local_body.replace('__IMG_COLASTEEL3__', "shopify-theme/assets/colasteel3_1.png")
    local_body = re.sub(r'src="/__l5e/assets-v1/[^"]+"', 'src="shopify-theme/assets/cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png"', local_body)
    local_body = re.sub(r'src="/assets/[^"]+"', 'src="shopify-theme/assets/cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png"', local_body)
    local_body = re.sub(r'src="https://cdn\.shopify\.com/s/files/1/0696/0267/2825/[^"]+"', 'src="shopify-theme/assets/colasteel3_1.png"', local_body)

    # Write files
    # 1. Local HTML
    full_local_html = f"""<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Cloruro de Magnesio Líquido con Colágeno | Colasteel® – World TV Colombia</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800;900&display=swap" rel="stylesheet">
  <style>
{blueline_css}
    [style*="opacity:0"], [style*="opacity: 0"] {{
      opacity: 1 !important;
      transform: none !important;
    }}
  </style>
</head>
<body class="bg-noche text-foreground font-sans antialiased">
{local_body}
</body>
</html>
"""
    with open("cloruro-de-magnesio.html", "w", encoding="utf-8") as f:
        f.write(full_local_html)
    print("Updated cloruro-de-magnesio.html")

    # 2. Shopify Liquid snippet
    full_liquid_snippet = f"""{{% comment %}}
  Landing Page: Cloruro de Magnesio Líquido con Colágeno (Colasteel®)
  Diseño idéntico a Blue Line Colombia (100% Mobile & Desktop CRO)
{{% endcomment %}}

<link rel="stylesheet" href="{{{{ 'landing-colasteel.css' | asset_url }}}}">

<div class="colasteel-landing-root bg-noche text-foreground font-sans antialiased">
{liquid_body}
</div>
"""
    with open("shopify-theme/snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
        f.write(full_liquid_snippet)
    with open("snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
        f.write(full_liquid_snippet)
    print("Updated snippets/landing-colasteel.liquid in both locations.")

generate_templates()
print("FINISHED PERFECT GENERATION!")

