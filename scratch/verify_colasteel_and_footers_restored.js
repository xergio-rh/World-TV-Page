const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const page = await context.newPage();

  console.log('Testing Colasteel fixed sticky button & footers restored...');

  // 1. Check Colasteel
  await page.goto('https://worldtvcolombia.myshopify.com/colasteel', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.scrollTo(0, 900));
  await page.waitForTimeout(600);

  const csBtnInfo = await page.evaluate(() => {
    const btn = document.querySelector('.cs-sticky-btn');
    if (!btn) return { found: false };
    const s = window.getComputedStyle(btn);
    return {
      found: true,
      text: btn.innerText.trim(),
      background: s.backgroundImage || s.backgroundColor,
      color: s.color,
      borderRadius: s.borderRadius,
      padding: s.padding,
      boxShadow: s.boxShadow
    };
  });
  console.log('\n[Colasteel Sticky Button]:', csBtnInfo);

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_fixed_sticky.png' });
  console.log('Saved screenshot: colasteel_fixed_sticky.png');

  // Check Colasteel bottom footer
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(500);
  const csFooterInfo = await page.evaluate(() => {
    const f = document.querySelector('.cs-landing-footer');
    return {
      exists: !!f,
      visible: f ? (window.getComputedStyle(f).display !== 'none' && f.offsetHeight > 0) : false,
      text: f ? f.innerText.slice(0, 80) : ''
    };
  });
  console.log('[Colasteel Landing Footer]:', csFooterInfo);

  // 2. Check Melena footer
  await page.goto('https://worldtvcolombia.myshopify.com/melena', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(500);
  const mlFooterInfo = await page.evaluate(() => {
    const f = document.querySelector('.ml-footer-section');
    return {
      exists: !!f,
      visible: f ? (window.getComputedStyle(f).display !== 'none' && f.offsetHeight > 0) : false,
      text: f ? f.innerText.slice(0, 80) : ''
    };
  });
  console.log('\n[Melena Landing Footer]:', mlFooterInfo);

  // 3. Check Serum: store footer should be hidden
  await page.goto('https://worldtvcolombia.myshopify.com/serum', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(500);
  const serumFooterInfo = await page.evaluate(() => {
    const storeFooter = document.querySelector('#shopify-section-footer, .site-footer');
    return {
      storeFooterHidden: !storeFooter || window.getComputedStyle(storeFooter).display === 'none' || storeFooter.offsetHeight === 0
    };
  });
  console.log('\n[Serum Store Footer Hidden]:', serumFooterInfo);

  await browser.close();
})();

