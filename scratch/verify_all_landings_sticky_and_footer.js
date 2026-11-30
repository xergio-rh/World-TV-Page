const { chromium } = require('playwright');
const fs = require('fs');

const landings = [
  { name: 'serum', path: '/serum', stickyId: 'sfStickyBar', priceId: 'sfStickyPrice' },
  { name: 'colasteel', path: '/colasteel', stickyId: 'csStickyBar', priceId: 'csStickyPriceText' },
  { name: 'melena', path: '/melena', stickyId: 'mlStickyBar', priceId: 'mlStickyPriceText' },
  { name: 'resveratrol', path: '/resveratrol', stickyId: 'resStickyBar', priceId: 'resStickyPriceText' },
  { name: 'inositol', path: '/inositol', stickyId: 'inoStickyBar', priceId: 'inoStickyPriceText' },
  { name: 'amalaki', path: '/amalaki', stickyId: 'amaStickyBar', priceId: 'amaStickyPrice' },
  { name: 'colageno', path: '/colageno-marino', stickyId: 'cmStickyBar', priceId: 'cmStickyPrice' },
  { name: 'citrato', path: '/citrato', stickyId: 'citStickyBar', priceId: 'citStickyPrice' }
];

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const page = await context.newPage();

  console.log('Testing 8 Landings on Live Store (mobile viewport)...');
  const results = [];

  for (const item of landings) {
    const url = `https://worldtvcolombia.myshopify.com${item.path}`;
    console.log(`\nNavigating to: ${url}`);
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 });
    await page.waitForTimeout(1500);

    // 1. Initial State (scrollY = 0)
    const initialCheck = await page.evaluate((cfg) => {
      const footer = document.querySelector('#shopify-section-footer, footer, .site-footer');
      const footerVisible = footer ? (window.getComputedStyle(footer).display !== 'none' && footer.offsetHeight > 0) : false;

      const bar = document.getElementById(cfg.stickyId);
      const barExists = !!bar;
      let barVisibleOnTop = false;
      if (bar) {
        const style = window.getComputedStyle(bar);
        barVisibleOnTop = bar.classList.contains('is-visible') || (style.opacity !== '0' && style.visibility !== 'hidden' && style.display !== 'none' && !style.transform.includes('115%'));
      }

      return { footerVisible, barExists, barVisibleOnTop };
    }, item);

    // 2. Scrolled State (scrollY = 900)
    await page.evaluate(() => window.scrollTo(0, 900));
    await page.waitForTimeout(600);

    const scrolledCheck = await page.evaluate((cfg) => {
      const footer = document.querySelector('#shopify-section-footer, footer, .site-footer');
      const footerVisible = footer ? (window.getComputedStyle(footer).display !== 'none' && footer.offsetHeight > 0) : false;

      const bar = document.getElementById(cfg.stickyId);
      let barVisibleOnScroll = false;
      let priceText = '';
      if (bar) {
        const style = window.getComputedStyle(bar);
        barVisibleOnScroll = bar.classList.contains('is-visible') && style.display !== 'none' && style.opacity === '1';
        const priceEl = document.getElementById(cfg.priceId);
        priceText = priceEl ? priceEl.innerText.trim() : '';
      }

      const waBtn = document.querySelector('.wtv-whatsapp-float');
      let waBottom = '';
      if (waBtn) {
        waBottom = window.getComputedStyle(waBtn).bottom;
      }

      return { footerVisible, barVisibleOnScroll, priceText, waBottom };
    }, item);

    console.log(`Result for ${item.name}:`);
    console.log(`  - Footer visible initially: ${initialCheck.footerVisible} (Expected: false)`);
    console.log(`  - Footer visible on scroll: ${scrolledCheck.footerVisible} (Expected: false)`);
    console.log(`  - Sticky Bar exists: ${initialCheck.barExists}`);
    console.log(`  - Sticky Bar visible on scroll: ${scrolledCheck.barVisibleOnScroll} (Expected: true)`);
    console.log(`  - Sticky Bar price: "${scrolledCheck.priceText}"`);
    console.log(`  - WhatsApp bottom position: ${scrolledCheck.waBottom}`);

    results.push({
      landing: item.name,
      footerHidden: !initialCheck.footerVisible && !scrolledCheck.footerVisible,
      stickyWorks: scrolledCheck.barVisibleOnScroll,
      price: scrolledCheck.priceText,
      waBottom: scrolledCheck.waBottom
    });

    // Capture screenshot of scrolled state for verification
    if (['serum', 'melena', 'colasteel', 'citrato'].includes(item.name)) {
      await page.screenshot({ path: `/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verify_${item.name}_sticky_mobile.png` });
      console.log(`  -> Screenshot saved: verify_${item.name}_sticky_mobile.png`);
    }
  }

  console.log('\n================ SUMMARY ================');
  console.table(results);

  await browser.close();
})();

