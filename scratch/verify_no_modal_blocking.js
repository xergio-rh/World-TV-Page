const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  console.log('Visiting page in editor mode preview...');
  await page.goto('https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio', { waitUntil: 'networkidle' });

  // Fire a synthetic shopify:section:select event (just like Shopify does when clicking any section)
  await page.evaluate(() => {
    document.dispatchEvent(new CustomEvent('shopify:section:select', {
      detail: { sectionId: 'template--28220112863406__cs_table' }
    }));
  });
  await page.waitForTimeout(500);

  const modalActive = await page.locator('#csOrderModalOverlay').evaluate(el => el.classList.contains('active'));
  console.log('Modal active after section select event:', modalActive);

  // Take screenshot
  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/editor_no_modal_blocking.png' });
  console.log('Saved screenshot to editor_no_modal_blocking.png');

  await browser.close();
})();

