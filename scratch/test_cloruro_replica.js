const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // 1. Desktop test
  const desktopPage = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const localFile = 'file://' + path.resolve('cloruro-de-magnesio.html');
  console.log('Loading local file:', localFile);
  await desktopPage.goto(localFile, { waitUntil: 'domcontentloaded', timeout: 15000 });
  await desktopPage.waitForTimeout(1000);

  await desktopPage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_blueline_desktop.png', fullPage: true });

  // 2. Test modal click
  console.log('Testing modal trigger...');
  const cta = await desktopPage.locator('button:has-text("PEDIR AHORA")').first();
  await cta.click();
  await desktopPage.waitForTimeout(500);

  await desktopPage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_modal_opened.png' });

  // 3. Mobile test
  const mobilePage = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await mobilePage.goto(localFile, { waitUntil: 'domcontentloaded', timeout: 15000 });
  await mobilePage.waitForTimeout(1000);

  await mobilePage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_blueline_mobile.png', fullPage: true });

  await browser.close();
  console.log('ALL VERIFICATION SCREENSHOTS CAPTURED!');
})();
