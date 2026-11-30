const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });

  console.log('Testing /cart/46782984323246:1 directly...');
  const response = await page.goto('https://www.worldtv.com.co/cart/46782984323246:1', { waitUntil: 'networkidle', timeout: 30000 });
  console.log('Final URL:', page.url());
  console.log('Status:', response.status());

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/shopify_checkout_permalink.png' });
  console.log('Screenshot saved.');

  await browser.close();
})();

