const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });
  await page.evaluate(() => window.scrollTo(0, 1200));
  await page.waitForTimeout(600);

  const stickyState = await page.$eval('#csStickyBar', el => ({
    classes: el.className,
    display: window.getComputedStyle(el).display,
    opacity: window.getComputedStyle(el).opacity,
    transform: window.getComputedStyle(el).transform,
    visibility: window.getComputedStyle(el).visibility,
    zIndex: window.getComputedStyle(el).zIndex
  })).catch(e => ({ error: e.message }));
  console.log('Desktop sticky bar state:', JSON.stringify(stickyState, null, 2));

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_sticky_desktop.png' });

  await browser.close();
})();

