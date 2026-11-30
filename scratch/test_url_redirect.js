const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  
  // Test 1: Navigation from /colasteel
  console.log('Testing redirect from /colasteel...');
  const page1 = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await page1.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 30000 });
  await page1.waitForTimeout(1000);
  const finalUrl1 = page1.url();
  console.log('Final URL when entering /colasteel:', finalUrl1);

  // Test 2: Direct navigation to /cloruro-de-magnesio
  console.log('Testing direct navigation to /cloruro-de-magnesio...');
  const page2 = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await page2.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 30000 });
  await page2.waitForTimeout(1000);
  const finalUrl2 = page2.url();
  console.log('Final URL when entering /cloruro-de-magnesio:', finalUrl2);
  const pageTitle = await page2.title();
  console.log('Page Title:', pageTitle);

  // Capture screenshot of the verified page
  await page2.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_de_magnesio_url_verified.png', fullPage: false });
  console.log('Screenshot saved to cloruro_de_magnesio_url_verified.png');

  await browser.close();
})();

