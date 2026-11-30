import shutil

# 1. Copy perfect images
shutil.copy('scratch/cloruro_pkg_1_perfect.png', 'assets/cloruro_pkg_1.png')
shutil.copy('scratch/cloruro_pkg_2_perfect.png', 'assets/cloruro_pkg_2.png')
shutil.copy('scratch/cloruro_pkg_3_perfect.png', 'assets/cloruro_pkg_3.png')
shutil.copy('scratch/cloruro_pkg_1_perfect.png', 'shopify-theme/assets/cloruro_pkg_1.png')
shutil.copy('scratch/cloruro_pkg_2_perfect.png', 'shopify-theme/assets/cloruro_pkg_2.png')
shutil.copy('scratch/cloruro_pkg_3_perfect.png', 'shopify-theme/assets/cloruro_pkg_3.png')
print("Copied perfect package images to assets and shopify-theme/assets!")

# 2. Update snippets/landing-colasteel.liquid
perfect_kits_section = """<!-- SECCIÓN DE KITS DE TRATAMIENTO: TIPOGRAFÍA ULTRA BOLD Y FOTOS PERFECTAS -->
<section id="seccion-paquetes" class="py-14 md:py-20" style="background-color: #f1f5f9 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
  <div class="mx-auto max-w-6xl px-4">
    
    <!-- Encabezado de Sección limpio y ordenado -->
    <div class="mx-auto mb-10 max-w-3xl text-center">
      <span class="inline-block rounded-full px-3.5 py-1 text-xs uppercase tracking-wider mb-2.5" style="background-color: #e2e8f0; color: #0f172a; font-weight: 900; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        SELECCIONA TU TRATAMIENTO
      </span>
      <h2 class="break-words text-3xl sm:text-4xl md:text-5xl tracking-tight leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        Kits de Colasteel con <span style="background: linear-gradient(135deg, #0284c7 0%, #2563eb 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Envío Gratis</span>
      </h2>
      <p class="mx-auto mt-2.5 max-w-xl text-sm sm:text-base" style="color: #334155 !important; font-weight: 700 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        Despacho 100% prioritario a toda Colombia · Pagas al recibir en tu puerta
      </p>
    </div>

    <!-- Las 3 Tarjetas de Paquetes -->
    <div class="grid grid-cols-1 gap-6 md:grid-cols-3 md:gap-7 items-stretch max-w-6xl mx-auto">
      
      <!-- TARJETA 1: 1 FRASCO COLASTEEL -->
      <div class="relative flex flex-col justify-between rounded-3xl p-6 sm:p-7 shadow-sm hover:shadow-lg transition-all duration-300" style="background-color: #ffffff !important; border: 1.5px solid #cbd5e1 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        <div>
          <!-- Badge único y bien posicionado -->
          <div class="mb-3">
            <span class="inline-block rounded-full px-3 py-1 text-xs uppercase tracking-wider" style="background-color: #f1f5f9; color: #334155; font-weight: 900;">
              OPCIÓN INDIVIDUAL · 20 DÍAS
            </span>
          </div>

          <div class="text-2xl sm:text-3xl leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            1 Frasco Colasteel
          </div>
          <p class="text-xs sm:text-sm mt-1" style="color: #475569 !important; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Fase de inicio para 20 tomas (500 ml)
          </p>
          
          <!-- Contenedor de la foto proporcionado y con aire -->
          <div class="my-4 flex h-44 items-center justify-center">
            <img src="{{ 'cloruro_pkg_1.png' | asset_url }}" alt="1 Frasco Colasteel" class="max-h-40 w-auto object-contain">
          </div>
        </div>

        <div class="mt-auto pt-4" style="border-top: 1px solid #e2e8f0 !important;">
          <!-- Precio -->
          <div class="flex items-baseline gap-2">
            <span class="text-3xl sm:text-4xl" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $101.031
            </span>
            <span class="text-base line-through" style="color: #64748b !important; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $127.500
            </span>
          </div>

          <!-- Ahorro limpio -->
          <div class="mt-1 text-xs sm:text-sm" style="color: #16a34a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Ahorras $26.469 (21% OFF)
          </div>

          <button type="button" onclick="openOrderModal(1)" class="cursor-pointer mt-5 w-full rounded-2xl py-3.5 sm:py-4 px-6 text-center text-sm sm:text-base font-black uppercase shadow-md transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: #0c1324 !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 52px !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #1e293b !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

      <!-- TARJETA 2: PAQUETE X 2 FRASCOS (RECOMENDADO) -->
      <div class="relative flex flex-col justify-between rounded-3xl p-6 sm:p-7 shadow-xl transition-all duration-300 md:-translate-y-1.5" style="background-color: #ffffff !important; border: 2.5px solid #2563eb !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        <div>
          <!-- Badge único y bien posicionado -->
          <div class="mb-3">
            <span class="inline-block rounded-full px-3 py-1 text-xs uppercase tracking-wider" style="background-color: #dbeafe; color: #1d4ed8; font-weight: 900;">
              🔥 RECOMENDADO · 40 DÍAS
            </span>
          </div>

          <div class="text-2xl sm:text-3xl leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Paquete x 2 Frascos
          </div>
          <p class="text-xs sm:text-sm mt-1" style="color: #475569 !important; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Ideal para consolidar alivio y flexibilidad ($89.900 c/u)
          </p>
          
          <!-- Contenedor de la foto -->
          <div class="my-4 flex h-44 items-center justify-center">
            <img src="{{ 'cloruro_pkg_2.png' | asset_url }}" alt="Paquete 2 Frascos Colasteel" class="max-h-40 w-auto object-contain">
          </div>
        </div>

        <div class="mt-auto pt-4" style="border-top: 1px solid #e2e8f0 !important;">
          <!-- Precio -->
          <div class="flex items-baseline gap-2">
            <span class="text-3xl sm:text-4xl" style="color: #1d4ed8 !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $179.800
            </span>
            <span class="text-base line-through" style="color: #64748b !important; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $202.062
            </span>
          </div>

          <!-- Ahorro limpio -->
          <div class="mt-1 text-xs sm:text-sm" style="color: #16a34a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Ahorras $22.262 EXTRA ($89.900 c/u)
          </div>

          <button type="button" onclick="openOrderModal(2)" class="cursor-pointer mt-5 w-full rounded-2xl py-3.5 sm:py-4 px-6 text-center text-sm sm:text-base font-black uppercase text-white shadow-cta transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] animate-wiggle flex items-center justify-center gap-2" style="background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 52px !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; box-shadow: 0 10px 25px -5px rgba(16, 185, 129, 0.45) !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

      <!-- TARJETA 3: PAQUETE X 3 FRASCOS (MÁXIMO AHORRO) -->
      <div class="relative flex flex-col justify-between rounded-3xl p-6 sm:p-7 shadow-sm hover:shadow-lg transition-all duration-300" style="background-color: #ffffff !important; border: 1.5px solid #cbd5e1 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        <div>
          <!-- Badge único y bien posicionado -->
          <div class="mb-3">
            <span class="inline-block rounded-full px-3 py-1 text-xs uppercase tracking-wider" style="background-color: #dcfce7; color: #166534; font-weight: 900;">
              MÁXIMO AHORRO · 60 DÍAS
            </span>
          </div>

          <div class="text-2xl sm:text-3xl leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Paquete x 3 Frascos
          </div>
          <p class="text-xs sm:text-sm mt-1" style="color: #475569 !important; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Nutrición articular intensiva y duradera ($73.750 c/u)
          </p>
          
          <!-- Contenedor de la foto -->
          <div class="my-4 flex h-44 items-center justify-center">
            <img src="{{ 'cloruro_pkg_3.png' | asset_url }}" alt="Paquete 3 Frascos Colasteel" class="max-h-40 w-auto object-contain">
          </div>
        </div>

        <div class="mt-auto pt-4" style="border-top: 1px solid #e2e8f0 !important;">
          <!-- Precio -->
          <div class="flex items-baseline gap-2">
            <span class="text-3xl sm:text-4xl" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $221.250
            </span>
            <span class="text-base line-through" style="color: #64748b !important; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $303.093
            </span>
          </div>

          <!-- Ahorro limpio -->
          <div class="mt-1 text-xs sm:text-sm" style="color: #16a34a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Máximo Ahorro: $81.843 ($73.750 c/u)
          </div>

          <button type="button" onclick="openOrderModal(3)" class="cursor-pointer mt-5 w-full rounded-2xl py-3.5 sm:py-4 px-6 text-center text-sm sm:text-base font-black uppercase shadow-md transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: #0c1324 !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 52px !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #1e293b !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

    </div>
  </div>
</section>"""

with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

idx1 = content.find('<section id="seccion-paquetes"')
idx2 = content.find('</section>', idx1) + len('</section>')
content = content[:idx1] + perfect_kits_section + content[idx2:]

with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

with open('shopify-theme/snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated snippet!")

