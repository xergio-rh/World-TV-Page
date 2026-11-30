import re

with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Locate and remove the promotion section (histogram: "Mientras más llevas, menos pagas por frasco")
idx_hist = content.find('PROMOCIÓN ESPECIAL')
if idx_hist != -1:
    start_sec = content.rfind('<section', 0, idx_hist)
    end_sec = content.find('</section>', idx_hist) + len('</section>')
    print("Found promotion section from", start_sec, "to", end_sec)
    # Remove it completely
    content = content[:start_sec] + content[end_sec:]
    print("Deleted promotion histogram section successfully!")
else:
    print("WARNING: PROMOCIÓN ESPECIAL not found!")

# 2. Build the new high-contrast, perfectly styled kits section with all black/dark bold fonts and explicit savings
new_kits_section = """<!-- SECCIÓN DE KITS DE TRATAMIENTO: 100% CONTRASTE, LETRAS NEGRAS GORDITAS Y AHORRO DESTACADO -->
<section id="seccion-paquetes" class="py-16 md:py-24" style="background-color: #f1f5f9 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
  <div class="mx-auto max-w-6xl px-4">
    
    <!-- Encabezado de Sección con letras negras y gorditas -->
    <div class="mx-auto mb-12 max-w-3xl text-center">
      <div class="inline-block rounded-full px-4 py-1.5 text-xs font-black uppercase tracking-wider mb-3 shadow-sm" style="background-color: #e0f2fe !important; color: #0369a1 !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #bae6fd !important;">
        SELECCIONA TU TRATAMIENTO
      </div>
      <h2 class="break-words text-3xl sm:text-4xl md:text-5xl tracking-tight leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        Kits de Colasteel con <span style="background: linear-gradient(135deg, #0284c7 0%, #2563eb 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Envío Gratis</span>
      </h2>
      <p class="mx-auto mt-3 max-w-xl text-base sm:text-lg font-bold" style="color: #334155 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        Elige tu paquete oficial con Pago Contra Entrega y Despacho Prioritario a Toda Colombia.
      </p>
    </div>

    <!-- 3 Tarjetas de Paquetes -->
    <div class="grid grid-cols-1 gap-8 md:grid-cols-3 items-stretch max-w-6xl mx-auto">
      
      <!-- TARJETA 1: 1 FRASCO COLASTEEL -->
      <div class="relative flex flex-col justify-between rounded-3xl p-6 sm:p-8 shadow-md hover:shadow-xl transition-all duration-300" style="background-color: #ffffff !important; border: 1.5px solid #cbd5e1 !important; color: #0f172a !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        <div>
          <span class="inline-block rounded-full px-3.5 py-1 text-xs uppercase tracking-wider mb-4 shadow-sm" style="background-color: #f1f5f9 !important; color: #0f172a !important; font-weight: 800 !important; border: 1px solid #e2e8f0 !important;">
            OPCIÓN INDIVIDUAL · 20 DÍAS
          </span>
          <div class="text-2xl sm:text-3xl leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            1 Frasco Colasteel
          </div>
          <p class="text-sm mt-1 font-bold" style="color: #475569 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Fase de inicio para 20 tomas (500 ml)
          </p>
          
          <!-- Imagen del producto -->
          <div class="my-6 flex h-48 items-center justify-center rounded-2xl" style="background-color: #f8fafc !important; border: 1px solid #f1f5f9 !important;">
            <img src="{{ 'cloruro_pkg_1.png' | asset_url }}" alt="1 Frasco Colasteel" class="max-h-44 w-auto object-contain drop-shadow-md">
          </div>
        </div>

        <div class="mt-auto pt-4" style="border-top: 1px solid #e2e8f0 !important;">
          <!-- Precios -->
          <div class="flex items-baseline gap-2">
            <span class="text-3xl sm:text-4xl" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $101.031
            </span>
            <span class="text-base line-through" style="color: #64748b !important; font-weight: 700 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $127.500
            </span>
          </div>

          <!-- Ahorro destacado en negro/color visible -->
          <div class="mt-2.5 inline-flex items-center gap-1.5 rounded-lg px-3 py-1 text-xs font-black" style="background-color: #dcfce7 !important; color: #14532d !important; font-weight: 900 !important; border: 1px solid #bbf7d0 !important;">
            <span>💰 Ahorras $26.469 COP (21% OFF)</span>
          </div>

          <p class="text-xs font-black mt-3 flex items-center gap-1" style="color: #0f172a !important; font-weight: 800 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            <span>🚚 Envío Gratis a Toda Colombia · Pago Contra Entrega</span>
          </p>

          <button type="button" onclick="openOrderModal(1)" class="cursor-pointer mt-5 w-full rounded-2xl py-4 sm:py-5 px-6 text-center text-base sm:text-lg font-black uppercase shadow-lg transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: #0c1324 !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 56px !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #1e293b !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

      <!-- TARJETA 2: PAQUETE X 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      <div class="relative flex flex-col justify-between rounded-3xl p-6 sm:p-8 shadow-2xl transition-all duration-300 md:-translate-y-2" style="background-color: #ffffff !important; border: 2.5px solid #2563eb !important; color: #0f172a !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        <!-- Listón flotante superior -->
        <div class="absolute -top-3.5 left-1/2 -translate-x-1/2 rounded-full px-4 py-1 shadow-md whitespace-nowrap" style="background: linear-gradient(135deg, #1d4ed8 0%, #0284c7 100%); color: #ffffff !important; font-weight: 900 !important; font-size: 11px !important; letter-spacing: 0.05em;">
          🔥 EL MÁS ELEGIDO · RECOMENDADO 40 DÍAS
        </div>

        <div class="pt-2">
          <span class="inline-block rounded-full px-3.5 py-1 text-xs uppercase tracking-wider mb-4 shadow-sm" style="background-color: #dbeafe !important; color: #1e40af !important; font-weight: 900 !important; border: 1px solid #bfdbfe !important;">
            TRATAMIENTO RECOMENDADO · 40 DÍAS
          </span>
          <div class="text-2xl sm:text-3xl leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Paquete x 2 Frascos
          </div>
          <p class="text-sm mt-1 font-bold" style="color: #334155 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Ideal para consolidar alivio y flexibilidad ($89.900 c/u)
          </p>
          
          <!-- Imagen del producto -->
          <div class="my-6 flex h-48 items-center justify-center rounded-2xl" style="background-color: #eff6ff !important; border: 1px solid #dbeafe !important;">
            <img src="{{ 'cloruro_pkg_2.png' | asset_url }}" alt="Paquete 2 Frascos Colasteel" class="max-h-44 w-auto object-contain drop-shadow-md">
          </div>
        </div>

        <div class="mt-auto pt-4" style="border-top: 1px solid #e2e8f0 !important;">
          <!-- Precios -->
          <div class="flex items-baseline gap-2">
            <span class="text-3xl sm:text-4xl" style="color: #1d4ed8 !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $179.800
            </span>
            <span class="text-base line-through" style="color: #64748b !important; font-weight: 700 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $202.062
            </span>
          </div>

          <!-- Ahorro destacado en negro/color visible -->
          <div class="mt-2.5 inline-flex items-center gap-1.5 rounded-lg px-3 py-1 text-xs font-black" style="background-color: #dcfce7 !important; color: #14532d !important; font-weight: 900 !important; border: 1px solid #bbf7d0 !important;">
            <span>💰 Ahorras $22.262 COP Extra (¡Solo $89.900 c/u!)</span>
          </div>

          <p class="text-xs font-black mt-3 flex items-center gap-1" style="color: #0f172a !important; font-weight: 800 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            <span>🚚 Envío Gratis a Toda Colombia · Pago Contra Entrega</span>
          </p>

          <button type="button" onclick="openOrderModal(2)" class="cursor-pointer mt-5 w-full rounded-2xl py-4 sm:py-5 px-6 text-center text-base sm:text-lg font-black uppercase text-white shadow-cta transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] animate-wiggle flex items-center justify-center gap-2" style="background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 56px !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; box-shadow: 0 10px 25px -5px rgba(16, 185, 129, 0.45) !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

      <!-- TARJETA 3: PAQUETE X 3 FRASCOS (MÁXIMO AHORRO) -->
      <div class="relative flex flex-col justify-between rounded-3xl p-6 sm:p-8 shadow-md hover:shadow-xl transition-all duration-300" style="background-color: #ffffff !important; border: 1.5px solid #cbd5e1 !important; color: #0f172a !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
        <div>
          <span class="inline-block rounded-full px-3.5 py-1 text-xs uppercase tracking-wider mb-4 shadow-sm" style="background-color: #d1fae5 !important; color: #065f46 !important; font-weight: 800 !important; border: 1px solid #a7f3d0 !important;">
            TRATAMIENTO COMPLETO · 60 DÍAS
          </span>
          <div class="text-2xl sm:text-3xl leading-tight" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Paquete x 3 Frascos
          </div>
          <p class="text-sm mt-1 font-bold" style="color: #475569 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            Nutrición articular intensiva y duradera ($73.750 c/u)
          </p>
          
          <!-- Imagen del producto -->
          <div class="my-6 flex h-48 items-center justify-center rounded-2xl" style="background-color: #f8fafc !important; border: 1px solid #f1f5f9 !important;">
            <img src="{{ 'cloruro_pkg_3.png' | asset_url }}" alt="Paquete 3 Frascos Colasteel" class="max-h-44 w-auto object-contain drop-shadow-md">
          </div>
        </div>

        <div class="mt-auto pt-4" style="border-top: 1px solid #e2e8f0 !important;">
          <!-- Precios -->
          <div class="flex items-baseline gap-2">
            <span class="text-3xl sm:text-4xl" style="color: #0f172a !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $221.250
            </span>
            <span class="text-base line-through" style="color: #64748b !important; font-weight: 700 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
              $303.093
            </span>
          </div>

          <!-- Ahorro destacado en negro/color visible -->
          <div class="mt-2.5 inline-flex items-center gap-1.5 rounded-lg px-3 py-1 text-xs font-black" style="background-color: #dcfce7 !important; color: #14532d !important; font-weight: 900 !important; border: 1px solid #bbf7d0 !important;">
            <span>💰 ¡Máximo Ahorro: $81.843 COP! ($73.750 c/u)</span>
          </div>

          <p class="text-xs font-black mt-3 flex items-center gap-1" style="color: #0f172a !important; font-weight: 800 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
            <span>🚚 Envío Gratis a Toda Colombia · Pago Contra Entrega</span>
          </p>

          <button type="button" onclick="openOrderModal(3)" class="cursor-pointer mt-5 w-full rounded-2xl py-4 sm:py-5 px-6 text-center text-base sm:text-lg font-black uppercase shadow-lg transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: #0c1324 !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 56px !important; font-weight: 900 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #1e293b !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

    </div>
  </div>
</section>"""

# Replace seccion-paquetes
idx1 = content.find('<section id="seccion-paquetes"')
if idx1 != -1:
    idx2 = content.find('</section>', idx1) + len('</section>')
    content = content[:idx1] + new_kits_section + content[idx2:]
    print("Replaced seccion-paquetes successfully!")
else:
    print("ERROR: seccion-paquetes not found!")

with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated snippets/landing-colasteel.liquid!")

