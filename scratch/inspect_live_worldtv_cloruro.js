const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // Desktop
  const desktopPage = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Navigating to https://www.worldtv.com.co/cloruro-de-magnesio (Desktop)...');
  await desktopPage.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'domcontentloaded', timeout: 20000 });
  await desktopPage.waitForTimeout(3000);
  await desktopPage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_worldtv_desktop.png', fullPage: true });

  // Mobile
  const mobilePage = await browser.newPage({ viewport: { width: 390, height: 844 } });
  console.log('Navigating to mobile...');
  await mobilePage.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'domcontentloaded', timeout: 20000 });
  await mobilePage.waitForTimeout(3000);
  await mobilePage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_worldtv_mobile.png', fullPage: true });

  const info = await desktopPage.evaluate(() => {
    return {
      title: document.title,
      url: window.location.href,
      htmlSnippet: document.body.innerHTML.slice(0, 500)
    };
  });
  console.log('Page info:', JSON.stringify(info, null, 2));

  await browser.close();
  console.log('SCREENSHOTS CAPTURED!');
})();
