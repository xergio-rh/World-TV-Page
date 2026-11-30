const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  const consoleLogs = [];
  const failedRequests = [];

  page.on('console', msg => consoleLogs.push(`[${msg.type()}] ${msg.text()}`));
  page.on('requestfailed', req => failedRequests.push(`${req.url()} (${req.failure().errorText})`));

  console.log('Navigating to https://www.worldtv.com.co/cloruro-de-magnesio...');
  const response = await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 35000 });

  console.log('HTTP Status:', response.status());

  // Wait 2s for all animations / JS
  await page.waitForTimeout(2000);

  // 1. Audit Images
  const imgData = await page.evaluate(() => {
    const images = Array.from(document.querySelectorAll('img'));
    return images.map(img => ({
      src: img.src,
      alt: img.alt,
      naturalWidth: img.naturalWidth,
      naturalHeight: img.naturalHeight,
      displayedWidth: img.offsetWidth,
      displayedHeight: img.offsetHeight,
      isBroken: img.naturalWidth === 0
    }));
  });

  const brokenImgs = imgData.filter(i => i.isBroken);
  console.log(`Total images: ${imgData.length}, Broken images: ${brokenImgs.length}`);
  if (brokenImgs.length > 0) {
    console.log('Broken images list:', brokenImgs);
  }

  // 2. Audit Sections
  const sections = await page.evaluate(() => {
    const secs = Array.from(document.querySelectorAll('section'));
    return secs.map((s, idx) => {
      const h2 = s.querySelector('h2');
      const h3 = s.querySelector('h3');
      const rect = s.getBoundingClientRect();
      const style = window.getComputedStyle(s);
      return {
        idx,
        testid: s.getAttribute('data-testid') || 'none',
        h2: h2 ? h2.innerText.trim() : '',
        h3: h3 ? h3.innerText.trim() : '',
        height: rect.height,
        isVisible: rect.height > 0 && style.display !== 'none' && style.visibility !== 'hidden' && style.opacity !== '0',
        bgColor: style.backgroundColor
      };
    });
  });

  console.log('\n=== SECTIONS AUDIT ===');
  sections.forEach(s => {
    console.log(`[${s.idx}] testid: "${s.testid}" | H2: "${s.h2}" | Height: ${s.height}px | Visible: ${s.isVisible} | BG: ${s.bgColor}`);
  });

  // 3. Check for leftover texts from Blue Line
  const pageText = await page.evaluate(() => document.body.innerText);
  const leftoverAudit = {
    hasBlueLine: /Blue\s*Line/i.test(pageText),
    hasJarabe: /jarabe/i.test(pageText),
    has38500: /38\.500/.test(pageText),
    hasLleva6: /Lleva\s*6/i.test(pageText),
    hasNAD: /NAD\+/i.test(pageText),
    hasResveratrolIng: /Resveratrol\s*antioxidante/i.test(pageText),
    hasYacon: /yac[oó]n/i.test(pageText)
  };
  console.log('\n=== LEFTOVER AUDIT ===', leftoverAudit);

  // 4. Check prices and combos
  const prices = await page.evaluate(() => {
    return {
      price101k: document.body.innerText.includes('101.031'),
      price179k: document.body.innerText.includes('179.800'),
      price221k: document.body.innerText.includes('221.250')
    };
  });
  console.log('\n=== PRICES AUDIT ===', prices);

  // 5. Check interactive elements (Modal & Sticky bar)
  const interactive = await page.evaluate(() => {
    const sticky = document.getElementById('csStickyBar');
    const modal = document.getElementById('csOrderModal');
    return {
      stickyExists: !!sticky,
      stickyVisible: sticky ? window.getComputedStyle(sticky).display !== 'none' : false,
      modalExists: !!modal,
      modalHiddenInitially: modal ? modal.classList.contains('hidden') : false
    };
  });
  console.log('\n=== INTERACTIVE AUDIT ===', interactive);

  // Take full screenshot for review
  await page.screenshot({ path: 'scratch/deep_audit_desktop.png', fullPage: true });

  // Take mobile screenshot
  const mobilePage = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true });
  await mobilePage.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 35000 });
  await mobilePage.waitForTimeout(2000);
  await mobilePage.screenshot({ path: 'scratch/deep_audit_mobile.png', fullPage: true });

  console.log('\nFull desktop and mobile screenshots taken.');

  await browser.close();
})();
