const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(2500);

  const hero = await page.$('[data-testid="hero"]');
  if (hero) await hero.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_crop_hero.png' });

  const ing = await page.$('[data-testid="ingredients"]');
  if (ing) await ing.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_crop_ingredients.png' });

  const combos = await page.$('section.bg-ice:has-text("Mientras más llevas")');
  if (combos) await combos.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/live_crop_combos.png' });

  await browser.close();
  console.log('CROPS DONE!');
})();

