
const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  
  await page.goto('https://www.worldtv.com.co/citrato-de-magnesio', { waitUntil: 'networkidle' });

  // Scroll to very bottom
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(1000);

  const footer = await page.evaluate(() => {
    const el = document.querySelector('.wtv-unified-landing-footer');
    if (!el) return null;
    const rect = el.getBoundingClientRect();
    return {
      text: el.innerText,
      display: window.getComputedStyle(el).display,
      visibility: window.getComputedStyle(el).visibility,
      opacity: window.getComputedStyle(el).opacity,
      top: rect.top,
      bottom: rect.bottom,
      height: rect.height,
      parent: el.parentElement.id || el.parentElement.className
    };
  });

  console.log('CITRATO FOOTER:', JSON.stringify(footer, null, 2));

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/citrato_bottom.png' });
  await browser.close();
})();
