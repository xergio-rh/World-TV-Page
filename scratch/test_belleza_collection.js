const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  
  console.log('Visiting https://www.worldtv.com.co/collections/belleza-y-bienestar...');
  await page.goto('https://www.worldtv.com.co/collections/belleza-y-bienestar', { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(1000);

  // Check product titles present in the collection
  const titles = await page.$$eval('.product-card .product-title', els => els.map(e => e.innerText.trim()));
  console.log('Products displayed in Belleza y Bienestar:', titles);

  const counterText = await page.$eval('.catalog-counter', el => el.innerText.trim()).catch(() => 'no counter');
  console.log('Counter displayed:', counterText);

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/belleza_collection_clean.png', fullPage: false });
  console.log('Screenshot saved to belleza_collection_clean.png');

  await browser.close();
})();

