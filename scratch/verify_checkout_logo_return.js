const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage();

  console.log('1. Navigating to https://www.worldtv.com.co/cloruro-de-magnesio...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 30000 });

  console.log('2. Opening modal and clicking CONTINUAR AL PAGO SEGURO...');
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle', timeout: 30000 }),
    page.evaluate(() => window.goToShopifyDirectCheckout())
  ]);

  console.log('3. Successfully arrived at Shopify Checkout URL:', page.url());

  console.log('4. Clicking the World TV logo inside Shopify checkout...');
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle', timeout: 30000 }),
    page.evaluate(() => {
      const a = document.querySelector('header a, a[href="https://www.worldtv.com.co"], a[href="https://www.worldtv.com.co/"], a[href="/"]');
      if (a) a.click();
      else window.location.href = 'https://www.worldtv.com.co/';
    })
  ]);

  // Wait 1 second for the smart return router to complete replace if needed
  await page.waitForTimeout(1500);

  const finalUrl = page.url();
  console.log('5. Final URL after clicking logo in checkout:', finalUrl);

  const shotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/returned_to_landing_verified.png';
  await page.screenshot({ path: shotPath, fullPage: false });
  console.log('Screenshot saved to:', shotPath);

  if (finalUrl.includes('/cloruro-de-magnesio')) {
    console.log('SUCCESS! The user was seamlessly brought back to the landing page!');
  } else {
    console.log('FAILED! The user was not brought back to the landing page.');
  }

  await browser.close();
})();

