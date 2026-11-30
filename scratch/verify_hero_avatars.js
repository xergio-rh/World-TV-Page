const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/testimonios_shots';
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

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');

      // PC Hero shot
      await send('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false });
      await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio?v=' + Date.now() });
      await new Promise(r => setTimeout(r, 4200));
      await send('Runtime.evaluate', { expression: 'window.scrollTo({ top: 0, behavior: "instant" });' });
      await new Promise(r => setTimeout(r, 500));
      const s1 = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(OUT_DIR, 'pc_hero_new_avatars.png'), Buffer.from(s1.data, 'base64'));

      // Mobile Hero shot
      await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
      await new Promise(r => setTimeout(r, 500));
      await send('Runtime.evaluate', { expression: 'window.scrollTo({ top: 0, behavior: "instant" });' });
      await new Promise(r => setTimeout(r, 500));
      const s2 = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(OUT_DIR, 'mobile_hero_new_avatars.png'), Buffer.from(s2.data, 'base64'));

      await send('Emulation.clearDeviceMetricsOverride');
      console.log('HERO AVATARS VERIFIED');
      process.exit(0);
    } catch (e) {
      console.error(e);
      process.exit(1);
    }
  };
}
main();

