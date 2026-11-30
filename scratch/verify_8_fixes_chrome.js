const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/final8_shots';
fs.mkdirSync(OUT_DIR, { recursive: true });

async function main() {
  const tabsRes = await fetch('http://127.0.0.1:9222/json/list');
  const tabs = await tabsRes.json();
  let pageTab = tabs.find(t => t.type === 'page' && t.url.includes('worldtv.com.co/cloruro-de-magnesio')) || tabs.find(t => t.type === 'page');
  if (!pageTab) process.exit(1);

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

  async function capture(name) {
    const s = await send('Page.captureScreenshot', { format: 'png' });
    const p = path.join(OUT_DIR, name);
    fs.writeFileSync(p, Buffer.from(s.data, 'base64'));
    console.log('Saved:', p);
  }

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');

      // 1. PC Verification (1440x900)
      await send('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false });
      await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio?v=' + Date.now() });
      await new Promise(r => setTimeout(r, 4500));

      // PC Hero
      await evaluate('window.scrollTo({ top: 0, behavior: "instant" });');
      await new Promise(r => setTimeout(r, 600));
      await capture('pc_1_hero.png');

      // PC Kits
      await evaluate('document.getElementById("seccion-paquetes").scrollIntoView({ behavior: "instant", block: "start" });');
      await new Promise(r => setTimeout(r, 800));
      await capture('pc_2_kits.png');

      // PC Testimonials
      await evaluate('document.getElementById("seccion-testimonios").scrollIntoView({ behavior: "instant", block: "center" });');
      await new Promise(r => setTimeout(r, 800));
      await capture('pc_3_testimonios.png');

      // PC Modal
      await evaluate('window.openOrderModal(2);');
      await new Promise(r => setTimeout(r, 600));
      await capture('pc_4_modal.png');
      await evaluate('window.closeOrderModal();');

      // 2. Mobile Verification (390x844)
      await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
      await new Promise(r => setTimeout(r, 600));

      // Mobile Hero
      await evaluate('window.scrollTo({ top: 0, behavior: "instant" });');
      await new Promise(r => setTimeout(r, 600));
      await capture('mobile_1_hero.png');

      // Mobile Antes / Con Colasteel tabs
      await evaluate(`(() => {
        const btn = document.getElementById('csTabBtnCon');
        if (btn) btn.scrollIntoView({ behavior: 'instant', block: 'center' });
      })()`);
      await new Promise(r => setTimeout(r, 800));
      await capture('mobile_2_tabs_con.png');

      // Click "Antes" tab on mobile to verify it toggles cleanly
      await evaluate(`if (window.switchColasteelTab) window.switchColasteelTab('antes');`);
      await new Promise(r => setTimeout(r, 400));
      await capture('mobile_3_tabs_antes.png');
      await evaluate(`if (window.switchColasteelTab) window.switchColasteelTab('con');`);

      // Mobile Kits ("Envío Gratis" visible + 30/60/90 días + sticky bar spacing)
      await evaluate('document.getElementById("seccion-paquetes").scrollIntoView({ behavior: "instant", block: "start" });');
      await new Promise(r => setTimeout(r, 800));
      await capture('mobile_4_kits.png');

      // Mobile Modal
      await evaluate('window.openOrderModal(2);');
      await new Promise(r => setTimeout(r, 600));
      await capture('mobile_5_modal.png');
      await evaluate('window.closeOrderModal();');

      // Restore normal view on user's desktop Chrome
      await send('Emulation.clearDeviceMetricsOverride');
      await evaluate('document.getElementById("seccion-paquetes").scrollIntoView({ behavior: "smooth", block: "start" });');

      console.log('VERIFICACIÓN DE LOS 8 PUNTOS COMPLETADA');
      process.exit(0);
    } catch (e) {
      console.error(e);
      process.exit(1);
    }
  };
}

main();

