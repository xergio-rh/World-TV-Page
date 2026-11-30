const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/anim_shots';
fs.mkdirSync(OUT_DIR, { recursive: true });

async function main() {
  const tabsRes = await fetch('http://127.0.0.1:9222/json/list');
  const tabs = await tabsRes.json();
  let pageTab = tabs.find(t => t.type === 'page' && t.url.includes('worldtv.com.co/cloruro-de-magnesio')) || tabs.find(t => t.type === 'page');
  if (!pageTab) {
    console.error('No page tab found');
    process.exit(1);
  }

  const ws = new WebSocket(pageTab.webSocketDebuggerUrl);
  let idCounter = 1;
  const pending = new Map();

  function send(method, params = {}) {
    return new Promise((resolve, reject) => {
      const id = idCounter++;
      pending.set(id, { resolve, reject });
      ws.send(JSON.stringify({ id, method, params }));
    });
  }

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    if (data.id && pending.has(data.id)) {
      const { resolve, reject } = pending.get(data.id);
      pending.delete(data.id);
      if (data.error) reject(data.error);
      else resolve(data.result);
    }
  };

  async function evaluate(expr) {
    const res = await send('Runtime.evaluate', {
      expression: expr,
      returnByValue: true,
      awaitPromise: true
    });
    return res.result ? res.result.value : null;
  }

  async function shot(name) {
    const s = await send('Page.captureScreenshot', { format: 'png' });
    const p = path.join(OUT_DIR, name);
    fs.writeFileSync(p, Buffer.from(s.data, 'base64'));
    console.log('Saved:', p);
  }

  async function testViewport(label, width, height, isMobile) {
    console.log(`\n=== PROBANDO ANIMACIONES Y FAQ EN ${label} (${width}x${height}) ===`);
    await send('Emulation.setDeviceMetricsOverride', {
      width,
      height,
      deviceScaleFactor: isMobile ? 2 : 1,
      mobile: isMobile
    });

    await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio?v=' + Date.now() });
    await new Promise(r => setTimeout(r, 4500));

    // Scroll progresivo para activar las animaciones de cada sección y palabra
    const totalH = await evaluate(`document.documentElement.scrollHeight`);
    for (let y = 0; y <= totalH; y += Math.floor(height * 0.7)) {
      await evaluate(`window.scrollTo({ top: ${y}, behavior: 'smooth' });`);
      await new Promise(r => setTimeout(r, 450));
    }

    // Ir a la sección de FAQ
    await evaluate(`(() => {
      const faq = document.getElementById('seccion-faq');
      if (faq) faq.scrollIntoView({ behavior: 'instant', block: 'start' });
    })()`);
    await new Promise(r => setTimeout(r, 700));

    // Hacer clic en la pregunta #2 ("¿Cuál es el modo de consumo y dosis recomendada?")
    const faqResult1 = await evaluate(`(() => {
      const items = document.querySelectorAll('.cs-faq-item');
      if (items[1]) {
        const btn = items[1].querySelector('button');
        btn.click();
      }
      const modal = document.getElementById('csOrderModal');
      return {
        modalHidden: modal ? modal.classList.contains('hidden') : true,
        q2Open: items[1] ? items[1].classList.contains('is-open') : false,
        q1Open: items[0] ? items[0].classList.contains('is-open') : true
      };
    })()`);
    console.log(`${label} Click FAQ #2:`, faqResult1);
    await new Promise(r => setTimeout(r, 600));
    await shot(`${label}_faq_q2_open.png`);

    // Hacer clic en la pregunta #6 ("¿Cómo funciona la forma de pago contra entrega?")
    const faqResult2 = await evaluate(`(() => {
      const items = document.querySelectorAll('.cs-faq-item');
      if (items[5]) {
        const btn = items[5].querySelector('button');
        btn.click();
      }
      const modal = document.getElementById('csOrderModal');
      return {
        modalHidden: modal ? modal.classList.contains('hidden') : true,
        q6Open: items[5] ? items[5].classList.contains('is-open') : false,
        q2Open: items[1] ? items[1].classList.contains('is-open') : true
      };
    })()`);
    console.log(`${label} Click FAQ #6:`, faqResult2);
    await new Promise(r => setTimeout(r, 600));
    await shot(`${label}_faq_q6_open.png`);

    // Verificar conteo de palabras animadas y secciones animadas
    const animStats = await evaluate(`({
      wordsCount: document.querySelectorAll('.cs-word').length,
      headingsAnimated: document.querySelectorAll('.cs-words-in').length,
      sectionsAnimated: document.querySelectorAll('[data-cs-anim].cs-in-view').length,
      wiggleButtons: document.querySelectorAll('.animate-wiggle').length,
      shineButtons: document.querySelectorAll('.cs-btn-shine').length
    })`);
    console.log(`${label} Anim stats:`, animStats);
  }

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');
      await send('DOM.enable');

      await testViewport('pc', 1440, 900, false);
      await testViewport('mobile', 390, 844, true);

      await send('Emulation.clearDeviceMetricsOverride');
      await evaluate(`(() => {
        const faq = document.getElementById('seccion-faq');
        if (faq) faq.scrollIntoView({ behavior: 'smooth', block: 'start' });
      })()`);
      console.log('PRUEBA COMPLETADA');
      process.exit(0);
    } catch (e) {
      console.error(e);
      process.exit(1);
    }
  };
}

main();

