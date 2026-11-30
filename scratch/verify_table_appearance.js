const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // Mobile viewport like in user's screenshot
  const page = await browser.newPage({ viewport: { width: 430, height: 932 } });

  console.log('Visiting https://www.worldtv.com.co/cloruro-de-magnesio ...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });

  // Scroll to comparison table
  const tableSec = page.locator('.cs-table-section, .cs-compare-table').first();
  await tableSec.scrollIntoViewIfNeeded();
  await page.waitForTimeout(600);

  // Take screenshot of comparison table section
  await tableSec.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/tabla_comparativa_arreglada.png' });
  console.log('Saved screenshot to tabla_comparativa_arreglada.png');

  // Also desktop view
  await page.setViewportSize({ width: 1200, height: 900 });
  await page.waitForTimeout(400);
  await tableSec.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/tabla_comparativa_desktop.png' });
  console.log('Saved screenshot to tabla_comparativa_desktop.png');

  await browser.close();
})();

