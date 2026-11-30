const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });
  
  const count = await page.$$eval('#csStickyBar', els => els.length);
  console.log('Number of #csStickyBar elements found on live page:', count);
  
  await page.evaluate(() => window.scrollTo(0, 1000));
  await page.waitForTimeout(500);

  const stickyStates = await page.$$eval('#csStickyBar', els => els.map(el => ({
    classes: el.className,
    offsetParent: el.offsetParent !== null,
    display: window.getComputedStyle(el).display,
    opacity: window.getComputedStyle(el).opacity,
    transform: window.getComputedStyle(el).transform,
    visibility: window.getComputedStyle(el).visibility
  })));
  console.log('Sticky bar states after scroll:', JSON.stringify(stickyStates, null, 2));

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_sticky_debug.png' });

  await browser.close();
})();

