const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const localFile = 'file://' + path.resolve('cloruro-de-magnesio.html');

  await page.goto(localFile, { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1000);

  // 1. Hero
  const hero = await page.$('[data-testid="hero"]');
  if (hero) await hero.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_preview_hero.png' });

  // 2. Section 1: Por qué somos tu mejor opción
  const sec1 = await page.$('section.bg-ice:has-text("¿Por qué somos tu mejor opción?")');
  if (sec1) await sec1.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_preview_ventaja.png' });

  // 3. Section 2: ¿Te pasa esto?
  const sec2 = await page.$('section.bg-ice:has-text("¿Te pasa esto?")');
  if (sec2) await sec2.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_preview_dolor.png' });

  // 4. Section 7: Pricing / Combos
  const sec7 = await page.$('section.bg-ice:has-text("Mientras más llevas")');
  if (sec7) await sec7.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_preview_combos.png' });

  // 5. Section 9: Comparativa
  const sec9 = await page.$('[data-testid="comparison"]');
  if (sec9) await sec9.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_preview_tabla.png' });

  await browser.close();
  console.log('SECTION PREVIEWS CAPTURED!');
})();

