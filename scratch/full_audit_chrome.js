const fs = require('fs');
const path = require('path');

const OUT_DIR = '/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/scratch/audit_shots';
fs.mkdirSync(OUT_DIR, { recursive: true });

async function main() {
  const tabsRes = await fetch('http://127.0.0.1:9222/json/list');
  const tabs = await tabsRes.json();
  let pageTab = tabs.find(t => t.type === 'page' && t.url.includes('worldtv.com.co/cloruro-de-magnesio'));
  if (!pageTab) {
    pageTab = tabs.find(t => t.type === 'page');
  }
  if (!pageTab) {
    console.error('No page tab found');
    process.exit(1);
  }

  console.log('Conectando a:', pageTab.title, pageTab.webSocketDebuggerUrl);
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
    if (res.exceptionDetails) {
      console.error('Eval exception:', res.exceptionDetails);
    }
    return res.result ? res.result.value : null;
  }

  async function captureViewport(filename) {
    const shot = await send('Page.captureScreenshot', { format: 'png' });
    const fullPath = path.join(OUT_DIR, filename);
    fs.writeFileSync(fullPath, Buffer.from(shot.data, 'base64'));
    console.log('Saved:', fullPath);
  }

  async function runAuditForViewport(label, width, height, isMobile) {
    console.log(`\n=== AUDITANDO ${label} (${width}x${height}) ===`);
    await send('Emulation.setDeviceMetricsOverride', {
      width,
      height,
      deviceScaleFactor: isMobile ? 2 : 1,
      mobile: isMobile
    });

    await send('Page.navigate', { url: 'https://www.worldtv.com.co/cloruro-de-magnesio' });
    await new Promise(r => setTimeout(r, 4500));

    // Close modal if open
    await evaluate(`if (window.closeOrderModal) window.closeOrderModal();`);

    const metrics = await evaluate(`({
      scrollHeight: document.documentElement.scrollHeight,
      clientHeight: document.documentElement.clientHeight,
      scrollWidth: document.documentElement.scrollWidth,
      clientWidth: document.documentElement.clientWidth
    })`);
    console.log('Dimensiones:', metrics);

    // Scroll step by step from top to bottom
    const step = Math.floor(height * 0.85);
    let currentY = 0;
    let index = 1;
    while (currentY < metrics.scrollHeight) {
      await evaluate(`window.scrollTo({ top: ${currentY}, behavior: 'instant' });`);
      await new Promise(r => setTimeout(r, 600));
      await captureViewport(`${label}_sec_${String(index).padStart(2, '0')}_y${currentY}.png`);
      currentY += step;
      index++;
      if (index > 20) break;
    }

    // Bottom shot
    await evaluate(`window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' });`);
    await new Promise(r => setTimeout(r, 600));
    await captureViewport(`${label}_bottom.png`);

    // Open modal and capture
    await evaluate(`if (window.openOrderModal) window.openOrderModal(2);`);
    await new Promise(r => setTimeout(r, 700));
    await captureViewport(`${label}_modal.png`);
    await evaluate(`if (window.closeOrderModal) window.closeOrderModal();`);

    // Run automated DOM geometry & visual bug checks
    const auditReport = await evaluate(`(() => {
      const issues = [];
      const vw = window.innerWidth;
      const vh = window.innerHeight;

      // 1. Horizontal overflow elements
      const allEls = Array.from(document.querySelectorAll('*'));
      const overflowing = [];
      for (const el of allEls) {
        const style = window.getComputedStyle(el);
        if (style.display === 'none' || style.visibility === 'hidden') continue;
        const r = el.getBoundingClientRect();
        if (r.width > 0 && (r.right > vw + 2 || r.left < -2)) {
          overflowing.push({
            tag: el.tagName,
            id: el.id,
            className: (el.className || '').toString().slice(0, 80),
            left: Math.round(r.left),
            right: Math.round(r.right),
            width: Math.round(r.width),
            vw
          });
        }
      }

      // 2. Broken or unloaded images
      const brokenImgs = [];
      for (const img of Array.from(document.querySelectorAll('img'))) {
        const r = img.getBoundingClientRect();
        const style = window.getComputedStyle(img);
        if (!img.complete || img.naturalWidth === 0) {
          brokenImgs.push({ src: img.src, alt: img.alt });
        }
      }

      // 3. Low contrast / white text on light background
      const contrastIssues = [];
      function parseRgb(str) {
        const m = str.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
        if (!m) return null;
        return { r: +m[1], g: +m[2], b: +m[3], a: m[4] !== undefined ? +m[4] : 1 };
      }
      function getEffectiveBg(el) {
        let cur = el;
        while (cur && cur !== document.documentElement) {
          const bg = window.getComputedStyle(cur).backgroundColor;
          const bgImg = window.getComputedStyle(cur).backgroundImage;
          if (bgImg && bgImg !== 'none') return { gradient: bgImg.slice(0, 60) };
          const c = parseRgb(bg);
          if (c && c.a > 0.1) return c;
          cur = cur.parentElement;
        }
        return { r: 255, g: 255, b: 255, a: 1 };
      }
      function luminance(c) {
        return 0.2126 * c.r + 0.7152 * c.g + 0.0722 * c.b;
      }

      for (const el of allEls) {
        if (el.children.length > 0) continue;
        const txt = (el.textContent || '').trim();
        if (!txt) continue;
        const cs = window.getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
        const fg = parseRgb(cs.color);
        const bg = getEffectiveBg(el);
        if (fg && bg && !bg.gradient) {
          const lumDiff = Math.abs(luminance(fg) - luminance(bg));
          if (lumDiff < 40) {
            contrastIssues.push({
              text: txt.slice(0, 50),
              tag: el.tagName,
              className: (el.className || '').toString().slice(0, 60),
              fg: cs.color,
              bg: \`rgb(\${bg.r},\${bg.g},\${bg.b})\`
            });
          }
        }
      }

      // 4. Clipped text or overflow hidden cutting content
      const clippedEls = [];
      for (const el of allEls) {
        const cs = window.getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        if ((cs.overflowY === 'hidden' || cs.overflow === 'hidden') && el.scrollHeight > el.clientHeight + 8 && el.clientHeight > 0 && el.clientHeight < 400) {
          clippedEls.push({
            tag: el.tagName,
            id: el.id,
            className: (el.className || '').toString().slice(0, 70),
            clientHeight: el.clientHeight,
            scrollHeight: el.scrollHeight,
            text: (el.textContent || '').trim().slice(0, 60)
          });
        }
      }

      // 5. Sticky bar covering footer or last CTA at bottom of page
      const footer = document.querySelector('footer');
      const stickyBar = document.getElementById('csStickyBar');
      let footerPaddingInfo = null;
      if (footer && stickyBar) {
        const fStyle = window.getComputedStyle(footer);
        const sbRect = stickyBar.getBoundingClientRect();
        footerPaddingInfo = {
          footerPaddingBottom: fStyle.paddingBottom,
          stickyBarHeight: Math.round(sbRect.height)
        };
      }

      // 6. Overlapping sibling elements
      const overlaps = [];
      const containers = Array.from(document.querySelectorAll('section, main, header, footer, #seccion-paquetes, #csOrderModal'));
      for (const sec of containers) {
        const boxes = Array.from(sec.querySelectorAll('h1, h2, h3, p, button, a, img, span.eyebrow')).filter(e => {
          const cs = window.getComputedStyle(e);
          return cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0;
        });
        for (let i = 0; i < boxes.length; i++) {
          for (let j = i + 1; j < boxes.length; j++) {
            const a = boxes[i];
            const b = boxes[j];
            if (a.contains(b) || b.contains(a)) continue;
            const ra = a.getBoundingClientRect();
            const rb = b.getBoundingClientRect();
            if (ra.width === 0 || ra.height === 0 || rb.width === 0 || rb.height === 0) continue;
            const xOverlap = Math.max(0, Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left));
            const yOverlap = Math.max(0, Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top));
            if (xOverlap > 4 && yOverlap > 4) {
              overlaps.push({
                a: { tag: a.tagName, text: (a.textContent || a.alt || '').trim().slice(0, 35), class: (a.className||'').toString().slice(0,40) },
                b: { tag: b.tagName, text: (b.textContent || b.alt || '').trim().slice(0, 35), class: (b.className||'').toString().slice(0,40) },
                overlapArea: \`\${Math.round(xOverlap)}x\${Math.round(yOverlap)}\`
              });
            }
          }
        }
      }

      // 7. Fonts actually rendered on headings and buttons
      const fontAudit = [];
      for (const el of Array.from(document.querySelectorAll('h1, h2, h3, button, a'))) {
        const cs = window.getComputedStyle(el);
        if (cs.display === 'none') continue;
        fontAudit.push({
          tag: el.tagName,
          text: (el.textContent || '').trim().slice(0, 35),
          fontFamily: cs.fontFamily,
          fontSize: cs.fontSize,
          fontWeight: cs.fontWeight,
          color: cs.color
        });
      }

      return {
        overflowing: overflowing.slice(0, 20),
        brokenImgs,
        contrastIssues: contrastIssues.slice(0, 20),
        clippedEls: clippedEls.slice(0, 20),
        footerPaddingInfo,
        overlaps: overlaps.slice(0, 20),
        fontAudit: fontAudit.slice(0, 30)
      };
    })()`);

    fs.writeFileSync(path.join(OUT_DIR, `${label}_report.json`), JSON.stringify(auditReport, null, 2));
    console.log(`Reporte guardado: ${label}_report.json`);
  }

  ws.onopen = async () => {
    try {
      await send('Page.enable');
      await send('Runtime.enable');
      await send('DOM.enable');
      await send('Emulation.clearDeviceMetricsOverride');

      // 1. Desktop PC (1440x900)
      await runAuditForViewport('pc', 1440, 900, false);

      // 2. Mobile Phone (390x844 - iPhone 14/15 Pro)
      await runAuditForViewport('mobile', 390, 844, true);

      // Restore normal desktop view on the user's visible browser
      await send('Emulation.clearDeviceMetricsOverride');
      await evaluate(`window.scrollTo({ top: 0, behavior: 'smooth' });`);

      console.log('AUDITORÍA COMPLETA FINALIZADA');
      process.exit(0);
    } catch (e) {
      console.error('Error:', e);
      process.exit(1);
    }
  };
}

main();

