const fs = require('fs');

// 1. Read the blueline stylesheet
const cssContent = fs.readFileSync('scratch/blueline_styles.css', 'utf8');

// 2. Read the blueline parsed sections
const sectionsData = JSON.parse(fs.readFileSync('scratch/blueline_parsed_sections.json', 'utf8'));

console.log('Generating identical Colasteel landing page based on Blue Line...');

// Let's create the interactive script for modal, FAQ, sticky bar, and package selection
const interactiveJs = `
<script>
document.addEventListener('DOMContentLoaded', function() {
  // 1. Modal open / close logic
  const modalOverlay = document.getElementById('orderModalOverlay');
  const modalCloseBtn = document.getElementById('closeModalBtn');
  const openModalBtns = document.querySelectorAll('[data-open-modal], button:not(#submitOrderBtn):not(#closeModalBtn):not([data-faq-btn])');

  function openModal(pkg) {
    if (modalOverlay) {
      modalOverlay.classList.remove('hidden');
      document.body.style.overflow = 'hidden';
      if (pkg) {
        selectPackage(pkg);
      }
    }
  }

  function closeModal() {
    if (modalOverlay) {
      modalOverlay.classList.add('hidden');
      document.body.style.overflow = '';
    }
  }

  openModalBtns.forEach(btn => {
    // Check if it's a CTA button
    const text = btn.innerText || '';
    if (text.includes('PEDIR') || text.includes('QUIERO') || text.includes('COMPRAR') || text.includes('ORDENAR') || btn.hasAttribute('data-open-modal')) {
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        e.stopPropagation();
        let pkg = 2; // default 2 frascos
        if (text.includes('1') || text.includes('UN')) pkg = 1;
        if (text.includes('3') || text.includes('TRES') || text.includes('MEJOR PRECIO')) pkg = 3;
        openModal(pkg);
      });
    }
  });

  if (modalCloseBtn) {
    modalCloseBtn.addEventListener('click', closeModal);
  }

  if (modalOverlay) {
    modalOverlay.addEventListener('click', function(e) {
      if (e.target === modalOverlay) closeModal();
    });
  }

  // 2. Package selection in Modal & Sticky Bar
  const packages = {
    1: { name: '1 Frasco Colasteel (500 ml)', priceText: '$101.031 COP', price: 101031, note: 'Tratamiento 20 días' },
    2: { name: 'Paquete x 2 Frascos [MÁS VENDIDO]', priceText: '$179.800 COP', price: 179800, note: 'Tratamiento 40 días ($89.900 c/u)' },
    3: { name: 'Paquete x 3 Frascos [MÁXIMO AHORRO]', priceText: '$221.250 COP', price: 221250, note: 'Tratamiento 60 días ($73.750 c/u)' }
  };

  let currentPkg = 2;

  function selectPackage(pkgId) {
    currentPkg = pkgId;
    const pkgData = packages[pkgId] || packages[2];
    
    // Update radio buttons or visual cards in modal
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

    // Update submit button text
    const submitBtn = document.getElementById('submitOrderBtn');
    if (submitBtn) {
      submitBtn.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-5 shrink-0"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg> <span>Confirmar Pedido Contraentrega - ' + pkgData.priceText + '</span>';
    }

    // Update sticky bar price if present
    const stickyPrice = document.getElementById('stickyPriceText');
    if (stickyPrice) stickyPrice.innerText = pkgData.priceText;
  }

  window.selectPackage = selectPackage;

  document.querySelectorAll('.pkg-card-selector').forEach(card => {
    card.addEventListener('click', function() {
      const id = this.getAttribute('data-pkg-id');
      selectPackage(parseInt(id));
    });
  });

  // 3. Department & City selector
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
    "NSA": ["Cúcuta", "Ocaña", "Villa del Rosario", "Los Patios", "Pamplona"],
    "CAS": ["Yopal", "Aguazul", "Villanueva", "Tauramena"],
    "SUC": ["Sincelejo", "Corozal", "San Marcos", "Tolú"]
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
        opt.textContent = 'Primero selecciona departamento';
        ciudadSelect.appendChild(opt);
      }
    });
  }

  // 4. Form Submit (COD to WhatsApp or Shopify Gateway)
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

      // Format WhatsApp message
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
      closeModal();
    });
  }

  // 5. Accordion FAQ
  document.querySelectorAll('[data-faq-btn]').forEach(btn => {
    btn.addEventListener('click', function() {
      const content = this.nextElementSibling;
      const icon = this.querySelector('svg');
      const isExpanded = this.getAttribute('aria-expanded') === 'true';

      this.setAttribute('aria-expanded', !isExpanded);
      if (isExpanded) {
        content.classList.add('hidden');
        if (icon) icon.style.transform = 'rotate(0deg)';
      } else {
        content.classList.remove('hidden');
        if (icon) icon.style.transform = 'rotate(180deg)';
      }
    });
  });

  // 6. Before / After Toggle in Section 2
  const tabBefore = document.getElementById('tabBeforeBtn');
  const tabAfter = document.getElementById('tabAfterBtn');
  const contentBefore = document.getElementById('contentBefore');
  const contentAfter = document.getElementById('contentAfter');

  if (tabBefore && tabAfter && contentBefore && contentAfter) {
    tabBefore.addEventListener('click', function() {
      tabBefore.classList.add('bg-white', 'text-navy', 'shadow-sm');
      tabBefore.classList.remove('text-muted-foreground');
      tabAfter.classList.remove('bg-white', 'text-navy', 'shadow-sm');
      tabAfter.classList.add('text-muted-foreground');
      contentBefore.classList.remove('hidden');
      contentAfter.classList.add('hidden');
    });

    tabAfter.addEventListener('click', function() {
      tabAfter.classList.add('bg-white', 'text-navy', 'shadow-sm');
      tabAfter.classList.remove('text-muted-foreground');
      tabBefore.classList.remove('bg-white', 'text-navy', 'shadow-sm');
      tabBefore.classList.add('text-muted-foreground');
      contentAfter.classList.remove('hidden');
      contentBefore.classList.add('hidden');
    });
  }

  // 7. Make all elements with inline opacity:0 visible
  document.querySelectorAll('[style*="opacity:0"], [style*="opacity: 0"]').forEach(el => {
    el.style.opacity = '1';
    el.style.transform = 'none';
    el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  });
});
</script>
`;

// Build the Modal HTML structure using Blue Line's exact CSS classes
const modalHtml = `
<!-- RADIX DIALOG ORDER MODAL (100% BLUELINE COD DESIGN) -->
<div id="orderModalOverlay" class="fixed inset-0 z-50 flex items-center justify-center bg-black/80 p-4 overflow-y-auto hidden">
  <div class="relative w-full max-w-lg rounded-2xl bg-background shadow-2xl border border-form-line overflow-hidden my-auto max-h-[92dvh] flex flex-col">
    <!-- Modal Header -->
    <div class="relative flex h-14 shrink-0 items-center justify-center border-b border-form-line bg-background px-4">
      <img alt="World TV Colombia" class="h-8 w-auto object-contain" src="/assets/logo.png" onerror="this.src='https://worldtvcolombia.myshopify.com/cdn/shop/files/logo-trimmed.png'">
      <button id="closeModalBtn" type="button" class="absolute right-4 top-4 rounded-full p-1 text-muted-foreground hover:text-foreground transition-colors">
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
        <div data-pkg-id="1" class="pkg-card-selector flex items-center justify-between p-3 rounded-xl border border-form-line cursor-pointer hover:border-brand transition-all">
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
        <div data-pkg-id="2" class="pkg-card-selector flex items-center justify-between p-3 rounded-xl border-2 border-brand bg-form-blue-soft/60 cursor-pointer transition-all relative">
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
        <div data-pkg-id="3" class="pkg-card-selector flex items-center justify-between p-3 rounded-xl border border-form-line cursor-pointer hover:border-brand transition-all relative">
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

<!-- STICKY BOTTOM BAR (MOBILE & DESKTOP) -->
<div class="fixed bottom-0 inset-x-0 z-40 bg-noche/95 backdrop-blur-md border-t border-on-dark/15 px-4 py-2.5 flex items-center justify-between gap-3 shadow-2xl">
  <div class="flex flex-col">
    <div class="text-[11px] text-on-dark-muted font-medium">Envío Gratis a Toda Colombia</div>
    <div id="stickyPriceText" class="text-[18px] md:text-[22px] font-extrabold text-white leading-tight">$179.800 COP</div>
  </div>
  <button data-open-modal type="button" class="flex h-11 md:h-12 items-center justify-center gap-2 rounded-xl bg-buy-gradient px-5 font-display text-sm md:text-base font-bold text-white shadow-lg shadow-form-ok/30 active:scale-95 cursor-pointer shine animate-buy">
    <span>PEDIR CONTRA ENTREGA</span>
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
  </button>
</div>
`;

console.log('Building full page HTML...');

// 3. Transform sections to match Colasteel info
// Section 0: Hero
let heroHtml = sectionsData.sections[0].html;
heroHtml = heroHtml
  .replace(/Blue Line jarabe con colágeno hidrolizado/g, 'Cloruro de Magnesio Líquido con Colágeno Colasteel')
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel')
  .replace(/jarabe con colágeno hidrolizado que acompaña tus articulaciones todos los días/g, 'fórmula líquida con Cloruro de Magnesio puro, Colágeno y Complejo B que regenera tus articulaciones')
  .replace(/\$50\.000/g, '$101.031')
  .replace(/\$70\.000/g, '$127.500')
  .replace(/RSA-0089-2025/g, 'RSA-0012879-2021');

// Replace hero product image with Colasteel placeholder / current image
heroHtml = heroHtml.replace(
  /<img[^>]+data-testid="hero-image"[^>]*>|<img[^>]+alt="[^"]*colágeno[^"]*"[^>]*>/i,
  `<div class="relative mx-auto flex items-center justify-center p-4">
     <div class="relative overflow-hidden rounded-3xl border border-white/10 bg-gradient-to-b from-white/10 to-transparent p-6 shadow-2xl backdrop-blur-sm">
       <span class="absolute top-4 left-4 rounded-full bg-cyan/20 px-3 py-1 text-xs font-bold text-cyan border border-cyan/40">Fórmula Líquida 500 ml</span>
       <img src="/assets/cloruro.png" onerror="this.src='https://worldtvcolombia.myshopify.com/cdn/shop/files/cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png'" alt="Colasteel Cloruro de Magnesio con Colágeno" class="max-h-[420px] w-auto object-contain mx-auto drop-shadow-[0_20px_35px_rgba(0,0,0,0.6)]">
       <div class="mt-4 text-center">
         <span class="text-xs text-on-dark-muted font-semibold">Registro Sanitario INVIMA RSA-0012879-2021</span>
       </div>
     </div>
   </div>`
);

// Section 1: Por qué somos tu mejor opción
let sec1Html = sectionsData.sections[1].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel')
  .replace(/CONFIANZA BLUE LINE/g, 'MÁXIMA ABSORCIÓN');

// Section 2: ¿Te pasa esto?
let sec2Html = sectionsData.sections[2].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 3: Vuelve a disfrutar cada paso (Lifestyle)
let sec3Html = sectionsData.sections[3].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel')
  .replace(/<img[^>]+src="[^"]*pareja[^"]*"[^>]*>/i, `
    <div class="relative overflow-hidden rounded-3xl border border-border bg-gradient-to-br from-brand/10 to-transparent p-8 text-center flex flex-col items-center justify-center min-h-[340px]">
      <div class="size-20 rounded-full bg-brand/15 flex items-center justify-center mb-4 text-brand">
        <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/></svg>
      </div>
      <h4 class="text-2xl font-extrabold text-navy mb-2">Recupera la Alegría del Movimiento</h4>
      <p class="text-muted-foreground text-sm max-w-sm">[Espacio para Foto de Vida Sana / Movimiento]</p>
    </div>
  `);

// Section 4: Lo que hay en cada cucharada (Ingredientes)
let sec4Html = sectionsData.sections[4].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 5: Cómo se toma
let sec5Html = sectionsData.sections[5].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 6: Evolución
let sec6Html = sectionsData.sections[6].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 7: Pricing / Combos
let sec7Html = sectionsData.sections[7].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel')
  .replace(/\$50\.000/g, '$101.031')
  .replace(/\$80\.000/g, '$179.800')
  .replace(/\$100\.000/g, '$221.250')
  .replace(/Ahorras \$120\.000/g, 'Ahorras $81.843')
  .replace(/Ahorras \$50\.000/g, 'Ahorras $22.262');

// Section 8: Reseñas
let sec8Html = sectionsData.sections[8].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 9: Comparativa
let sec9Html = sectionsData.sections[9].html
  .replace(/¿Por qué Blue Line y no cápsulas comunes\?/g, '¿Por qué Colasteel frente a otras opciones?')
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 10: Garantía
let sec10Html = sectionsData.sections[10].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 11: FAQ
let sec11Html = sectionsData.sections[11].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Section 12: Final CTA
let sec12Html = sectionsData.sections[12].html
  .replace(/Blue Line/g, 'Colasteel')
  .replace(/blue-line/g, 'colasteel');

// Header HTML
let headerHtml = `
<header class="sticky top-0 z-40 h-14 border-b border-on-dark/8 bg-noche transition-transform duration-300 md:h-16">
  <div class="mx-auto flex h-full max-w-6xl items-center justify-between px-4">
    <div class="flex items-center gap-2">
      <img src="/assets/logo.png" onerror="this.src='https://worldtvcolombia.myshopify.com/cdn/shop/files/logo-white-text.png'" alt="World TV Colombia" class="h-8 md:h-10 w-auto object-contain">
    </div>
    <div class="hidden md:flex items-center gap-4 text-xs font-semibold text-on-dark-muted">
      <span class="inline-flex items-center gap-1.5"><svg class="size-4 text-cyan" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg> Registro INVIMA RSA-0012879-2021</span>
      <span class="inline-flex items-center gap-1.5"><svg class="size-4 text-form-ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="1" y="3" width="15" height="13"/><polygon points="16 8 20 8 23 11 23 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg> Pago Contra Entrega</span>
    </div>
    <button data-open-modal class="rounded-full bg-buy-gradient px-4 py-2 text-xs md:text-sm font-bold text-white shadow-md active:scale-95 cursor-pointer shine">
      PEDIR AHORA
    </button>
  </div>
</header>
`;

// Footer HTML
let footerHtml = `
<footer class="border-t border-on-dark/10 bg-noche px-4 py-12 text-center pb-24 md:pb-16">
  <img src="/assets/logo.png" onerror="this.src='https://worldtvcolombia.myshopify.com/cdn/shop/files/logo-white-text.png'" alt="World TV Colombia" class="w-auto object-contain mx-auto h-10 mb-6">
  <p class="mx-auto max-w-2xl text-xs leading-relaxed text-on-dark-muted">
    Colasteel® es un suplemento dietario líquido a base de Cloruro de Magnesio, Colágeno Hidrolizado, Complejo B y Extracto de Té. Registro Sanitario INVIMA No. RSA-0012879-2021. Este producto no pretende diagnosticar, tratar, curar o prevenir ninguna enfermedad.
  </p>
  <div class="mt-6 flex flex-wrap justify-center gap-6 text-xs text-on-dark-muted">
    <span>© 2026 World TV Colombia · Todos los derechos reservados</span>
    <span>Atención al Cliente: (+57) 317 066 2156</span>
  </div>
</footer>
`;

// Assemble the complete page
const fullHtml = `<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Cloruro de Magnesio Líquido con Colágeno | Colasteel® – World TV Colombia</title>
  <meta name="description" content="Cloruro de Magnesio Líquido con Colágeno Hidrolizado Colasteel. Absorción rápida 98%, delicioso sabor a uva, sin pastillas pesadas. Envío gratis a toda Colombia y pago contra entrega.">
  
  <!-- Fonts: Inter & Plus Jakarta Sans -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800;900&display=swap" rel="stylesheet">
  
  <style>
${cssContent}
  </style>

  <!-- Custom tweaks to guarantee 100% visibility & smooth interactive feel -->
  <style>
    /* Ensure opacity 0 elements from framer-motion are visible */
    [style*="opacity:0"], [style*="opacity: 0"] {
      opacity: 1 !important;
      transform: none !important;
    }
    .pkg-card-selector.border-brand {
      border-color: var(--brand) !important;
    }
  </style>
</head>
<body class="bg-noche text-foreground font-sans antialiased">
  ${headerHtml}
  
  <main>
    ${heroHtml}
    ${sec1Html}
    ${sec2Html}
    ${sec3Html}
    ${sec4Html}
    ${sec5Html}
    ${sec6Html}
    ${sec7Html}
    ${sec8Html}
    ${sec9Html}
    ${sec10Html}
    ${sec11Html}
    ${sec12Html}
  </main>

  ${footerHtml}
  ${modalHtml}
  ${interactiveJs}
</body>
</html>
`;

fs.writeFileSync('cloruro-de-magnesio.html', fullHtml);
console.log('SUCCESS! cloruro-de-magnesio.html written successfully.');

