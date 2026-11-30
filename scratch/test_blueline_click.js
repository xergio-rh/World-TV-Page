const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  await page.goto('https://bluelinecolombia.com/', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(2000);

  // Find the first CTA button
  const ctaBtn = await page.locator('button:has-text("PEDIR AHORA")').first();
  console.log('CTA Button text:', await ctaBtn.innerText());

  // Click it and see what happens
  const [navResponse] = await Promise.all([
    page.waitForNavigation({ timeout: 5000 }).catch(() => null),
    ctaBtn.click()
  ]);

  await page.waitForTimeout(1500);

  console.log('Current URL after click:', page.url());

  // Check if a dialog/modal or new element appeared
  const newDialog = await page.$('[role="dialog"], [role="alertdialog"], .modal, [class*="dialog"]');
  console.log('Dialog opened:', !!newDialog);
  if (newDialog) {
    console.log('Dialog HTML:', await newDialog.innerHTML());
  }

  // Check scroll position
  const scrollY = await page.evaluate(() => window.scrollY);
  console.log('Scroll Y after click:', scrollY);

  // Take screenshot after click
  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/blueline_after_click.png' });

  await browser.close();
})();

