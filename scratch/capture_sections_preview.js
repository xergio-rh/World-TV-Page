const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  await page.goto('https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio', { waitUntil: 'networkidle' });

  // Scroll to absorption
  const abs = page.locator('.cs-absorption-section');
  await abs.scrollIntoViewIfNeeded();
  await page.waitForTimeout(500);

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/preview_absorption.png' });

  // Scroll to comparison
  const comp = page.locator('.cs-comparison-section');
  await comp.scrollIntoViewIfNeeded();
  await page.waitForTimeout(500);

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/preview_comparison.png' });

  await browser.close();
})();

