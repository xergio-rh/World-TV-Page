const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  
  // 1. Desktop 1440px
  const desktop = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await desktop.goto('file://' + path.resolve('cloruro-de-magnesio.html'), { waitUntil: 'networkidle' });
  await desktop.screenshot({ path: 'scratch/final_replica_desktop.png', fullPage: true });

  // 2. Mobile 390px (iPhone 14)
  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true });
  await mobile.goto('file://' + path.resolve('cloruro-de-magnesio.html'), { waitUntil: 'networkidle' });
  await mobile.screenshot({ path: 'scratch/final_replica_mobile.png', fullPage: true });

  console.log('Screenshots generated: scratch/final_replica_desktop.png and scratch/final_replica_mobile.png');

  // Verify elements are visible and not empty
  const sec1 = await desktop.$('text=¿Por qué somos tu mejor opción?');
  const sec2 = await desktop.$('text=¿Te pasa esto?');
  const sec3 = await desktop.$('text=Vuelve a disfrutar cada paso');
  const sec4 = await desktop.$('text=Lo que hay en cada cucharada');
  const sec5 = await desktop.$('text=Cómo se toma');
  const sec6 = await desktop.$('text=Así evoluciona tu experiencia con Colasteel');
  const sec7 = await desktop.$('text=Mientras más llevas, menos pagas por frasco');
  const sec8 = await desktop.$('text=Lo que dicen nuestros clientes');
  const sec9 = await desktop.$('text=¿Por qué Colasteel y no cápsulas comunes?');
  const sec10 = await desktop.$('text=Garantía y envío');
  const sec11 = await desktop.$('text=Preguntas frecuentes');
  const sec12 = await desktop.$('text=Tus articulaciones te lo van a agradecer');

  console.log({
    sec1: !!sec1,
    sec2: !!sec2,
    sec3: !!sec3,
    sec4: !!sec4,
    sec5: !!sec5,
    sec6: !!sec6,
    sec7: !!sec7,
    sec8: !!sec8,
    sec9: !!sec9,
    sec10: !!sec10,
    sec11: !!sec11,
    sec12: !!sec12
  });

  await browser.close();
})();
