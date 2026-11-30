const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/fixed_shots';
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

  async function verifyViewport(label, width, height, isMobile) {
    console.log(`\n=== VERIFICANDO ${label} (${width}x${height}) ===`);
    await send('Emulation.setDeviceMetricsOverride', {
      width,
      height,
      deviceScaleFactor: isMobile ? 2 : 1,
      mobile: isMobile
    });

    await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio?v=' + Date.now() });
    await new Promise(r => setTimeout(r, 4500));
    await evaluate(`if (window.closeOrderModal) window.closeOrderModal();`);

    // 1. Hero
    await evaluate(`window.scrollTo({ top: 0, behavior: 'instant' });`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_1_hero.png`);

    // 2. 3 Steps
    await evaluate(`(() => {
      const h2 = Array.from(document.querySelectorAll('h2')).find(e => e.textContent.includes('3 sencillos pasos'));
      if (h2) h2.scrollIntoView({ behavior: 'instant', block: 'start' });
      window.scrollBy(0, -80);
    })()`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_2_steps.png`);

    // 3. Evolution chart
    await evaluate(`(() => {
      const sec = document.querySelector('[data-testid="evolution"]');
      if (sec) sec.scrollIntoView({ behavior: 'instant', block: 'start' });
    })()`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_3_evolution.png`);

    // 4. Kits
    await evaluate(`(() => {
      const sec = document.getElementById('seccion-paquetes');
      if (sec) sec.scrollIntoView({ behavior: 'instant', block: 'start' });
    })()`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_4_kits.png`);

    // 5. Comparison table
    await evaluate(`(() => {
      const h2 = Array.from(document.querySelectorAll('h2')).find(e => e.textContent.includes('supera a los suplementos'));
      if (h2) h2.scrollIntoView({ behavior: 'instant', block: 'start' });
      window.scrollBy(0, -60);
    })()`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_5_comparison.png`);

    // 6. Respaldo y seguridad
    await evaluate(`(() => {
      const h2 = Array.from(document.querySelectorAll('h2')).find(e => e.textContent.includes('Tu pedido seguro'));
      if (h2) h2.scrollIntoView({ behavior: 'instant', block: 'start' });
      window.scrollBy(0, -60);
    })()`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_6_security.png`);

    // 7. Bottom Footer + Sticky Bar
    await evaluate(`window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' });`);
    await new Promise(r => setTimeout(r, 500));
    await shot(`${label}_7_footer.png`);

    // 8. Modal
    await evaluate(`if (window.openOrderModal) window.openOrderModal(2);`);
    await new Promise(r => setTimeout(r, 600));
    await shot(`${label}_8_modal.png`);
    await evaluate(`if (window.closeOrderModal) window.closeOrderModal();`);
  }

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');
      await send('DOM.enable');

      await verifyViewport('pc', 1440, 900, false);
      await verifyViewport('mobile', 390, 844, true);

      await send('Emulation.clearDeviceMetricsOverride');
      await evaluate(`window.scrollTo({ top: 0, behavior: 'smooth' });`);
      console.log('VERIFICACIÓN COMPLETADA');
      process.exit(0);
    } catch (e) {
      console.error(e);
      process.exit(1);
    }
  };
}

main();

