const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/testimonios_shots';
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

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');
      await send('DOM.enable');

      // 1. PC (1440x900)
      await send('Emulation.setDeviceMetricsOverride', {
        width: 1440,
        height: 900,
        deviceScaleFactor: 1,
        mobile: false
      });
      await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio?v=' + Date.now() });
      await new Promise(r => setTimeout(r, 4500));

      await evaluate(`(() => {
        const el = document.getElementById('seccion-testimonios');
        if (el) el.scrollIntoView({ behavior: 'instant', block: 'center' });
      })()`);
      await new Promise(r => setTimeout(r, 900));
      await shot('pc_testimonios.png');

      // 2. Mobile (390x844)
      await send('Emulation.setDeviceMetricsOverride', {
        width: 390,
        height: 844,
        deviceScaleFactor: 2,
        mobile: true
      });
      await new Promise(r => setTimeout(r, 600));
      await evaluate(`(() => {
        const el = document.getElementById('seccion-testimonios');
        if (el) el.scrollIntoView({ behavior: 'instant', block: 'center' });
      })()`);
      await new Promise(r => setTimeout(r, 900));
      await shot('mobile_testimonios.png');

      // Restaurar vista normal en Chrome del escritorio posicionada en la sección de testimonios
      await send('Emulation.clearDeviceMetricsOverride');
      await new Promise(r => setTimeout(r, 400));
      await evaluate(`(() => {
        const el = document.getElementById('seccion-testimonios');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
      })()`);

      console.log('CAPTURAS DE TESTIMONIOS COMPLETADAS');
      process.exit(0);
    } catch (e) {
      console.error(e);
      process.exit(1);
    }
  };
}

main();

