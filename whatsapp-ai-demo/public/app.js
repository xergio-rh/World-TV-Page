const SESSION_ID = 'worldtv-exec-demo';

let businessHours = 'out_hours'; // 'in_hours' | 'out_hours'
let campaign = 'melena';         // 'melena' | 'general'
let isBusy = false;

const btnInHours = document.getElementById('btn-in-hours');
const btnOutHours = document.getElementById('btn-out-hours');
const btnCampMelena = document.getElementById('btn-camp-melena');
const btnCampCloruro = document.getElementById('btn-camp-cloruro');
const btnCampGeneral = document.getElementById('btn-camp-general');
const resetBtn = document.getElementById('reset-btn');

const apiDot = document.getElementById('api-dot');
const apiText = document.getElementById('api-text');
const missingKeyBanner = document.getElementById('missing-key-banner');

const waMessages = document.getElementById('wa-messages');
const waStatus = document.getElementById('wa-status');
const chatForm = document.getElementById('chat-form');
const chatInput = document.getElementById('chat-input');
const sendBtn = document.getElementById('send-btn');

const contextualReplies = document.getElementById('contextual-replies');
const contextualButtons = document.getElementById('contextual-buttons');

const metricLatency = document.getElementById('metric-latency');
const routeBadge = document.getElementById('route-badge');
const ticketBadge = document.getElementById('ticket-badge');
const ticketText = document.getElementById('ticket-text');
const funnelStage = document.getElementById('funnel-stage');
const intentText = document.getElementById('intent-text');

const miniRoutes = {
  ROUTE_1_OTHER_IN_HOURS: document.getElementById('mini-r1'),
  ROUTE_2_OTHER_OUT_HOURS: document.getElementById('mini-r2'),
  ROUTE_3_MELENA_IN_HOURS: document.getElementById('mini-r3'),
  ROUTE_3_CLORURO_IN_HOURS: document.getElementById('mini-r3'),
  ROUTE_4_MELENA_LONG_BOT: document.getElementById('mini-r4'),
  ROUTE_4_CLORURO_LONG_BOT: document.getElementById('mini-r4')
};

const ORDER_FIELDS = [
  'customerName',
  'cedula',
  'city',
  'phone',
  'address',
  'packageSelected',
  'gift',
  'paymentMethod',
  'inboxNote'
];

function getTimeStr() {
  return new Date().toLocaleTimeString('es-CO', {
    hour: '2-digit',
    minute: '2-digit',
    hour12: false
  });
}

function appendMessage(role, text) {
  const hint = document.getElementById('wa-empty-hint');
  if (hint) hint.remove();

  const wrapper = document.createElement('div');
  wrapper.className = `flex flex-col max-w-[85%] ${role === 'user' ? 'self-end' : 'self-start'}`;

  const bubble = document.createElement('div');
  bubble.className = `px-3 py-2 rounded-xl text-[13.5px] leading-relaxed text-[#e9edef] whitespace-pre-wrap break-words shadow ${
    role === 'user' ? 'bg-[#005c4b] rounded-tr-none' : 'bg-[#202c33] rounded-tl-none'
  }`;
  bubble.textContent = text;

  const meta = document.createElement('div');
  meta.className = 'flex items-center justify-end gap-1 mt-1 text-[10px] text-slate-300/60';
  meta.innerHTML = role === 'user'
    ? `<span>${getTimeStr()}</span><span class="text-[#53bdeb] tracking-tighter">✓✓</span>`
    : `<span>${getTimeStr()}</span>`;

  bubble.appendChild(meta);
  wrapper.appendChild(bubble);
  waMessages.appendChild(wrapper);
  waMessages.scrollTop = waMessages.scrollHeight;
}

function showTyping() {
  waStatus.textContent = 'escribiendo...';
  const row = document.createElement('div');
  row.id = 'typing-indicator';
  row.className = 'self-start bg-[#202c33] px-3.5 py-3 rounded-xl rounded-tl-none inline-flex items-center gap-1.5';
  row.innerHTML = '<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span>';
  waMessages.appendChild(row);
  waMessages.scrollTop = waMessages.scrollHeight;
}

function hideTyping() {
  waStatus.textContent = 'En línea';
  const el = document.getElementById('typing-indicator');
  if (el) el.remove();
}

function renderContextualReplies(mode) {
  contextualButtons.innerHTML = '';
  const isCloruro = campaign === 'cloruro';
  const groups = {
    benefits: isCloruro
      ? [
          { label: '🦴 Articulaciones y huesos', text: 'Articulaciones y huesos' },
          { label: '💪 Recuperación y energía muscular', text: 'Recuperación y energía muscular' }
        ]
      : [
          { label: '🧠 Mejorar memoria', text: 'Mejorar memoria' },
          { label: '⚡ Energía mental', text: 'Energía mental' }
        ],
    packages: isCloruro
      ? [
          { label: '🌟 3 Frascos ($189.900)', text: 'Quiero el paquete de 3 frascos ($189.900)' },
          { label: '💚 2 Frascos ($139.900)', text: 'Quiero el paquete de 2 frascos ($139.900)' },
          { label: '🌿 1 Frasco ($84.900)', text: 'Quiero 1 frasco ($84.900)' }
        ]
      : [
          { label: '🌟 3 Frascos ($225.000)', text: 'Quiero el paquete de 3 frascos ($225.000)' },
          { label: '💚 2 Frascos ($175.000)', text: 'Quiero el paquete de 2 frascos ($175.000)' },
          { label: '🌿 1 Frasco ($105.000)', text: 'Quiero 1 frasco ($105.000)' }
        ],
    payment: [
      { label: '💵 Contra entrega', text: 'Contra entrega' },
      { label: '🏦 Consignación Bancolombia', text: 'Consignación Bancolombia' },
      { label: '💳 Addi o Sistecrédito', text: 'Crédito con Addi o Sistecrédito' }
    ],
    gifts: [
      { label: '🎭 Mascarilla facial', text: 'Mascarilla facial' },
      { label: '✨ Perfilador cejas', text: 'Perfilador cejas' },
      { label: '💊 Pastillero', text: 'Pastillero' }
    ]
  };

  const list = groups[mode];
  if (list) {
    contextualReplies.classList.remove('hidden');
    list.forEach((o) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'text-xs px-3 py-1.5 rounded-lg bg-emerald-600/20 hover:bg-emerald-600/35 border border-emerald-500/40 text-emerald-300 font-medium transition-colors';
      btn.textContent = o.label;
      btn.addEventListener('click', () => sendMessage(o.text));
      contextualButtons.appendChild(btn);
    });
  } else {
    contextualReplies.classList.add('hidden');
  }
}

function updateToggleStyles() {
  if (businessHours === 'in_hours') {
    btnInHours.className = 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all bg-emerald-600 text-white shadow';
    btnOutHours.className = 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all text-slate-400 hover:text-white';
  } else {
    btnInHours.className = 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all text-slate-400 hover:text-white';
    btnOutHours.className = 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all bg-indigo-600 text-white shadow';
  }

  const activeCls = 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all bg-emerald-600 text-white shadow';
  const inactiveCls = 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all text-slate-400 hover:text-white';

  btnCampMelena.className = campaign === 'melena' ? activeCls : inactiveCls;
  btnCampCloruro.className = campaign === 'cloruro' ? 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all bg-cyan-600 text-white shadow' : inactiveCls;
  btnCampGeneral.className = campaign === 'general' ? 'px-2.5 py-1.5 rounded-md text-xs font-semibold transition-all bg-amber-600 text-white shadow' : inactiveCls;
}

function updateTelemetry(telemetry, latencyMs) {
  if (!telemetry) return;

  if (typeof latencyMs === 'number') {
    metricLatency.textContent = `${latencyMs} ms`;
  }

  routeBadge.textContent = telemetry.routeLabel || 'BOT VENTA MELENA';
  Object.entries(miniRoutes).forEach(([id, el]) => {
    if (!el) return;
    if (id === telemetry.routeId) {
      el.className = 'px-2 py-1 rounded border border-indigo-500/60 bg-indigo-500/15 text-indigo-300 font-semibold';
    } else {
      el.className = 'px-2 py-1 rounded border border-slate-800 bg-slate-950/60 text-slate-500';
    }
  });

  const status = telemetry.ticketStatus || 'Esperando mensaje del cliente';
  ticketText.textContent = status;
  funnelStage.textContent = telemetry.funnelStage || 'Inicio';
  intentText.textContent = telemetry.intent || '—';

  const statusStyles = {
    'Esperando mensaje del cliente': 'bg-slate-700/40 text-slate-300 border-slate-600',
    'Atendido por IA': 'bg-emerald-500/15 text-emerald-300 border-emerald-500/35',
    'Transferido a Asesora': 'bg-amber-500/15 text-amber-300 border-amber-500/40',
    'Cola de espera - Fuera de horario': 'bg-slate-700/40 text-slate-300 border-slate-600',
    'Listo para Despacho (Contra entrega)': 'bg-emerald-500/20 text-emerald-200 border-emerald-400/50',
    'Pendiente Cierre Pago (Asesora)': 'bg-sky-500/15 text-sky-300 border-sky-500/40'
  };
  ticketBadge.className = `inline-flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-bold border mb-2 ${statusStyles[status] || statusStyles['Atendido por IA']}`;

  const data = telemetry.orderData || {};
  ORDER_FIELDS.forEach((key) => {
    const valEl = document.getElementById(`val-${key}`);
    const boxEl = document.getElementById(`box-${key}`);
    const value = data[key]?.trim();
    if (value) {
      valEl.textContent = value;
      boxEl.classList.remove('border-slate-800', 'bg-slate-950');
      boxEl.classList.add('border-emerald-500/50', 'bg-emerald-500/10');
    } else {
      valEl.textContent = '—';
      boxEl.classList.remove('border-emerald-500/50', 'bg-emerald-500/10');
      boxEl.classList.add('border-slate-800', 'bg-slate-950');
    }
  });
}

async function checkHealth() {
  try {
    const res = await fetch('/api/health');
    const data = await res.json();
    if (data.hasApiKey) {
      apiDot.className = 'w-2 h-2 rounded-full bg-emerald-400 shadow shadow-emerald-400';
      apiText.textContent = `${data.model} • Listo`;
      missingKeyBanner.classList.add('hidden');
    } else {
      apiDot.className = 'w-2 h-2 rounded-full bg-amber-400';
      apiText.textContent = 'Falta GEMINI_API_KEY';
      missingKeyBanner.classList.remove('hidden');
    }
  } catch {
    apiText.textContent = 'Desconectado';
  }
}

async function resetAndLoadRoute() {
  updateToggleStyles();
  contextualReplies.classList.add('hidden');
  metricLatency.textContent = '-- ms';

  // Reset to empty state (waiting for customer's first message)
  waMessages.innerHTML = `
    <div class="self-center bg-[#182229] text-[#8696a0] text-[11px] font-semibold px-3 py-1 rounded-lg">HOY</div>
    <div id="wa-empty-hint" class="self-center max-w-[90%] text-center bg-[#182229] text-[#ffd279] text-xs px-3 py-2 rounded-lg leading-relaxed">
      Esperando el <strong>primer mensaje del cliente</strong> (ej. clic en un anuncio de Meta Ads). El bot responderá automáticamente según la ruta activa.
    </div>
  `;

  try {
    const res = await fetch('/api/reset', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        sessionId: SESSION_ID,
        businessHours,
        campaign
      })
    });
    const data = await res.json();
    updateTelemetry(data.telemetry);
  } catch {
    // ignore
  }
}

async function sendMessage(text) {
  if (isBusy || !text.trim()) return;
  isBusy = true;
  sendBtn.disabled = true;

  appendMessage('user', text.trim());
  showTyping();

  try {
    const res = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        sessionId: SESSION_ID,
        message: text.trim(),
        businessHours,
        campaign
      })
    });
    const data = await res.json();
    hideTyping();

    if (!res.ok) {
      appendMessage('bot', `⚠️ ${data.error || 'Error procesando mensaje'}`);
      return;
    }

    appendMessage('bot', data.reply);
    updateTelemetry(data.telemetry, data.latencyMs);
    renderContextualReplies(data.quickReplyMode);
  } catch {
    hideTyping();
    appendMessage('bot', '⚠️ Error de conexión con el servidor local.');
  } finally {
    isBusy = false;
    sendBtn.disabled = false;
    chatInput.focus();
  }
}

btnInHours.addEventListener('click', () => {
  if (businessHours === 'in_hours' || isBusy) return;
  businessHours = 'in_hours';
  resetAndLoadRoute();
});

btnOutHours.addEventListener('click', () => {
  if (businessHours === 'out_hours' || isBusy) return;
  businessHours = 'out_hours';
  resetAndLoadRoute();
});

btnCampMelena.addEventListener('click', () => {
  if (campaign === 'melena' || isBusy) return;
  campaign = 'melena';
  resetAndLoadRoute();
});

btnCampCloruro.addEventListener('click', () => {
  if (campaign === 'cloruro' || isBusy) return;
  campaign = 'cloruro';
  resetAndLoadRoute();
});

btnCampGeneral.addEventListener('click', () => {
  if (campaign === 'general' || isBusy) return;
  campaign = 'general';
  resetAndLoadRoute();
});

resetBtn.addEventListener('click', () => {
  if (!isBusy) resetAndLoadRoute();
});

chatForm.addEventListener('submit', (e) => {
  e.preventDefault();
  const val = chatInput.value;
  if (!val.trim()) return;
  chatInput.value = '';
  sendMessage(val);
});

document.querySelectorAll('.scenario-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    const prompt = btn.getAttribute('data-prompt');
    if (prompt) sendMessage(prompt);
  });
});

checkHealth();
resetAndLoadRoute();
