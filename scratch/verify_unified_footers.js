const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const page = await context.newPage();

  console.log('Verifying Colasteel, Resveratrol, and Serum footers...');

  // 1. Colasteel
  await page.goto('https://worldtvcolombia.myshopify.com/colasteel', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(600);

  const csFooter = await page.evaluate(() => {
    const f = document.querySelector('.cs-landing-footer');
    const hasLogo = f ? !!f.querySelector('img') : false;
    const hasBadges = f ? f.innerText.includes('PAGOS 100% CONTRAENTREGA') && f.innerText.includes('COMPRA PROTEGIDA SSL') : false;
    const hasNit = f ? f.innerText.includes('901.452.128-4') : false;
    return { hasLogo, hasBadges, hasNit, text: f ? f.innerText.slice(0, 100) : '' };
  });
  console.log('\n[Colasteel Institutional Footer]:', csFooter);
  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_bottom_matched.png' });

  // 2. Serum
  await page.goto('https://worldtvcolombia.myshopify.com/serum', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(600);

  const sfFooter = await page.evaluate(() => {
    const f = document.querySelector('.sf-landing-footer');
    const hasLogo = f ? !!f.querySelector('img') : false;
    const hasBadges = f ? f.innerText.includes('PAGOS 100% CONTRAENTREGA') && f.innerText.includes('COMPRA PROTEGIDA SSL') : false;
    const hasNit = f ? f.innerText.includes('901.452.128-4') : false;
    return { hasLogo, hasBadges, hasNit, text: f ? f.innerText.slice(0, 100) : '' };
  });
  console.log('\n[Serum Institutional Footer]:', sfFooter);
  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/serum_bottom_matched.png' });

  await browser.close();
})();

