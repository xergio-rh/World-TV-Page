import re

# 1. Update snippets/landing-colasteel.liquid
with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

# Let's inspect where the histogram section starts and ends
hist_start = content.find('<!-- 3-Bar Histogram')
if hist_start != -1:
    print("Found hist_start at", hist_start)

# Let's locate the entire section from <p class="eyebrow mb-4">PROMOCIÓN ESPECIAL</p> down to the 3 package cards
old_section_pattern = re.compile(
    r'<section class="bg-ice py-16 md:py-24">\s*<div class="mx-auto max-w-6xl px-4">\s*<div class="mx-auto mb-10 max-w-3xl text-center">\s*<p class="eyebrow mb-4">PROMOCIÓN ESPECIAL</p>.*?<!-- 3 Package Cards -->.*?<\/div>\s*<\/div>\s*<\/section>',
    re.DOTALL
)

new_sections_html = """<section class="bg-ice pt-16 pb-12 md:pt-24 md:pb-16">
  <div class="mx-auto max-w-6xl px-4">
    <div class="mx-auto mb-10 max-w-3xl text-center">
      <p class="eyebrow mb-4" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">PROMOCIÓN ESPECIAL</p>
      <h2 class="break-words text-[30px] font-extrabold leading-[1.15] md:text-5xl text-navy" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
        Mientras más llevas, <span class="text-gradient">menos pagas</span> por frasco
      </h2>
      <p class="mx-auto mt-3 max-w-xl text-base md:text-lg text-muted-foreground" style="font-family: 'Inter', sans-serif !important;">
        Elige la duración de tu tratamiento con Despacho Gratuito a nivel nacional y Pago Contra Entrega.
      </p>
    </div>

    <!-- 3-Bar Histogram -->
    <div class="mx-auto grid h-80 max-w-xl grid-cols-3 items-end gap-2 rounded-3xl bg-card px-3 py-6 shadow-soft sm:gap-4 sm:p-6 mb-4">
      <!-- Lleva 1 -->
      <div class="relative flex h-full min-w-0 flex-col items-center justify-end gap-2">
        <span class="whitespace-nowrap font-display text-sm font-extrabold text-navy sm:text-base" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
          $101.031<span class="block text-center font-sans text-[11px] font-normal text-muted-foreground" style="font-family: 'Inter', sans-serif !important;">por frasco</span>
        </span>
        <div class="w-full max-w-24 rounded-t-2xl bg-gradient-to-t from-navy to-brand" style="height: 55%;"></div>
        <span class="text-sm font-semibold text-muted-foreground" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Lleva 1</span>
      </div>

      <!-- Lleva 2 -->
      <div class="relative flex h-full min-w-0 flex-col items-center justify-end gap-2">
        <span class="whitespace-nowrap font-display text-sm font-extrabold text-navy sm:text-base" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
          $89.900<span class="block text-center font-sans text-[11px] font-normal text-muted-foreground" style="font-family: 'Inter', sans-serif !important;">por frasco</span>
        </span>
        <div class="w-full max-w-24 rounded-t-2xl bg-gradient-to-t from-navy to-brand" style="height: 44%;"></div>
        <span class="text-sm font-semibold text-muted-foreground" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Lleva 2</span>
      </div>

      <!-- Lleva 3 -->
      <div class="relative flex h-full min-w-0 flex-col items-center justify-end gap-2">
        <span class="relative z-10 whitespace-nowrap rounded-full bg-cta px-2 py-0.5 text-[11px] font-bold text-cta-foreground" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
          Ahorras $81.843
        </span>
        <span class="whitespace-nowrap font-display text-sm font-extrabold text-navy sm:text-base" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">
          $73.750<span class="block text-center font-sans text-[11px] font-normal text-muted-foreground" style="font-family: 'Inter', sans-serif !important;">por frasco</span>
        </span>
        <div class="w-full max-w-24 rounded-t-2xl bg-cta-gradient shadow-cta" style="height: 33%;"></div>
        <span class="text-sm font-semibold text-muted-foreground" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Lleva 3</span>
      </div>
    </div>
  </div>
</section>

<!-- SECCIÓN TOTALMENTE SEPARADA: KITS DE TRATAMIENTO CON BOTONES GRANDES Y VISIBLES -->
<section id="seccion-paquetes" class="bg-ice pb-20 md:pb-28 pt-6">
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

new_content = old_section_pattern.sub(new_sections_html, content)
if new_content == content:
    print("Warning: old_section_pattern did not match, using fallback search")
    # Let's locate by boundary
    p1 = content.find('<section class="bg-ice py-16 md:py-24">\n  <div class="mx-auto max-w-6xl px-4">\n    <div class="mx-auto mb-10 max-w-3xl text-center">\n      <p class="eyebrow mb-4">PROMOCIÓN ESPECIAL</p>')
    p2 = content.find('</section>', content.find('<!-- 3 Package Cards -->')) + len('</section>')
    if p1 != -1 and p2 != -1:
        new_content = content[:p1] + new_sections_html + content[p2:]
        print("Replaced section with fallback slice!")
    else:
        print("Fallback search failed: p1=", p1, "p2=", p2)
else:
    print("Successfully replaced section with regex!")

# Make sure modal is 100% solid and opaque
# Replace modal definition
modal_pattern = re.compile(r'<!-- MODAL DE SELECCIÓN DE KIT.*?<\/div>\s*<\/div>\s*<script>', re.DOTALL)
new_modal_html = """<!-- MODAL DE SELECCIÓN DE KIT Y PAGO OFICIAL (100% OPACO Y SÓLIDO) -->
<div id="csOrderModal" class="hidden fixed inset-0 flex items-center justify-center p-4 z-[9999999]" style="background-color: rgba(0, 0, 0, 0.85) !important;" onclick="if(event.target===this)closeOrderModal()">
  <!-- Ventana Modal 100% Sólida Sin Transparencias -->
  <div class="relative w-full max-w-md rounded-3xl p-6 md:p-8 text-white shadow-2xl" style="background-color: #0b1120 !important; background: #0b1120 !important; opacity: 1 !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important; border: 1.5px solid #23304b !important; box-shadow: 0 25px 60px -5px rgba(0, 0, 0, 0.95) !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
    <button type="button" onclick="closeOrderModal()" class="cursor-pointer absolute top-4 right-4 text-gray-400 hover:text-white text-3xl font-bold leading-none p-2">&times;</button>
    
    <div class="text-center mb-6">
      <img src="{{ 'logo-clean-white.png' | asset_url }}" alt="World TV" class="h-8 mx-auto object-contain mb-3" style="max-height: 32px !important;">
      <div class="font-display text-xl sm:text-2xl font-black text-white" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Selecciona tu Kit de Colasteel</div>
      <p class="text-xs text-cyan mt-1 font-semibold" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">🚚 Despacho prioritario 100% gratis a toda Colombia</p>
    </div>

    <!-- Opciones de paquete (1, 2 o 3) con fondos 100% sólidos -->
    <div class="space-y-3 mb-6">
      <!-- Kit 1 -->
      <div class="cs-mod-pkg flex items-center justify-between p-3.5 rounded-2xl cursor-pointer transition-all" data-pkg="1" onclick="modalSelectPkg(1)" style="background-color: #131b2e !important; background: #131b2e !important; border: 1.5px solid #23304b !important; opacity: 1 !important;">
        <div class="flex items-center gap-3">
          <span class="cs-mod-radio size-5 rounded-full flex items-center justify-center" style="border: 2px solid rgba(255, 255, 255, 0.4); background-color: transparent;"></span>
          <div>
            <span class="text-sm font-bold block text-white" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">1 Frasco Individual</span>
            <span class="text-xs text-slate-400" style="font-family: 'Inter', sans-serif !important;">Tratamiento para 20 días (500 ml)</span>
          </div>
        </div>
        <span class="font-display text-sm font-extrabold text-white" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$101.031</span>
      </div>

      <!-- Kit 2 (Recomendado) -->
      <div class="cs-mod-pkg selected flex items-center justify-between p-3.5 rounded-2xl cursor-pointer transition-all" data-pkg="2" onclick="modalSelectPkg(2)" style="background-color: #182542 !important; background: #182542 !important; border: 2px solid #3b82f6 !important; opacity: 1 !important;">
        <div class="flex items-center gap-3">
          <span class="cs-mod-radio checked size-5 rounded-full flex items-center justify-center" style="border: 2px solid #3b82f6; background-color: #3b82f6;">
            <span style="display:block;width:8px;height:8px;border-radius:9999px;background-color:#ffffff;"></span>
          </span>
          <div>
            <span class="text-sm font-bold block text-white" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Paquete x 2 Frascos</span>
            <span class="text-[11px] text-cyan font-bold" style="font-family: 'Inter', sans-serif !important;">RECOMENDADO · Ahorras $22.262</span>
          </div>
        </div>
        <span class="font-display text-sm font-extrabold text-cyan" style="color: #38bdf8 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">$179.800</span>
      </div>

      <!-- Kit 3 -->
      <div class="cs-mod-pkg flex items-center justify-between p-3.5 rounded-2xl cursor-pointer transition-all" data-pkg="3" onclick="modalSelectPkg(3)" style="background-color: #131b2e !important; background: #131b2e !important; border: 1.5px solid #23304b !important; opacity: 1 !important;">
        <div class="flex items-center gap-3">
          <span class="cs-mod-radio size-5 rounded-full flex items-center justify-center" style="border: 2px solid rgba(255, 255, 255, 0.4); background-color: transparent;"></span>
          <div>
            <span class="text-sm font-bold block text-white" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">Paquete x 3 Frascos</span>
            <span class="text-[11px] text-emerald-400 font-bold" style="font-family: 'Inter', sans-serif !important;">MÁXIMO AHORRO · Ahorras $81.843</span>
          </div>
        </div>
        <span class="font-display text-sm font-extrabold text-white" style="font-family: 'Plus Jakarta Sans', sans-serif !important;">$221.250</span>
      </div>
    </div>

    <!-- 2 Botones de Acción -->
    <div class="space-y-3">
      <!-- Botón 1: Comprar ahora (Pago oficial Shopify) -->
      <button type="button" id="csModalCheckoutBtn" onclick="goToOfficialCheckout()" class="cursor-pointer w-full rounded-2xl py-4 px-6 text-center font-display text-base font-extrabold uppercase text-white shadow-cta transition-transform hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important; color: #ffffff !important; font-family: 'Plus Jakarta Sans', sans-serif !important; min-height: 52px !important;">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/></svg>
        <span>COMPRAR AHORA ➔</span>
      </button>

      <!-- Botón 2: Pedir asesoría por WhatsApp -->
      <a href="https://wa.me/573170662156?text=Hola!%20Quiero%20saber%20sobre%20el%20Cloruro%20de%20Magnesio%20-%20Colasteel." target="_blank" rel="noopener noreferrer" class="cursor-pointer w-full rounded-2xl border-2 border-[#25D366] py-3.5 px-6 text-center font-display text-sm font-extrabold uppercase text-[#25D366] transition-transform hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2" style="background-color: rgba(37, 211, 102, 0.15) !important; color: #25D366 !important; font-family: 'Plus Jakarta Sans', sans-serif !important; min-height: 50px !important;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm.01 1.67c2.2 0 4.26.86 5.82 2.42a8.19 8.19 0 0 1 2.41 5.82c0 4.54-3.7 8.24-8.24 8.24-1.44 0-2.85-.38-4.08-1.1l-.29-.17-3.04.8 1.05-2.95-.19-.31a8.19 8.19 0 0 1-1.25-4.33c0-4.54 3.7-8.24 8.24-8.24zm4.52 11.66c-.25-.13-1.47-.72-1.7-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.13-1.06-.39-2.02-1.24-.74-.66-1.25-1.48-1.39-1.73-.14-.25-.01-.39.11-.51.11-.11.25-.29.37-.44.13-.14.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.47c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1 0 1.24.9 2.44 1.03 2.61.13.17 1.77 2.7 4.29 3.79.6.26 1.07.41 1.44.53.6.19 1.15.16 1.58.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.07.15-1.18-.06-.11-.22-.17-.47-.29z"/></svg>
        <span>Pedir Asesoría por WhatsApp</span>
      </a>
    </div>
  </div>
</div>

<script>"""

new_content = modal_pattern.sub(new_modal_html, new_content)

# Update modalSelectPkg javascript to guarantee solid colors
script_pattern = re.compile(r'window\.modalSelectPkg = function\(pkgId\) \{.*?^\s*\};\s*window\.goToOfficialCheckout', re.DOTALL | re.MULTILINE)
new_modal_script = """window.modalSelectPkg = function(pkgId) {
    selectedPackage = pkgId;
    document.querySelectorAll('.cs-mod-pkg').forEach(function(el) {
      var isCur = parseInt(el.getAttribute('data-pkg')) === pkgId;
      var radio = el.querySelector('.cs-mod-radio');
      if (isCur) {
        el.classList.add('selected');
        el.style.backgroundColor = '#182542';
        el.style.borderColor = '#3b82f6';
        el.style.borderWidth = '2px';
        if (radio) {
          radio.classList.add('checked');
          radio.style.backgroundColor = '#3b82f6';
          radio.style.borderColor = '#3b82f6';
          radio.innerHTML = '<span style="display:block;width:8px;height:8px;border-radius:9999px;background-color:#ffffff;"></span>';
        }
      } else {
        el.classList.remove('selected');
        el.style.backgroundColor = '#131b2e';
        el.style.borderColor = '#23304b';
        el.style.borderWidth = '1.5px';
        if (radio) {
          radio.classList.remove('checked');
          radio.style.backgroundColor = 'transparent';
          radio.style.borderColor = 'rgba(255, 255, 255, 0.4)';
          radio.innerHTML = '';
        }
      }
    });
  };

  window.goToOfficialCheckout"""

new_content = script_pattern.sub(new_modal_script, new_content)

# Save snippets/landing-colasteel.liquid
with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Saved snippets/landing-colasteel.liquid successfully!")

