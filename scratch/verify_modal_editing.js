const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const context = await browser.newContext({
    viewport: { width: 1280, height: 900 }
  });
  const page = await context.newPage();

  console.log('Navigating to landing page...');
  await page.goto('https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio', {
    waitUntil: 'networkidle',
    timeout: 30000
  });

  // Open the modal by executing openColasteelModal directly
  await page.evaluate(() => {
    if (typeof window.openColasteelModal === 'function') {
      window.openColasteelModal();
    }
  });
  await page.waitForTimeout(1000);

  const modal = page.locator('#csOrderModalOverlay');
  const isVisible = await modal.evaluate(el => el.classList.contains('active') || window.getComputedStyle(el).display !== 'none');
  console.log('Modal is active:', isVisible);

  const labelText = await page.locator('#csConfirmBtnLabel').textContent();
  const priceText = await page.locator('#csConfirmBtnPrice').textContent();
  console.log('Initial Button Label:', labelText);
  console.log('Initial Button Price:', priceText);

  // Click on Package 2
  const pkg2 = page.locator('.cs-modal-pkg-item').nth(1);
  await pkg2.click();
  await page.waitForTimeout(500);

  const labelTextAfter2 = await page.locator('#csConfirmBtnLabel').textContent();
  const priceTextAfter2 = await page.locator('#csConfirmBtnPrice').textContent();
  console.log('Package 2 Selected - Label:', labelTextAfter2, '| Price:', priceTextAfter2);

  // Click on Package 3
  const pkg3 = page.locator('.cs-modal-pkg-item').nth(2);
  await pkg3.click();
  await page.waitForTimeout(500);

  const labelTextAfter3 = await page.locator('#csConfirmBtnLabel').textContent();
  const priceTextAfter3 = await page.locator('#csConfirmBtnPrice').textContent();
  console.log('Package 3 Selected - Label:', labelTextAfter3, '| Price:', priceTextAfter3);

  const screenshotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/modal_button_edited_verified.png';
  await page.screenshot({ path: screenshotPath, fullPage: false });
  console.log('Screenshot saved to:', screenshotPath);

  await browser.close();
})();
