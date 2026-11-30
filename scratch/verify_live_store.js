const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  
  // Desktop
  const desktop = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Loading live page: https://www.worldtv.com.co/cloruro-de-magnesio');
  await desktop.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 30000 });
  await desktop.waitForTimeout(2000);

  await desktop.screenshot({ path: 'scratch/live_colasteel_desktop_full.png', fullPage: true });

  // Mobile
  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true });
  await mobile.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 30000 });
  await mobile.waitForTimeout(2000);

  await mobile.screenshot({ path: 'scratch/live_colasteel_mobile_full.png', fullPage: true });

  console.log('Live screenshots saved successfully!');

  // Check section elements on live page
  const titles = [
    '¿Por qué somos tu mejor opción?',
    '¿Te pasa esto?',
    'Vuelve a disfrutar cada paso',
    'Lo que hay en cada cucharada',
    'Cómo se toma',
    'Así evoluciona tu experiencia con Colasteel',
    'Mientras más llevas, menos pagas por frasco',
    'Lo que dicen nuestros clientes',
    '¿Por qué Colasteel y no cápsulas comunes?',
    'Garantía y envío',
    'Preguntas frecuentes',
    'Tus articulaciones te lo van a agradecer'
  ];

  for (const t of titles) {
    const el = await desktop.$(`text=${t}`);
    console.log(`Live Title "${t}": ${!!el ? 'VISIBLE ✅' : 'MISSING ❌'}`);
  }

  await browser.close();
})();
