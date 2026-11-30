const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await context.newPage();

  console.log('1. Cargando https://worldtv.com.co/cloruro-de-magnesio ...');
  await page.goto('https://worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 35000 });

  // Verificar fuentes en la página
  const fontCheck = await page.evaluate(() => {
    const title = document.querySelector('#seccion-paquetes h2');
    const btn1 = document.querySelector('#seccion-paquetes button');
    const sticky = document.querySelector('#csStickyBar');
    return {
      titleFont: title ? window.getComputedStyle(title).fontFamily : 'not found',
      btnFont: btn1 ? window.getComputedStyle(btn1).fontFamily : 'not found',
      stickyFont: sticky ? window.getComputedStyle(sticky).fontFamily : 'not found'
    };
  });
  console.log('Fuentes verificadas:', fontCheck);

  // Scroll hacia la sección de paquetes y capturar screenshot
  console.log('2. Scrolleando a sección de paquetes...');
  await page.evaluate(() => {
    const el = document.getElementById('seccion-paquetes');
    if (el) el.scrollIntoView();
  });
  await page.waitForTimeout(1000);
  await page.screenshot({ path: 'scratch/live_packages_fixed.png' });
  console.log('Screenshot guardado: scratch/live_packages_fixed.png');

  // Abrir modal y capturar screenshot para verificar opacidad 100%
  console.log('3. Abriendo modal...');
  await page.evaluate(() => window.openOrderModal(2));
  await page.waitForTimeout(500);
  await page.screenshot({ path: 'scratch/live_modal_fixed.png' });
  console.log('Screenshot guardado: scratch/live_modal_fixed.png');

  // Verificar flujo hacia checkout y retorno de logo
  console.log('4. Probando redirección a checkout...');
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle', timeout: 35000 }),
    page.evaluate(() => window.goToOfficialCheckout())
  ]);
  console.log('Llegó a Checkout URL:', page.url());

  // Simular click en el logo de World TV o navegar a la raíz '/'
  console.log('5. Simulando click en logo hacia / ...');
  await page.goto('https://worldtv.com.co/', { waitUntil: 'networkidle', timeout: 35000 });
  console.log('URL final tras click en logo:', page.url());

  const redirectedCorrectly = page.url().includes('/cloruro-de-magnesio');
  console.log('¿Redirigió correctamente a la landing page?:', redirectedCorrectly ? 'SI (EXITO)' : 'NO (FALLO)');

  await browser.close();
})();

