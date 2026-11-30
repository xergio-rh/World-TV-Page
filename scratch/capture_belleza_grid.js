const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  
  await page.goto('https://www.worldtv.com.co/collections/belleza-y-bienestar', { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(1000);

  // Scroll down slightly to show the product cards clearly
  await page.evaluate(() => window.scrollBy(0, 450));
  await page.waitForTimeout(500);

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/belleza_products_clean_grid.png' });
  console.log('Saved grid screenshot');

  await browser.close();
})();

