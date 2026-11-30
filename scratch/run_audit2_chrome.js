const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/audit2_shots';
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

  async function auditViewport(label, width, height, isMobile) {
    console.log(`\n=== AUDITANDO ${label} (${width}x${height}) ===`);
    await send('Emulation.setDeviceMetricsOverride', {
      width,
      height,
      deviceScaleFactor: isMobile ? 2 : 1,
      mobile: isMobile
    });

    await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio?v=' + Date.now() });
    await new Promise(r => setTimeout(r, 4500));
    await evaluate(`if (window.closeOrderModal) window.closeOrderModal();`);

    const metrics = await evaluate(`({
      scrollHeight: document.documentElement.scrollHeight,
      clientHeight: document.documentElement.clientHeight,
      scrollWidth: document.documentElement.scrollWidth,
      clientWidth: document.documentElement.clientWidth
    })`);
    console.log(label, 'metrics:', metrics);

    // Scroll step-by-step and capture every section after animations settle
    const step = Math.floor(height * 0.82);
    let y = 0;
    let idx = 1;
    while (y < metrics.scrollHeight) {
      await evaluate(`window.scrollTo({ top: ${y}, behavior: 'instant' });`);
      await new Promise(r => setTimeout(r, 750));
      await capture(`${label}_${String(idx).padStart(2, '0')}_y${y}.png`);
      y += step;
      idx++;
      if (idx > 22) break;
    }

    await evaluate(`window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' });`);
    await new Promise(r => setTimeout(r, 700));
    await capture(`${label}_bottom.png`);

    await evaluate(`if (window.openOrderModal) window.openOrderModal(2);`);
    await new Promise(r => setTimeout(r, 700));
    await capture(`${label}_modal.png`);
    await evaluate(`if (window.closeOrderModal) window.closeOrderModal();`);

    // Automated deep check on #landingColasteel
    const report = await evaluate(`(() => {
      const root = document.getElementById('landingColasteel') || document.body;
      const vw = window.innerWidth;

      // Check all visible texts for content coherence (doses, days, ratings, prices, etc.)
      const textSnippets = [];
      for (const el of Array.from(root.querySelectorAll('h1, h2, h3, p, li, span, button, blockquote'))) {
        const t = (el.textContent || '').replace(/\\s+/g, ' ').trim();
        if (t && (t.includes('toma') || t.includes('día') || t.includes('opiniones') || t.includes('clientes') || t.includes('ml') || t.includes('$') || t.includes('mes'))) {
          if (t.length < 180) textSnippets.push(t);
        }
      }

      // Check for any unrevealed animation elements
      const unrevealedWords = root.querySelectorAll('h1:not(.cs-words-in), h2:not(.cs-words-in)').length;
      const unrevealedBlocks = root.querySelectorAll('[data-cs-anim]:not(.cs-in-view)').length;

      // Check for any horizontal overflow inside #landingColasteel (excluding marquee)
      const overflows = [];
      for (const el of Array.from(root.querySelectorAll('*'))) {
        if (el.closest('.animate-marquee, .animate-marquee-rev')) continue;
        const cs = window.getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const r = el.getBoundingClientRect();
        if (r.width > 0 && (r.right > vw + 2 || r.left < -2)) {
          overflows.push({
            tag: el.tagName,
            className: (el.className || '').toString().slice(0, 70),
            left: Math.round(r.left),
            right: Math.round(r.right),
            width: Math.round(r.width),
            vw
          });
        }
      }

      return {
        unrevealedWords,
        unrevealedBlocks,
        overflows: overflows.slice(0, 15),
        uniqueFacts: Array.from(new Set(textSnippets)).slice(0, 60)
      };
    })()`);

    fs.writeFileSync(path.join(OUT_DIR, `${label}_audit2.json`), JSON.stringify(report, null, 2));
    console.log(`Saved ${label}_audit2.json`);
  }

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');
      await send('DOM.enable');

      await auditViewport('pc', 1440, 900, false);
      await auditViewport('mobile', 390, 844, true);

      await send('Emulation.clearDeviceMetricsOverride');
      await evaluate(`window.scrollTo({ top: 0, behavior: 'smooth' });`);
      console.log('AUDITORÍA 2 COMPLETADA');
      process.exit(0);
    } catch (e) {
      console.error(e);
      process.exit(1);
    }
  };
}

main();

