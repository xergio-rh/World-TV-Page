with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

# Locate where csStickyBar ends
idx_sticky_end = content.find('<!-- Derecha: Botón con el verde oficial')
idx_bar_close = content.find('</div>\n  </div>\n</div>', idx_sticky_end)
if idx_bar_close == -1:
    idx_bar_close = content.find('</div>\n    </div>\n  </div>\n</div>', idx_sticky_end)
if idx_bar_close == -1:
    idx_bar_close = content.find('</div>\n</div>\n        <span class="font-display')
    if idx_bar_close != -1:
        idx_bar_close += len('</div>\n</div>')

print("Found idx_bar_close at", idx_bar_close)

# Locate where <script> starts
idx_script = content.find('<script>', idx_bar_close)
print("Found idx_script at", idx_script)

complete_modal_html = """

<!-- MODAL DE SELECCIÓN DE KIT Y PAGO OFICIAL (100% OPACO Y SÓLIDO) -->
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

"""

# Replace everything between idx_bar_close and idx_script with complete_modal_html
content = content[:idx_bar_close] + complete_modal_html + content[idx_script:]

with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

with open('shopify-theme/snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

print("Modal fixed and correctly encapsulated in snippets!")

