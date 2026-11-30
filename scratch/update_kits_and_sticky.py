import re

# Read current snippet
with open('snippets/landing-colasteel.liquid', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. NEW STYLED KITS SECTION
new_kits_section = """<!-- SECCIÓN DE KITS DE TRATAMIENTO: DISEÑO ULTRA PREMIUM Y CONVERTIDOR -->
<section id="seccion-paquetes" class="relative overflow-hidden bg-gradient-to-b from-slate-100 via-sky-50/60 to-slate-100 py-16 md:py-24 border-t border-slate-200/60">
  <!-- Brillos sutiles de fondo para profundidad visual -->
  <div class="pointer-events-none absolute -left-20 top-1/4 size-96 rounded-full bg-cyan/10 blur-3xl animate-glow" aria-hidden="true"></div>
  <div class="pointer-events-none absolute -right-20 bottom-1/4 size-96 rounded-full bg-brand/10 blur-3xl animate-glow" aria-hidden="true"></div>

  <div class="relative mx-auto max-w-6xl px-4">
    <!-- Encabezado de Sección -->
    <div class="mx-auto mb-14 max-w-3xl text-center">
      <div class="inline-flex items-center gap-2 rounded-full bg-brand/10 border border-brand/20 px-4 py-1.5 text-xs font-black uppercase tracking-widest text-brand mb-3 shadow-sm">
        <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-sparkles text-brand"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
        <span>SELECCIONA TU TRATAMIENTO OFICIAL</span>
      </div>
      <h2 class="break-words text-3xl sm:text-4xl md:text-5xl font-black text-navy tracking-tight leading-[1.15]">
        Invierte en tu movilidad: <span class="text-gradient">Elige tu Paquete con Envío Gratis</span>
      </h2>
      <p class="mx-auto mt-3 max-w-2xl text-sm sm:text-base text-muted-foreground font-medium">
        Pagas en efectivo en la puerta de tu casa al recibir. Sin riesgos ni tarjetas bancarias.
      </p>

      <!-- Micro badges de garantía -->
      <div class="flex flex-wrap items-center justify-center gap-2 sm:gap-4 mt-5 text-xs font-bold text-slate-600">
        <span class="inline-flex items-center gap-1.5 bg-white px-3 py-1 rounded-full shadow-sm border border-slate-200">
          <svg class="size-4 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path></svg>
          Envío Gratis a Toda Colombia
        </span>
        <span class="inline-flex items-center gap-1.5 bg-white px-3 py-1 rounded-full shadow-sm border border-slate-200">
          <svg class="size-4 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path></svg>
          Pagas al Recibir en Efectivo
        </span>
        <span class="inline-flex items-center gap-1.5 bg-white px-3 py-1 rounded-full shadow-sm border border-slate-200">
          <svg class="size-4 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path></svg>
          Registro INVIMA RSA-0012879-2021
        </span>
      </div>
    </div>

    <!-- Las 3 Tarjetas de Paquetes -->
    <div class="grid grid-cols-1 gap-8 md:grid-cols-3 items-stretch max-w-6xl mx-auto">
      
      <!-- TARJETA 1: 1 FRASCO COLASTEEL -->
      <div class="relative flex flex-col justify-between rounded-3xl bg-white p-6 sm:p-7 shadow-[0_10px_35px_rgba(0,0,0,0.06)] border border-slate-200 hover:shadow-2xl transition-all duration-300 hover:-translate-y-1">
        <div>
          <div class="inline-flex items-center gap-1.5 rounded-full bg-slate-100 border border-slate-200 px-3 py-1 text-[11px] font-bold text-slate-700 uppercase tracking-wider mb-3">
            <span>OPCIÓN INDIVIDUAL · 20 DÍAS</span>
          </div>
          <h3 class="font-display text-2xl font-black text-navy leading-tight">1 Frasco Colasteel</h3>
          <p class="text-xs text-muted-foreground mt-1">Fase de inicio para comprobar el alivio y digestión ligera.</p>
          
          <!-- Contenedor estético de la foto -->
          <div class="relative my-5 flex h-52 items-center justify-center rounded-2xl bg-gradient-to-b from-slate-50 via-sky-50/30 to-slate-100/70 p-4 border border-slate-100 shadow-inner group">
            <img src="{{ 'cloruro_pkg_1.png' | asset_url }}" alt="1 Frasco Colasteel" class="max-h-44 w-auto object-contain transition-transform duration-300 group-hover:scale-105 drop-shadow-[0_10px_16px_rgba(0,0,0,0.12)]">
          </div>

          <!-- Precios -->
          <div class="space-y-1 mb-5">
            <div class="flex items-center gap-2">
              <span class="text-sm font-semibold text-slate-400 line-through decoration-slate-400">$127.500</span>
              <span class="rounded-full bg-sale/15 px-2 py-0.5 text-xs font-black text-sale-soft">-21% DESCUENTO</span>
            </div>
            <div class="font-display text-3xl sm:text-4xl font-black text-navy tracking-tight tabular-nums">
              $101.031 <span class="text-xs font-bold text-slate-400">COP</span>
            </div>
            <span class="text-xs font-semibold text-slate-500 block">Costo: $101.031 por frasco</span>
          </div>

          <!-- Lista de beneficios de valor -->
          <ul class="space-y-2 border-t border-slate-100 pt-4 text-xs text-slate-600 font-medium">
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>Tratamiento para <strong>20 tomas (500 ml)</strong></span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>Cloruro de Magnesio + Colágeno Líquido</span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>🚚 Despacho prioritario <strong>100% Gratis</strong></span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>🤝 Pagas en efectivo al recibir en tu puerta</span>
            </li>
          </ul>
        </div>

        <!-- Botón de compra estilizado con verde oficial -->
        <div class="mt-6 pt-4 border-t border-slate-100">
          <button type="button" onclick="openOrderModal(1)" class="cursor-pointer focus-visible:outline-none inline-flex h-auto min-h-14 w-full items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-4 py-4 text-center font-display text-sm sm:text-base font-extrabold uppercase text-cta-foreground shadow-cta transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] shine animate-wiggle">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shopping-cart size-4 sm:size-5 shrink-0"><circle cx="8" cy="21" r="1"></circle><circle cx="19" cy="21" r="1"></circle><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"></path></svg>
            <span>PEDIR 1 FRASCO ➔</span>
          </button>
        </div>
      </div>

      <!-- TARJETA 2: PAQUETE X 2 FRASCOS (MÁS VENDIDO / RECOMENDADO) -->
      <div class="relative flex flex-col justify-between rounded-3xl bg-gradient-to-b from-white via-sky-50/40 to-white p-6 sm:p-7 shadow-[0_20px_50px_rgba(30,58,138,0.18)] border-2 border-brand md:-translate-y-3 transition-all duration-300 hover:-translate-y-4">
        
        <!-- Listón superior flotante destacado -->
        <div class="absolute -top-4 inset-x-4 sm:inset-x-8 rounded-full bg-gradient-to-r from-brand via-cyan to-brand py-1 px-3 text-center shadow-md">
          <span class="text-[11px] sm:text-xs font-black uppercase tracking-wider text-white flex items-center justify-center gap-1.5">
            🔥 EL MÁS ELEGIDO · RECOMENDADO 40 DÍAS
          </span>
        </div>

        <div>
          <div class="inline-flex items-center gap-1.5 rounded-full bg-blue-100 border border-brand/30 px-3.5 py-1 text-[11px] font-black text-brand uppercase tracking-wider mb-3 mt-2">
            <span>TRATAMIENTO COMPLETO · 40 DÍAS</span>
          </div>
          <h3 class="font-display text-2xl font-black text-navy leading-tight">Paquete x 2 Frascos</h3>
          <p class="text-xs text-muted-foreground mt-1">Tiempo óptimo para consolidar flexibilidad articular y energía muscular.</p>
          
          <!-- Contenedor estético de la foto con luz azulada -->
          <div class="relative my-5 flex h-52 items-center justify-center rounded-2xl bg-gradient-to-b from-blue-50/90 via-sky-100/40 to-blue-50/80 p-4 border border-blue-200/80 shadow-inner group">
            <span class="absolute inset-0 rounded-2xl bg-cyan/10 blur-xl animate-glow pointer-events-none" aria-hidden="true"></span>
            <img src="{{ 'cloruro_pkg_2.png' | asset_url }}" alt="Paquete 2 Frascos Colasteel" class="relative max-h-44 w-auto object-contain transition-transform duration-300 group-hover:scale-105 drop-shadow-[0_12px_22px_rgba(30,58,138,0.25)]">
          </div>

          <!-- Precios -->
          <div class="space-y-1 mb-5">
            <div class="flex items-center gap-2">
              <span class="text-sm font-semibold text-slate-400 line-through decoration-slate-400">$202.062</span>
              <span class="rounded-full bg-emerald-500 text-white px-2.5 py-0.5 text-xs font-black shadow-sm">AHORRAS $22.262 EXTRA</span>
            </div>
            <div class="font-display text-3xl sm:text-4xl font-black text-brand tracking-tight tabular-nums">
              $179.800 <span class="text-xs font-bold text-slate-400">COP</span>
            </div>
            <span class="text-xs font-extrabold text-brand bg-blue-50 border border-blue-200/70 py-1 px-2.5 rounded-lg inline-block mt-0.5">
              ¡Solo $89.900 por frasco!
            </span>
          </div>

          <!-- Lista de beneficios de valor -->
          <ul class="space-y-2 border-t border-slate-100 pt-4 text-xs text-slate-700 font-semibold">
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span><strong>Tratamiento para 40 días</strong> (2 frascos de 500 ml)</span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>Consolida alivio en rodillas, espalda y manos</span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>🚚 Despacho Prioritario <strong>100% Gratis</strong></span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>🤝 Pagas en efectivo al recibir en tu puerta</span>
            </li>
            <li class="flex items-center gap-2 text-brand">
              <svg class="size-4 shrink-0 text-brand" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>💬 Asesoría y acompañamiento VIP por WhatsApp</span>
            </li>
          </ul>
        </div>

        <!-- Botón de compra estilizado con verde oficial -->
        <div class="mt-6 pt-4 border-t border-slate-100">
          <button type="button" onclick="openOrderModal(2)" class="cursor-pointer focus-visible:outline-none inline-flex h-auto min-h-14 w-full items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-4 py-4 text-center font-display text-base sm:text-lg font-black uppercase text-cta-foreground shadow-cta transition-transform duration-200 hover:scale-[1.03] active:scale-[0.97] shine animate-wiggle">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shopping-cart size-4 sm:size-5 shrink-0"><circle cx="8" cy="21" r="1"></circle><circle cx="19" cy="21" r="1"></circle><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"></path></svg>
            <span>QUIERO EL PAQUETE X 2 ➔</span>
          </button>
        </div>
      </div>

      <!-- TARJETA 3: PAQUETE X 3 FRASCOS (MÁXIMO AHORRO) -->
      <div class="relative flex flex-col justify-between rounded-3xl bg-white p-6 sm:p-7 shadow-[0_10px_35px_rgba(0,0,0,0.06)] border border-slate-200 hover:shadow-2xl transition-all duration-300 hover:-translate-y-1">
        <div>
          <div class="inline-flex items-center gap-1.5 rounded-full bg-emerald-100 border border-emerald-200 px-3 py-1 text-[11px] font-black text-emerald-800 uppercase tracking-wider mb-3">
            <span>TRATAMIENTO INTEGRAL · 60 DÍAS</span>
          </div>
          <h3 class="font-display text-2xl font-black text-navy leading-tight">Paquete x 3 Frascos</h3>
          <p class="text-xs text-muted-foreground mt-1">El ciclo completo sugerido: máxima nutrición, durabilidad y mejor precio.</p>
          
          <!-- Contenedor estético de la foto -->
          <div class="relative my-5 flex h-52 items-center justify-center rounded-2xl bg-gradient-to-b from-slate-50 via-emerald-50/20 to-slate-100/70 p-4 border border-slate-100 shadow-inner group">
            <img src="{{ 'cloruro_pkg_3.png' | asset_url }}" alt="Paquete 3 Frascos Colasteel" class="max-h-44 w-auto object-contain transition-transform duration-300 group-hover:scale-105 drop-shadow-[0_10px_16px_rgba(0,0,0,0.12)]">
          </div>

          <!-- Precios -->
          <div class="space-y-1 mb-5">
            <div class="flex items-center gap-2">
              <span class="text-sm font-semibold text-slate-400 line-through decoration-slate-400">$303.093</span>
              <span class="rounded-full bg-emerald-600 text-white px-2.5 py-0.5 text-xs font-black shadow-sm">MÁXIMO AHORRO -$81.843</span>
            </div>
            <div class="font-display text-3xl sm:text-4xl font-black text-navy tracking-tight tabular-nums">
              $221.250 <span class="text-xs font-bold text-slate-400">COP</span>
            </div>
            <span class="text-xs font-extrabold text-emerald-700 bg-emerald-50 border border-emerald-200/70 py-1 px-2.5 rounded-lg inline-block mt-0.5">
              ¡Pagas solo $73.750 por frasco!
            </span>
          </div>

          <!-- Lista de beneficios de valor -->
          <ul class="space-y-2 border-t border-slate-100 pt-4 text-xs text-slate-600 font-medium">
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span><strong>Tratamiento para 60 días</strong> (3 frascos de 500 ml)</span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>Nutrición articular intensiva y duradera</span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>🚚 Despacho Prioritario <strong>100% Gratis</strong></span>
            </li>
            <li class="flex items-center gap-2">
              <svg class="size-4 shrink-0 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>
              <span>🤝 Pagas en efectivo al recibir en tu puerta</span>
            </li>
          </ul>
        </div>

        <!-- Botón de compra estilizado con verde oficial -->
        <div class="mt-6 pt-4 border-t border-slate-100">
          <button type="button" onclick="openOrderModal(3)" class="cursor-pointer focus-visible:outline-none inline-flex h-auto min-h-14 w-full items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-4 py-4 text-center font-display text-sm sm:text-base font-extrabold uppercase text-cta-foreground shadow-cta transition-transform duration-200 hover:scale-[1.02] active:scale-[0.98] shine animate-wiggle">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shopping-cart size-4 sm:size-5 shrink-0"><circle cx="8" cy="21" r="1"></circle><circle cx="19" cy="21" r="1"></circle><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"></path></svg>
            <span>QUIERO EL PAQUETE X 3 ➔</span>
          </button>
        </div>
      </div>

    </div>

    <!-- Barra de Confianza y Garantías al pie de las tarjetas -->
    <div class="mt-12 mx-auto max-w-4xl rounded-2xl bg-white p-4 sm:p-6 border border-slate-200/80 shadow-soft">
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-center">
        <div class="flex flex-col items-center gap-1.5">
          <div class="size-10 rounded-xl bg-blue-50 flex items-center justify-center text-brand">
            <svg class="size-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 8h14M5 8a2 2 0 110-4h14a2 2 0 110 4M5 8v10a2 2 0 002 2h10a2 2 0 002-2V8m-9 4h4"/></svg>
          </div>
          <span class="text-xs font-extrabold text-navy">Despacho 100% Gratis</span>
          <span class="text-[11px] text-muted-foreground">Cobertura nacional</span>
        </div>
        <div class="flex flex-col items-center gap-1.5">
          <div class="size-10 rounded-xl bg-blue-50 flex items-center justify-center text-brand">
            <svg class="size-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
          </div>
          <span class="text-xs font-extrabold text-navy">Pago Contra Entrega</span>
          <span class="text-[11px] text-muted-foreground">Pagas al recibir en casa</span>
        </div>
        <div class="flex flex-col items-center gap-1.5">
          <div class="size-10 rounded-xl bg-blue-50 flex items-center justify-center text-brand">
            <svg class="size-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/></svg>
          </div>
          <span class="text-xs font-extrabold text-navy">Registro Oficial INVIMA</span>
          <span class="text-[11px] text-muted-foreground">RSA-0012879-2021</span>
        </div>
        <div class="flex flex-col items-center gap-1.5">
          <div class="size-10 rounded-xl bg-blue-50 flex items-center justify-center text-brand">
            <svg class="size-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"/></svg>
          </div>
          <span class="text-xs font-extrabold text-navy">Asesoría WhatsApp</span>
          <span class="text-[11px] text-muted-foreground">Acompañamiento VIP</span>
        </div>
      </div>
    </div>

  </div>
</section>"""

# 2. NEW STYLED STICKY BAR
new_sticky_bar = """<!-- BARRA FLOTANTE FIJA INFERIOR - REDISEÑADA Y ULTRA ESTILIZADA -->
<div id="csStickyBar" class="fixed bottom-0 left-0 right-0 z-[999999] transition-transform duration-300 translate-y-full" style="will-change: transform; z-index: 999999 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;">
  <div class="relative w-full border-t border-cyan/25 bg-[#070b14]/95 backdrop-blur-xl px-3 sm:px-6 md:px-8 py-2.5 sm:py-3 shadow-[0_-12px_40px_rgba(0,0,0,0.85)]">
    <!-- Línea luminosa sutil superior -->
    <div class="absolute inset-x-0 top-0 h-[1px] bg-gradient-to-r from-transparent via-cyan/50 to-transparent"></div>
    
    <div class="mx-auto flex max-w-6xl items-center justify-between gap-3">
      <!-- Izquierda: Mini foto del frasco + Descripción completa + Precios -->
      <div class="flex items-center gap-2.5 sm:gap-4 min-w-0">
        <!-- Mini foto de Colasteel con borde luminoso -->
        <div class="relative size-12 sm:size-14 shrink-0 rounded-xl bg-gradient-to-br from-brand/30 via-slate-800 to-noche p-1 border border-cyan/30 shadow-[0_0_15px_rgba(56,189,248,0.25)] flex items-center justify-center overflow-hidden">
          <img src="{{ 'cloruro_pkg_1.png' | asset_url }}" alt="Colasteel Frasco" class="h-full w-auto object-contain drop-shadow-[0_4px_8px_rgba(0,0,0,0.5)]">
        </div>

        <!-- Textos y descripción -->
        <div class="min-w-0 flex flex-col justify-center">
          <div class="flex items-center gap-1.5 flex-wrap">
            <span class="inline-flex items-center gap-1 text-[10px] sm:text-[11px] font-extrabold uppercase tracking-wider text-cyan">
              <span class="size-1.5 rounded-full bg-cyan animate-pulse"></span>
              PAGO CONTRA ENTREGA · ENVÍO GRATIS
            </span>
          </div>
          <div class="truncate text-xs sm:text-sm font-bold text-slate-200">
            Colasteel® <span class="text-slate-400 font-normal hidden md:inline">· Cloruro de Magnesio Líquido con Colágeno (500 ml)</span>
          </div>
          <div class="flex items-baseline gap-2 mt-0.5">
            <span class="font-display text-base sm:text-xl font-extrabold text-white tabular-nums tracking-tight">
              $101.031 <span class="text-[11px] font-semibold text-slate-300">COP</span>
            </span>
            <span class="text-[11px] sm:text-xs text-slate-400 line-through decoration-slate-500 hidden min-[480px]:inline tabular-nums">
              $127.500
            </span>
            <span class="rounded bg-rose-500/20 px-1.5 py-0.2 text-[10px] font-black text-rose-400 border border-rose-500/30 hidden min-[360px]:inline">
              -21%
            </span>
          </div>
        </div>
      </div>

      <!-- Derecha: Botón con el verde oficial bg-cta-gradient + shine + animate-wiggle -->
      <div class="shrink-0">
        <button type="button" onclick="openOrderModal(1)" class="cursor-pointer focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none inline-flex h-auto items-center justify-center gap-2 whitespace-nowrap rounded-2xl bg-cta-gradient px-4 sm:px-7 py-3 sm:py-3.5 text-center font-display text-xs sm:text-base font-extrabold uppercase text-cta-foreground shadow-cta transition-transform duration-200 hover:scale-[1.03] active:scale-[0.97] shine animate-wiggle">
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shopping-cart size-4 sm:size-5 shrink-0"><circle cx="8" cy="21" r="1"></circle><circle cx="19" cy="21" r="1"></circle><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"></path></svg>
          <span class="hidden min-[420px]:inline">COMPRAR AHORA ➔</span>
          <span class="min-[420px]:hidden">COMPRAR ➔</span>
        </button>
      </div>
    </div>
  </div>
</div>"""

# Replace seccion-paquetes
seccion_pattern = re.compile(r'<!-- SECCIÓN TOTALMENTE SEPARADA: KITS DE TRATAMIENTO.*?<\/section>', re.DOTALL)
if seccion_pattern.search(content):
    content = seccion_pattern.sub(new_kits_section, content)
    print("Replaced kits section!")
else:
    print("Kits pattern not matched directly, looking for <section id=\"seccion-paquetes\"...")
    idx1 = content.find('<section id="seccion-paquetes"')
    idx2 = content.find('</section>', idx1) + len('</section>')
    content = content[:idx1] + new_kits_section + content[idx2:]
    print("Replaced kits section via slice!")

# Replace csStickyBar
sticky_pattern = re.compile(r'<!-- BARRA FLOTANTE FIJA INFERIOR -->\s*<div id="csStickyBar".*?<\/div>\s*<\/div>', re.DOTALL)
if sticky_pattern.search(content):
    content = sticky_pattern.sub(new_sticky_bar, content)
    print("Replaced csStickyBar via regex!")
else:
    print("Looking for csStickyBar via slice...")
    idx1 = content.find('<!-- BARRA FLOTANTE FIJA INFERIOR')
    idx2 = content.find('<!-- MODAL DE SELECCIÓN DE KIT')
    content = content[:idx1] + new_sticky_bar + '\n\n' + content[idx2:]
    print("Replaced csStickyBar via slice!")

with open('snippets/landing-colasteel.liquid', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated snippets/landing-colasteel.liquid!")

