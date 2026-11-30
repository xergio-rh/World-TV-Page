const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await context.newPage();

  console.log('1. Cargando https://worldtv.com.co/cloruro-de-magnesio ...');
  await page.goto('https://worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 35000 });

  // Scroll down slightly to make sticky bar appear
  console.log('2. Scrolleando 800px para mostrar el sticky bar...');
  await page.evaluate(() => window.scrollTo(0, 800));
  await page.waitForTimeout(800);
  await page.screenshot({ path: 'scratch/live_sticky_styled.png' });
  console.log('Screenshot sticky guardado: scratch/live_sticky_styled.png');

  // Scroll a la seccion de paquetes
  console.log('3. Scrolleando a la sección de paquetes...');
  await page.evaluate(() => {
    const el = document.getElementById('seccion-paquetes');
    if (el) el.scrollIntoView({ behavior: 'instant', block: 'center' });
  });
  await page.waitForTimeout(800);
  await page.screenshot({ path: 'scratch/live_kits_styled.png' });
  console.log('Screenshot paquetes guardado: scratch/live_kits_styled.png');

  await browser.close();
  console.log('Verificación completa.');
})();

