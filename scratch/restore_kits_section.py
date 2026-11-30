import re

# Read current snippet
with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

# The previous clean kits section with explicit bg-ice
previous_kits_section = """<!-- SECCIÓN TOTALMENTE SEPARADA: KITS DE TRATAMIENTO CON BOTONES GRANDES Y VISIBLES -->
<section id="seccion-paquetes" class="bg-ice pb-20 md:pb-28 pt-6" style="background-color: #f1f5f9 !important;">
  <div class="mx-auto max-w-6xl px-4">
    <div class="mx-auto mb-12 max-w-3xl text-center">
      <span class="inline-block rounded-full bg-blue-100 text-brand px-4 py-1.5 text-xs font-black uppercase tracking-wider mb-3" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
        SELECCIONA TU TRATAMIENTO
      </span>
      <h2 class="break-words text-3xl font-extrabold leading-tight md:text-5xl text-navy" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
        Kits de Colasteel con <span class="text-gradient">Envío Gratis</span>
      </h2>
      <p class="mx-auto mt-3 max-w-xl text-base text-muted-foreground" style="font-family: 'Inter', sans-serif !important;">
        Elige tu paquete oficial con Pago Contra Entrega y Despacho Prioritario a Toda Colombia.
      </p>
    </div>

    <!-- 3 Package Cards -->
    <div class="grid grid-cols-1 gap-8 md:grid-cols-3 items-stretch max-w-6xl mx-auto">
      <!-- 1 Frasco -->
      <div class="relative flex flex-col justify-between rounded-3xl bg-white p-6 sm:p-8 shadow-md border border-slate-200 hover:shadow-xl transition-all duration-300">
        <div>
          <span class="inline-block self-start rounded-full bg-slate-100 px-3.5 py-1.5 text-xs font-bold text-slate-700 uppercase tracking-wider mb-4" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">OPCIÓN INDIVIDUAL</span>
          <div class="font-display text-2xl font-black text-navy leading-tight" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">1 Frasco Colasteel</div>
          <p class="text-sm text-muted-foreground mt-1" style="font-family: 'Inter', sans-serif !important;">Fase de inicio para 20 tomas (500 ml)</p>
          <div class="my-6 flex h-48 items-center justify-center">
            <img src="{{ 'cloruro_pkg_1.png' | asset_url }}" alt="1 Frasco Colasteel" class="max-h-44 w-auto object-contain">
          </div>
        </div>
        <div class="mt-auto pt-4 border-t border-slate-100">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-black text-navy" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$101.031</span>
            <span class="text-sm font-medium text-slate-400 line-through" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$127.500</span>
          </div>
          <p class="text-xs font-bold text-emerald-600 mt-1" style="font-family: 'Inter', sans-serif !important;">🚚 Envío Gratis a Toda Colombia</p>
          <button type="button" onclick="openOrderModal(1)" class="cursor-pointer mt-6 w-full rounded-2xl py-4 sm:py-5 px-6 text-center text-base sm:text-lg font-black uppercase shadow-lg transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: #0c1324 !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 56px !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #1e293b !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

      <!-- 2 Frascos (Recomendado) -->
      <div class="relative flex flex-col justify-between rounded-3xl bg-white p-6 sm:p-8 shadow-xl border-2 border-brand hover:shadow-2xl transition-all duration-300">
        <div>
          <span class="inline-block self-start rounded-full bg-blue-50 px-3.5 py-1.5 text-xs font-extrabold text-brand uppercase tracking-wider mb-4" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">RECOMENDADO · 40 DÍAS</span>
          <div class="font-display text-2xl font-black text-navy leading-tight" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Paquete x 2 Frascos</div>
          <p class="text-sm text-muted-foreground mt-1" style="font-family: 'Inter', sans-serif !important;">Ideal para consolidar alivio y flexibilidad ($89.900 c/u)</p>
          <div class="my-6 flex h-48 items-center justify-center">
            <img src="{{ 'cloruro_pkg_2.png' | asset_url }}" alt="Paquete 2 Frascos Colasteel" class="max-h-44 w-auto object-contain">
          </div>
        </div>
        <div class="mt-auto pt-4 border-t border-slate-100">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-black text-brand" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$179.800</span>
            <span class="text-sm font-medium text-slate-400 line-through" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$202.062</span>
          </div>
          <p class="text-xs font-bold text-emerald-600 mt-1" style="font-family: 'Inter', sans-serif !important;">¡Ahorras $22.262 + Envío Prioritario Gratis!</p>
          <button type="button" onclick="openOrderModal(2)" class="cursor-pointer mt-6 w-full rounded-2xl py-4 sm:py-5 px-6 text-center text-base sm:text-lg font-black uppercase text-white shadow-cta transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] animate-wiggle flex items-center justify-center gap-2" style="background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 56px !important; font-family: 'Plus Jakarta Sans', sans-serif !important; box-shadow: 0 10px 25px -5px rgba(16, 185, 129, 0.45) !important;">
            <span>COMPRAR AHORA</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>
        </div>
      </div>

      <!-- 3 Frascos -->
      <div class="relative flex flex-col justify-between rounded-3xl bg-white p-6 sm:p-8 shadow-md border border-slate-200 hover:shadow-xl transition-all duration-300">
        <div>
          <span class="inline-block self-start rounded-full bg-emerald-50 px-3.5 py-1.5 text-xs font-extrabold text-emerald-700 uppercase tracking-wider mb-4" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">TRATAMIENTO COMPLETO · 60 DÍAS</span>
          <div class="font-display text-2xl font-black text-navy leading-tight" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Paquete x 3 Frascos</div>
          <p class="text-sm text-muted-foreground mt-1" style="font-family: 'Inter', sans-serif !important;">Nutrición articular intensiva y duradera ($73.750 c/u)</p>
          <div class="my-6 flex h-48 items-center justify-center">
            <img src="{{ 'cloruro_pkg_3.png' | asset_url }}" alt="Paquete 3 Frascos Colasteel" class="max-h-44 w-auto object-contain">
          </div>
        </div>
        <div class="mt-auto pt-4 border-t border-slate-100">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-black text-navy" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$221.250</span>
            <span class="text-sm font-medium text-slate-400 line-through" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$303.093</span>
          </div>
          <p class="text-xs font-bold text-emerald-600 mt-1" style="font-family: 'Inter', sans-serif !important;">¡Máximo ahorro: $81.843 + Envío Gratis!</p>
          <button type="button" onclick="openOrderModal(3)" class="cursor-pointer mt-6 w-full rounded-2xl py-4 sm:py-5 px-6 text-center text-base sm:text-lg font-black uppercase shadow-lg transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: #0c1324 !important; color: #ffffff !important; display: flex !important; width: 100% !important; min-height: 56px !important; font-family: 'Plus Jakarta Sans', sans-serif !important; border: 1px solid #1e293b !important;">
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
    content = content[:idx1] + previous_kits_section + content[idx2:]
    print("Replaced seccion-paquetes with previous version!")
else:
    print("seccion-paquetes not found!")

with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated snippets/landing-colasteel.liquid!")

