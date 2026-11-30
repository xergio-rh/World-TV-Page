const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // Desktop
  const desktopPage = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Navigating to live site (Desktop)...');
  await desktopPage.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'domcontentloaded', timeout: 25000 });
  await desktopPage.waitForTimeout(3000);

  // Check images status
  const imagesReport = await desktopPage.evaluate(() => {
    const colasteelView = document.querySelector('#wtv-view-colasteel');
    if (!colasteelView) return { error: 'No colasteel view' };
    const imgs = Array.from(colasteelView.querySelectorAll('img')).map(img => ({
      alt: img.alt,
      src: img.src.split('?')[0].slice(-35),
      naturalWidth: img.naturalWidth,
      naturalHeight: img.naturalHeight,
      isBroken: img.naturalWidth === 0
    }));
    return {
      total: imgs.length,
      broken: imgs.filter(i => i.isBroken).length,
      imgs
    };
  });

  console.log('Images Report:\n', JSON.stringify(imagesReport, null, 2));

  await desktopPage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_fixed_desktop.png', fullPage: true });

  // Mobile
  const mobilePage = await browser.newPage({ viewport: { width: 390, height: 844 } });
  console.log('Navigating to live site (Mobile)...');
  await mobilePage.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'domcontentloaded', timeout: 25000 });
  await mobilePage.waitForTimeout(3000);
  await mobilePage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_fixed_mobile.png', fullPage: true });

  await browser.close();
  console.log('ALL LIVE VERIFICATIONS CAPTURED SUCCESSFULLY!');
})();

