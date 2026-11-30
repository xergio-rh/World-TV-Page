const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });

  console.log('Visiting https://www.worldtv.com.co/cloruro-de-magnesio...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });

  await page.evaluate(() => window.scrollTo(0, 600));
  await page.waitForTimeout(500);

  const priceText = await page.$eval('#csStickyPriceText', el => el.innerText.trim());
  const labelText = await page.$eval('.cs-sticky-label', el => el.innerText.trim());
  console.log('Sticky bar label:', labelText);
  console.log('Sticky bar price:', priceText);

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_sticky_101k_verified.png' });
  console.log('Screenshot saved to cloruro_sticky_101k_verified.png');

  await browser.close();
})();

