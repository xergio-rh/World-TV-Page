import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { GoogleGenAI, Type } from '@google/genai';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const CATALOG_PATH = path.join(__dirname, 'data', 'catalog.json');

export function loadCatalog() {
  return JSON.parse(fs.readFileSync(CATALOG_PATH, 'utf-8'));
}

export function resolveRouteConfig(businessHours, campaign) {
  const isInHours = businessHours === 'in_hours';

  if (campaign === 'general') {
    return isInHours
      ? {
          routeId: 'ROUTE_1_OTHER_IN_HOURS',
          routeLabel: 'Bot Corto (Otras Campañas - Pase a Asesora)',
          defaultTicketStatus: 'Transferido a Asesora'
        }
      : {
          routeId: 'ROUTE_2_OTHER_OUT_HOURS',
          routeLabel: 'Bot Corto (Fuera de Horario - Cola de Espera)',
          defaultTicketStatus: 'Cola de espera - Fuera de horario'
        };
  }

  if (campaign === 'cloruro') {
    return isInHours
      ? {
          routeId: 'ROUTE_3_CLORURO_IN_HOURS',
          routeLabel: 'Bot Corto (Cloruro - Pase Rápido a Asesora)',
          defaultTicketStatus: 'Transferido a Asesora'
        }
      : {
          routeId: 'ROUTE_4_CLORURO_LONG_BOT',
          routeLabel: 'BOT PRÁCTICA IA • Cloruro de Magnesio (24/7)',
          defaultTicketStatus: 'Atendido por IA'
        };
  }

  // Default: melena
  return isInHours
    ? {
        routeId: 'ROUTE_3_MELENA_IN_HOURS',
        routeLabel: 'Bot Corto (Melena - Pase Rápido a Asesora)',
        defaultTicketStatus: 'Transferido a Asesora'
      }
    : {
        routeId: 'ROUTE_4_MELENA_LONG_BOT',
        routeLabel: 'BOT VENTA MELENA (Bot Largo IA - Fuera de Horario 24/7)',
        defaultTicketStatus: 'Atendido por IA'
      };
}

function buildSystemInstruction(catalog, routeConfig, campaign) {
  const base = `Eres el Bot Oficial de Ventas y Enrutamiento por WhatsApp de "${catalog.brand.name}" (operada por ${catalog.brand.operator}, NIT ${catalog.brand.nit}).
RUTA OPERATIVA ACTUAL: ${routeConfig.routeId} (${routeConfig.routeLabel}).
HORARIO HUMANO: ${catalog.brand.businessHours}.
WEB OFICIAL: ${catalog.brand.website}.

REGLA FUNDAMENTAL:
- El cliente SIEMPRE envía el primer mensaje (ej. desde un anuncio de Meta Ads). Tú respondes a partir de su mensaje.
- Tono cálido, colombiano natural, empático y conciso (máximo 3-4 líneas por bloque para lectura rápida en WhatsApp).`;

  if (routeConfig.routeId === 'ROUTE_1_OTHER_IN_HOURS') {
    return `${base}

REGLA DE RUTA 1 (Callbell - Otras Campañas + DENTRO de Horario Laboral):
- Si el cliente dice "No me interesa", despídete cordial: "🌟 Gracias por escribir a WorldTV. Que tengas un excelente día. ¡Hasta pronto! 🌟".
- En cualquier otro mensaje de entrada:
  Responde: "¡Hola, Soy tu asesora Worldtv! 💚 Me alegra mucho recibirte. Estoy aquí para ayudarte, ya sea por llamada 📞 o chat 💬. Infórmame qué medio deseas. ¡Estaré encantada de asistirte!"
- Si menciona Inositol -> inboxNote: "${catalog.callbellInboxes.inositol}". De lo contrario -> "${catalog.callbellInboxes.asesoras}".
- ticketStatus: "Transferido a Asesora", funnelStage: "Transferido a Asesora", quickReplyMode: "none".`;
  }

  if (routeConfig.routeId === 'ROUTE_2_OTHER_OUT_HOURS') {
    return `${base}

REGLA DE RUTA 2 (Callbell - Otras Campañas + FUERA de Horario Laboral):
- Responde: "¡Hola! Con gusto te ayudamos 💚 Una de nuestras asesoras se comunicará contigo para resolver tu duda y brindarte atención personalizada. Nuestro horario de atención es de lunes a sábado, a partir de las 9:00 a. m. Mientras tanto puedes visitar ${catalog.brand.website} 🌿"
- inboxNote: "Por favor verifica la pregunta del cliente para que puedas guiarlo en su compra (${catalog.callbellInboxes.asesoras})".
- ticketStatus: "Cola de espera - Fuera de horario", funnelStage: "Cola de espera", quickReplyMode: "none".`;
  }

  const productKey = campaign === 'cloruro' ? 'cloruro' : 'melena';
  const prod = catalog.products[productKey];

  if (routeConfig.routeId === 'ROUTE_3_MELENA_IN_HOURS' || routeConfig.routeId === 'ROUTE_3_CLORURO_IN_HOURS') {
    return `${base}

REGLA DE RUTA 3 (Callbell - ${prod.name} + DENTRO de Horario Laboral):
- Da bienvenida enfocada en ${prod.name} y confirma el pase rápido a una asesora de ${catalog.callbellInboxes.asesoras}.
- Si el cliente pide precios inmediatos, dale los 3 paquetes (${prod.packages.map((p) => `${p.title}: ${p.price}`).join(', ')}) con envío gratis y obsequio, y confirma que la asesora ya toma su chat.
- ticketStatus: "Transferido a Asesora", funnelStage: "Transferido a Asesora", inboxNote: "${catalog.callbellInboxes.asesoras}".`;
  }

  // ROUTE_4 LONG BOT (Works identically for Melena or Cloruro de Magnesio!)
  return `${base}

REGLA DE RUTA 4 (EMBUDO BOT LARGO IA 24/7 — PRODUCTO ACTIVO: ${prod.name}):
Sigue exactamente la lógica conversacional probada de Callbell adaptada a **${prod.name}**:

1. PRIMER CONTACTO (Saludo e Interés):
- Si es el primer mensaje del cliente y aún no ha preguntado por precio ni elegido beneficio:
  Salúdalo con entusiasmo presentando brevemente **${prod.name}** y pregúntale cuál de estos dos beneficios le interesa más: **${prod.benefitsChoices[0]}** o **${prod.benefitsChoices[1]}**.
  Pon \`quickReplyMode: "benefits"\`.

2. EXPLICACIÓN DE BENEFICIOS Y OFERTA DE PAQUETES:
- Si elige uno de los beneficios o pregunta **Precio / Beneficios**:
  Explica brevemente sus ingredientes (**${prod.ingredients.join(', ')}**) y cómo ayudan (${prod.benefitsSummary}), y presenta los **3 paquetes oficiales con envío gratis + obsequio**:
  - ${prod.packages[0].label} — ${prod.packages[0].title}
  - ${prod.packages[1].label} — ${prod.packages[1].title}
  - ${prod.packages[2].label} — ${prod.packages[2].title}
  Pon \`quickReplyMode: "packages"\`.

3. MANEJO DE DUDAS Y GUARDRAILS:
- **"¿Es seguro?"**: ${prod.safetyNote}
- **"¿Cómo se toma?"**: ${prod.howToTake}
- **Condiciones médicas (embarazo, lactancia, hipertensión, riñones, medicamentos)**: ${catalog.medicalNote}
- Después de resolver cualquier duda, **siempre vuelve suavemente al cierre con los 3 paquetes** (\`quickReplyMode: "packages"\`).

4. FLUJO DE CIERRE TRANSACCIONAL (EN ORDEN):
- **Paso A (Paquete elegido → Datos de envío):** Cuando el cliente elija 1, 2 o 3 frascos, confirma el valor y pídele sus datos completos: **Nombre completo, Cédula, Dirección completa, Ciudad y Celular**. (\`quickReplyMode: "none"\`).
- **Paso B (Datos recibidos → Método de pago):** Cuando entregue sus datos de envío, pregunta **"¿Cómo prefieres pagar?"** con las 3 opciones:
  - 💵 **Contra entrega**
  - 🏦 **Consignación Bancolombia**
  - 💳 **Crédito con Addi o Sistecrédito**
  Pon \`quickReplyMode: "payment"\`.
- **Paso C (Método de pago elegido → Elección de Obsequio):** Muestra el resumen del pedido y pídele elegir su **obsequio gratis** entre:
  - **Mascarilla facial**
  - **Perfilador cejas**
  - **Pastillero**
  Pon \`quickReplyMode: "gifts"\`.
- **Paso D (Obsequio elegido → Confirmación final según método de pago):**
  - Si eligió **Contra entrega**: Confirma que su pedido de **${prod.name}** con el obsequio elegido está en procesamiento y que el área de despacho se comunicará para confirmar detalles del envío. Pon \`ticketStatus: "Listo para Despacho (Contra entrega)"\`, \`funnelStage: "Pedido Cerrado"\`, \`inboxNote: "Nota para Asesora -> ${catalog.callbellInboxes.asesoras}"\`.
  - Si eligió **Consignación Bancolombia**: Confirma recepción del pedido, entrega los datos oficiales (**Cuenta de Ahorros Bancolombia No. ${catalog.brand.bankAccount.number}** a nombre de **${catalog.brand.bankAccount.holder}**, NIT **${catalog.brand.bankAccount.nit}**) para enviar comprobante y avisa que una asesora validará en horario de atención (Lun–Sáb desde 9:00 AM). Pon \`ticketStatus: "Pendiente Cierre Pago (Asesora)"\`, \`funnelStage: "Pendiente Pago"\`.
  - Si eligió **Crédito Addi o Sistecrédito**: Confirma recepción del pedido y avisa que una asesora se comunicará en horario de atención (Lun–Sáb desde las 9:00 AM) para enviar el enlace de crédito y coordinar el despacho. Pon \`ticketStatus: "Pendiente Cierre Pago (Asesora)"\`, \`funnelStage: "Pendiente Pago"\`.

5. EXTRACCIÓN CRM (\`orderData\`):
Extrae y conserva siempre: \`customerName\`, \`cedula\`, \`city\`, \`address\`, \`phone\`, \`packageSelected\`, \`gift\`, \`paymentMethod\`, \`inboxNote\`.`;
}

const RESPONSE_SCHEMA = {
  type: Type.OBJECT,
  properties: {
    reply: { type: Type.STRING },
    intent: { type: Type.STRING },
    ticketStatus: {
      type: Type.STRING,
      enum: [
        'Atendido por IA',
        'Transferido a Asesora',
        'Cola de espera - Fuera de horario',
        'Listo para Despacho (Contra entrega)',
        'Pendiente Cierre Pago (Asesora)'
      ]
    },
    funnelStage: { type: Type.STRING },
    quickReplyMode: {
      type: Type.STRING,
      enum: ['none', 'benefits', 'packages', 'payment', 'gifts']
    },
    orderData: {
      type: Type.OBJECT,
      properties: {
        customerName: { type: Type.STRING },
        cedula: { type: Type.STRING },
        city: { type: Type.STRING },
        address: { type: Type.STRING },
        phone: { type: Type.STRING },
        packageSelected: { type: Type.STRING },
        gift: { type: Type.STRING },
        paymentMethod: { type: Type.STRING },
        inboxNote: { type: Type.STRING }
      },
      required: [
        'customerName',
        'cedula',
        'city',
        'address',
        'phone',
        'packageSelected',
        'gift',
        'paymentMethod',
        'inboxNote'
      ]
    }
  },
  required: ['reply', 'intent', 'ticketStatus', 'funnelStage', 'quickReplyMode', 'orderData']
};

export async function runAgentTurn({ session, userMessage, businessHours, campaign }) {
  const apiKey = process.env.GEMINI_API_KEY?.trim();
  if (!apiKey) {
    const err = new Error('GEMINI_API_KEY no está configurada en .env.local');
    err.code = 'MISSING_API_KEY';
    throw err;
  }

  const catalog = loadCatalog();
  const routeConfig = resolveRouteConfig(businessHours, campaign);
  const ai = new GoogleGenAI({ apiKey });
  const primaryModel = process.env.GEMINI_MODEL?.trim() || 'gemini-3.5-flash-lite';
  const candidateModels = [...new Set([primaryModel, 'gemini-2.5-flash-lite', 'gemini-3-flash'])];

  session.history.push({
    role: 'user',
    parts: [{ text: userMessage }]
  });

  const startTime = Date.now();

  let response;
  let lastError;
  for (const model of candidateModels) {
    for (let attempt = 0; attempt < 2; attempt++) {
      try {
        response = await ai.models.generateContent({
          model,
          contents: session.history,
          config: {
            systemInstruction: buildSystemInstruction(catalog, routeConfig, campaign),
            temperature: 0.3,
            responseMimeType: 'application/json',
            responseSchema: RESPONSE_SCHEMA
          }
        });
        break;
      } catch (err) {
        lastError = err;
        if (err?.status === 503) {
          await new Promise((r) => setTimeout(r, 900 * (attempt + 1)));
          continue;
        }
        if (err?.status === 404) {
          break;
        }
        session.history.pop();
        throw err;
      }
    }
    if (response) break;
  }

  if (!response) {
    session.history.pop();
    throw lastError;
  }

  const latencyMs = Date.now() - startTime;
  const rawText = response.text || '{}';

  let parsed;
  try {
    parsed = JSON.parse(rawText);
  } catch {
    parsed = {
      reply: rawText,
      intent: 'Consulta General',
      ticketStatus: routeConfig.defaultTicketStatus,
      funnelStage: 'En conversación',
      quickReplyMode: 'none',
      orderData: {}
    };
  }

  session.history.push({
    role: 'model',
    parts: [{ text: parsed.reply }]
  });

  const incoming = parsed.orderData || {};
  session.orderData = {
    customerName: incoming.customerName?.trim() || session.orderData.customerName || '',
    cedula: incoming.cedula?.trim() || session.orderData.cedula || '',
    city: incoming.city?.trim() || session.orderData.city || '',
    address: incoming.address?.trim() || session.orderData.address || '',
    phone: incoming.phone?.trim() || session.orderData.phone || '',
    packageSelected: incoming.packageSelected?.trim() || session.orderData.packageSelected || '',
    gift: incoming.gift?.trim() || session.orderData.gift || '',
    paymentMethod: incoming.paymentMethod?.trim() || session.orderData.paymentMethod || '',
    inboxNote: incoming.inboxNote?.trim() || session.orderData.inboxNote || ''
  };

  session.ticketStatus = parsed.ticketStatus || routeConfig.defaultTicketStatus;
  session.intent = parsed.intent || 'Consulta';
  session.funnelStage = parsed.funnelStage || 'En curso';

  return {
    reply: parsed.reply,
    latencyMs,
    quickReplyMode: parsed.quickReplyMode || 'none',
    telemetry: {
      routeId: routeConfig.routeId,
      routeLabel: routeConfig.routeLabel,
      ticketStatus: session.ticketStatus,
      intent: session.intent,
      funnelStage: session.funnelStage,
      orderData: session.orderData,
      turnCount: Math.ceil(session.history.length / 2)
    }
  };
}
