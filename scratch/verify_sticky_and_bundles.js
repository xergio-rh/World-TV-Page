const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  console.log('Visiting https://www.worldtv.com.co/cloruro-de-magnesio ...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });

  // Scroll to make sticky bar appear
  await page.evaluate(() => window.scrollTo(0, 1000));
  await page.waitForTimeout(600);

  // Click sticky bar "COMPRAR AHORA"
  console.log('Clicking sticky bar button...');
  await page.locator('#csStickyBar button').click();
  await page.waitForTimeout(600);

  const modalActive = await page.locator('#csOrderModalOverlay').evaluate(el => el.classList.contains('active'));
  console.log('Modal is active after clicking sticky button:', modalActive);

  const label = await page.locator('#csConfirmBtnLabel').textContent();
  const price = await page.locator('#csConfirmBtnPrice').textContent();
  console.log('Modal button text:', label, price);

  // Take screenshot
  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/sticky_modal_live_verified.png' });
  console.log('Saved screenshot to sticky_modal_live_verified.png');

  // Close modal
  await page.locator('.cs-modal-close-btn').click();
  await page.waitForTimeout(400);

  // Click bundle 1 card "COMPRAR AHORA"
  console.log('Clicking bundle card button...');
  await page.locator('.cs-bundle-select-btn').first().click();
  await page.waitForTimeout(600);
  const modalActive2 = await page.locator('#csOrderModalOverlay').evaluate(el => el.classList.contains('active'));
  console.log('Modal is active after clicking bundle card:', modalActive2);

  await browser.close();
})();

