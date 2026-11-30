const fs = require('fs');

let html = fs.readFileSync('scratch/blueline_live_dump.html', 'utf8');

// 1. Extract body content
const bodyMatch = html.match(/<body[^>]*>([\s\S]*?)<\/body>/i);
if (!bodyMatch) {
  console.error("No body found");
  process.exit(1);
}
let body = bodyMatch[1];

// 2. Remove Nuxt scripts and trackers at the end of body
body = body.replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, (match) => {
  if (match.includes('__NUXT__') || match.includes('gtag') || match.includes('clarity') || match.includes('facebook') || match.includes('tiktok')) {
    return '';
  }
  return match;
});

function buildFinal(isLiquid) {
  const asset = (file) => isLiquid ? `{{ '${file}' | asset_url }}` : `assets/${file}`;

  let out = body;

  // Header Logo replacement
  out = out.replace(/src="[^"]*logo-blue-line[^"]*"/g, `src="${asset('logo-clean-white.png')}" style="max-height: 38px !important; width: auto !important;"`);
  out = out.replace(/alt="Blue Line"/g, 'alt="World TV Colombia"');

  // Hero Image replacement (User's banner!)
  out = out.replace(/src="\/__l5e\/assets-v1\/495a88c1-b116-4ff9-a0e0-f1df9f49bb2b\/portada\.webp"/g, `src="${asset('colasteel_banner_hero.png')}"`);
  out = out.replace(/alt="Blue Line jarabe con colágeno hidrolizado"/g, 'alt="Colasteel Cloruro de Magnesio con Colágeno"');

  // Hero Copy replacements
  out = out.replace(/RSA-0089-2025/g, 'RSA-0012879-2021');
  out = out.replace(/7\.492 opiniones/g, '12.450 opiniones');
  out = out.replace(/el jarabe con colágeno hidrolizado que acompaña tus articulaciones todos los días/g, 'la fórmula líquida con Cloruro de Magnesio y Colágeno que acompaña tus articulaciones todos los días');
  out = out.replace(/Colágeno hidrolizado 100% líquido que acompaña tus articulaciones todos los días/g, 'Fórmula líquida con Cloruro de Magnesio puro, Colágeno y Complejo B para movilidad y articulaciones sin dolor.');
  out = out.replace(/Natural, endulzado con yacón/g, 'Delicioso sabor a uva, sin azúcar');

  // Price box in Hero
  out = out.replace(/>\$50\.000</g, '>$101.031<');
  out = out.replace(/>\$77\.900</g, '>$127.500<');
  out = out.replace(/>-<!-- -->36<!-- -->%</g, '>-21%<');
  out = out.replace(/>-36%</g, '>-21%<');
  out = out.replace(/Ahorras <!-- -->\$27\.900/g, 'Ahorras $26.469');
  out = out.replace(/Ahorras \$27\.900/g, 'Ahorras $26.469');

  // Global Brand replaces
  out = out.replace(/CONFIANZA BLUE LINE/g, 'CALIDAD Y CONFIANZA');
  out = out.replace(/Blue Line es/g, 'Colasteel es');
  out = out.replace(/Blue Line líquido/g, 'Colasteel líquido');
  out = out.replace(/Sin Blue Line/g, 'Sin Colasteel');
  out = out.replace(/Con Blue Line/g, 'Con Colasteel');
  out = out.replace(/Blue Line fue creado/g, 'Colasteel fue creado');
  out = out.replace(/su jarabe Blue Line/g, 'Colasteel');
  out = out.replace(/QUIERO BLUE LINE/g, 'QUIERO COLASTEEL AHORA');
  out = out.replace(/jarabe Blue Line/g, 'Colasteel Líquido');
  out = out.replace(/Blue Line/g, 'Colasteel');
  out = out.replace(/QUIERO PROBAR COLASTEEL/g, 'QUIERO COLASTEEL AHORA');

  // Section 3 Lifestyle image replacement
  out = out.replace(/src="\/__l5e\/assets-v1\/b0454c2c-d4d3-4fe6-8b3c-ead69243d301\/pareja-real\.jpg"/g, `src="${asset('colasteel_banner_hero.png')}"`);

  // Section 4 Ingredients: Replace with the 5 Colasteel ingredients
  const colasteelIngHtml = `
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
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="${asset('cloruro.png')}" alt="Cloruro de Magnesio" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Cloruro de Magnesio</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Fija el calcio directamente en los huesos, relaja la musculatura tensa y ayuda a disolver calcificaciones dolorosas.</p>
      </div>
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="${asset('colageno.png')}" alt="Colágeno Hidrolizado" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Colágeno Hidrolizado</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Proteína biodisponible que promueve la elasticidad, amortiguación y regeneración natural de cartílagos, tendones y ligamentos.</p>
      </div>
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="${asset('complejoB.png')}" alt="Complejo B" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Complejo B (B1, B2, B6, B12)</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Sinergia vitamínica que cuida y desinflama las terminaciones nerviosas, reduce el cansancio y apoya el metabolismo celular.</p>
      </div>
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="${asset('extractodete.png')}" alt="Extracto de Té Verde" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Extracto de Té Verde</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Poderoso fitonutriente antioxidante que neutraliza los radicales libres y protege las articulaciones frente al desgaste celular.</p>
      </div>
      <div class="flex flex-col items-center rounded-2xl border border-on-dark/10 bg-on-dark/[0.03] p-6 text-center shadow-soft sm:col-span-2 lg:col-span-1">
        <div class="mb-4 flex size-20 items-center justify-center rounded-2xl bg-brand/20 p-2">
          <img src="${asset('uba.png')}" alt="Delicioso Sabor a Uva" class="size-14 object-contain">
        </div>
        <h3 class="font-display text-lg font-bold text-on-dark">Delicioso Sabor a Uva Natural</h3>
        <p class="mt-2 text-sm text-on-dark-muted leading-relaxed">Agradable y refrescante. Cero sabor amargo a medicina, cero polvos que se apelmazan y sin maltratar tu estómago.</p>
      </div>
    </div>
  </div>
</section>
`;
  out = out.replace(/<section data-testid="ingredients"[\s\S]*?<\/section>/i, colasteelIngHtml);

  // Section 7 Pricing Combos replacement with official Colasteel prices and bottle images
  const colasteelPricingHtml = `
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
          <img src="${asset('cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png')}" alt="1 Frasco Colasteel" class="max-h-40 w-auto object-contain">
        </div>
        <div class="mt-auto">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-extrabold text-navy">$101.031</span>
            <span class="text-sm font-medium text-muted-foreground line-through">$127.500</span>
          </div>
          <p class="text-xs font-semibold text-cta-dark mt-1">Envío Gratis Incluido</p>
          <button type="button" onclick="openOrderModal(1)" class="cursor-pointer mt-4 w-full rounded-2xl bg-navy py-3.5 text-center font-display text-sm font-extrabold uppercase text-white shadow-soft transition-transform hover:scale-[1.02] active:scale-[0.98]">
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
          <img src="${asset('cloruroX2.png')}" alt="Paquete 2 Frascos Colasteel" class="max-h-40 w-auto object-contain">
        </div>
        <div class="mt-auto">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-extrabold text-brand">$179.800</span>
            <span class="text-sm font-medium text-muted-foreground line-through">$202.062</span>
          </div>
          <p class="text-xs font-bold text-cta-dark mt-1">¡Ahorras $22.262 + Envío Gratis!</p>
          <button type="button" onclick="openOrderModal(2)" class="cursor-pointer mt-4 w-full rounded-2xl bg-cta-gradient py-4 text-center font-display text-sm font-extrabold uppercase text-white shadow-cta transition-transform hover:scale-[1.02] active:scale-[0.98]">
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
          <img src="${asset('cloruroX3.png')}" alt="Paquete 3 Frascos Colasteel" class="max-h-40 w-auto object-contain">
        </div>
        <div class="mt-auto">
          <div class="flex items-baseline gap-2">
            <span class="font-display text-3xl font-extrabold text-navy">$221.250</span>
            <span class="text-sm font-medium text-muted-foreground line-through">$303.093</span>
          </div>
          <p class="text-xs font-semibold text-emerald-600 mt-1">¡Ahorras $81.843 + Envío Gratis!</p>
          <button type="button" onclick="openOrderModal(3)" class="cursor-pointer mt-4 w-full rounded-2xl bg-navy py-3.5 text-center font-display text-sm font-extrabold uppercase text-white shadow-soft transition-transform hover:scale-[1.02] active:scale-[0.98]">
            Pedir el Paquete x 3
          </button>
        </div>
      </div>
    </div>
  </div>
</section>
`;
  out = out.replace(/<section data-testid="pricing"[\s\S]*?<\/section>/i, colasteelPricingHtml);

  // Wire all buttons to openOrderModal
  out = out.replace(/<button([^>]*)>/gi, (match, attrs) => {
    if (attrs.includes('onclick')) return match;
    return `<button${attrs} onclick="openOrderModal(2)">`;
  });

  // Append Modal and Sticky Bar
  const extras = `
<div id="csStickyBar" class="fixed bottom-0 left-0 right-0 z-50 flex items-center justify-between border-t border-on-dark/10 bg-noche/95 px-4 py-3 backdrop-blur-md">
  <div class="flex flex-col">
    <span class="text-[11px] font-semibold uppercase text-cyan">Envío Gratis a Colombia</span>
    <span id="stickyBarPrice" class="font-display text-lg font-extrabold text-white">$179.800 COP</span>
  </div>
  <button type="button" onclick="openOrderModal(2)" class="cursor-pointer inline-flex items-center gap-2 rounded-xl bg-cta-gradient px-5 py-2.5 font-display text-sm font-extrabold uppercase text-white shadow-cta transition-transform hover:scale-105 active:scale-95">
    Pedir Contra Entrega →
  </button>
</div>

<div id="csOrderModal" class="hidden fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/75 backdrop-blur-sm">
  <div class="relative w-full max-w-md rounded-3xl bg-noche border border-on-dark/15 p-6 shadow-2xl text-white max-h-[90vh] overflow-y-auto">
    <button type="button" onclick="closeOrderModal()" class="absolute top-4 right-4 text-gray-400 hover:text-white text-2xl font-bold leading-none">&times;</button>
    <div class="text-center mb-4">
      <img src="${asset('logo-clean-white.png')}" alt="World TV" class="h-8 mx-auto object-contain mb-2" style="max-height: 32px !important;">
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
(function() {
  var packages = {
    1: { name: '1 Frasco Colasteel (500 ml)', price: '$101.031 COP' },
    2: { name: 'Paquete x 2 Frascos Colasteel [MÁS VENDIDO]', price: '$179.800 COP' },
    3: { name: 'Paquete x 3 Frascos Colasteel [MÁXIMO AHORRO]', price: '$221.250 COP' }
  };

  var currentPkg = 2;

  window.openOrderModal = function(pkgId) {
    if (window.Shopify && window.Shopify.designMode) {
      console.log('Modal deshabilitado en editor de Shopify para facilitar edición');
      return;
    }
    var modal = document.getElementById('csOrderModal');
    if (modal) {
      modal.classList.remove('hidden');
      document.body.style.overflow = 'hidden';
      if (pkgId) modalSelectPkg(pkgId);
    }
  };

  window.closeOrderModal = function() {
    var modal = document.getElementById('csOrderModal');
    if (modal) {
      modal.classList.add('hidden');
      document.body.style.overflow = '';
    }
  };

  window.modalSelectPkg = function(pkgId) {
    currentPkg = pkgId;
    var pkgData = packages[pkgId] || packages[2];

    document.querySelectorAll('.cs-mod-pkg').forEach(function(el) {
      var p = parseInt(el.getAttribute('data-pkg'));
      var radio = el.querySelector('.cs-mod-radio');
      if (p === pkgId) {
        el.classList.add('selected', 'border-brand', 'bg-brand/10');
        el.classList.remove('border-on-dark/15', 'bg-on-dark/5');
        if (radio) {
          radio.classList.add('checked', 'border-brand', 'bg-brand');
          radio.classList.remove('border-on-dark/40');
        }
      } else {
        el.classList.remove('selected', 'border-brand', 'bg-brand/10');
        el.classList.add('border-on-dark/15', 'bg-on-dark/5');
        if (radio) {
          radio.classList.remove('checked', 'border-brand', 'bg-brand');
          radio.classList.add('border-on-dark/40');
        }
      }
    });

    var submitBtn = document.getElementById('csSubmitBtn');
    if (submitBtn) {
      submitBtn.innerText = '🚚 Confirmar Pedido Contraentrega - ' + pkgData.price;
    }

    var stPrice = document.getElementById('stickyBarPrice');
    if (stPrice) {
      stPrice.innerText = pkgData.price;
    }
  };

  var ciudadesPorDepto = {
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

  window.handleDeptoChange = function(depto) {
    var citySelect = document.getElementById('csCity');
    if (!citySelect) return;
    citySelect.innerHTML = '';
    if (ciudadesPorDepto[depto]) {
      citySelect.disabled = false;
      citySelect.classList.remove('opacity-50');
      ciudadesPorDepto[depto].forEach(function(c) {
        var opt = document.createElement('option');
        opt.value = c;
        opt.textContent = c;
        citySelect.appendChild(opt);
      });
    } else {
      citySelect.disabled = true;
      citySelect.classList.add('opacity-50');
      var defOpt = document.createElement('option');
      defOpt.value = '';
      defOpt.textContent = 'Primero depto';
      citySelect.appendChild(defOpt);
    }
  };

  window.handleModalSubmit = function(e) {
    e.preventDefault();
    var name = document.getElementById('csName').value;
    var phone = document.getElementById('csPhone').value;
    var addr = document.getElementById('csAddress').value;
    var deptoEl = document.getElementById('csDepto');
    var depto = deptoEl.options[deptoEl.selectedIndex].text;
    var city = document.getElementById('csCity').value;
    var pkg = packages[currentPkg];

    if (!name || !phone || !addr || !city) {
      alert('Por favor completa todos los campos requeridos (*)');
      return;
    }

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
  };

  // Accordion FAQ toggle logic
  document.addEventListener('click', function(e) {
    var trigger = e.target.closest('button[data-state]');
    if (trigger) {
      var state = trigger.getAttribute('data-state');
      var contentId = trigger.getAttribute('aria-controls');
      var content = contentId ? document.getElementById(contentId) : trigger.nextElementSibling;
      if (state === 'closed') {
        trigger.setAttribute('data-state', 'open');
        if (content) content.removeAttribute('hidden');
      } else {
        trigger.setAttribute('data-state', 'closed');
        if (content) content.setAttribute('hidden', '');
      }
    }
    
    var modal = document.getElementById('csOrderModal');
    if (modal && e.target === modal) {
      closeOrderModal();
    }
  });
})();
</script>
`;

  return out + extras;
}

// Write the files
const cssContent = fs.readFileSync('scratch/blueline_styles.css', 'utf8');

// 1. CSS
fs.writeFileSync('shopify-theme/assets/landing-colasteel.css', cssContent);
fs.writeFileSync('assets/landing-colasteel.css', cssContent);

// 2. Liquid
const liquidSnippet = `{% comment %}
  Colasteel® - Cloruro de Magnesio Líquido con Colágeno
  Réplica Exacta 1:1 de Blue Line Colombia
{% endcomment %}

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{ 'landing-colasteel.css' | asset_url }}">

<div class="overflow-x-clip font-sans text-foreground antialiased selection:bg-brand selection:text-white">
${buildFinal(true)}
</div>
`;

fs.writeFileSync('shopify-theme/snippets/landing-colasteel.liquid', liquidSnippet);
fs.writeFileSync('snippets/landing-colasteel.liquid', liquidSnippet);

// 3. Local HTML
const localHtml = `<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Colasteel® – Cloruro de Magnesio Líquido con Colágeno | World TV Colombia</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
${cssContent}
  </style>
</head>
<body class="overflow-x-clip font-sans text-foreground antialiased selection:bg-brand selection:text-white" style="margin: 0; padding: 0;">
${buildFinal(false)}
</body>
</html>
`;

fs.writeFileSync('cloruro-de-magnesio.html', localHtml);
console.log('TRANSFORMED LIVE BLUELINE DUMP INTO 100% IDENTICAL COLASTEEL REPLICA!');
