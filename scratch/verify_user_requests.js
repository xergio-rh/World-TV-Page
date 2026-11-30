const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

const pages = [
  { name: 'Colasteel', url: 'https://www.worldtv.com.co/colasteel' },
  { name: 'Melena de León', url: 'https://www.worldtv.com.co/melena' },
  { name: 'Resveratrol', url: 'https://www.worldtv.com.co/resveratrol' },
  { name: 'Inositol', url: 'https://www.worldtv.com.co/inositol' },
  { name: 'Amalaki', url: 'https://www.worldtv.com.co/amalaki' },
  { name: 'Colágeno Marino', url: 'https://www.worldtv.com.co/colageno-marino' },
  { name: 'Citrato de Magnesio', url: 'https://www.worldtv.com.co/citrato-de-magnesio' },
  { name: 'Sérum Facial', url: 'https://www.worldtv.com.co/serum' },
  { name: 'Cannabix', url: 'https://www.worldtv.com.co/cannabix' }
];

(async () => {
  const browser = await chromium.launch({ headless: true });

  console.log('--- 1. VERIFYING UNIFIED FOOTER ACROSS ALL 9 PAGES ---');
  for (const p of pages) {
    const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await page.goto(p.url, { waitUntil: 'networkidle', timeout: 30000 });

    const footerInfo = await page.evaluate(() => {
      const footer = document.querySelector('.wtv-unified-landing-footer');
      if (!footer) return { exists: false };
      const text = footer.innerText;
      return {
        exists: true,
        hasLogo: !!footer.querySelector('img[src*="logo-white-text"]'),
        hasStoreDesc: text.includes('World TV Colombia') && text.includes('Especialistas en suplementación natural'),
        hasBadges: text.includes('PAGOS 100% CONTRAENTREGA') || text.includes('COMPRA PROTEGIDA SSL'),
        hasCopyright: text.includes('Todos los derechos reservados'),
        paddingBottom: window.getComputedStyle(footer).paddingBottom
      };
    });

    console.log(p.name + ' Footer:', footerInfo);
    await page.close();
  }

  // 2. Capture mobile Serum Hero & Credentials
  console.log('\n--- 2. VERIFYING SERUM MOBILE LAYOUT ---');
  const pageSerum = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await pageSerum.goto('https://www.worldtv.com.co/serum', { waitUntil: 'networkidle' });
  await pageSerum.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/serum_mobile_hero_and_cards.png',
    clip: { x: 0, y: 0, width: 390, height: 900 }
  });
  console.log('Saved: serum_mobile_hero_and_cards.png');
  await pageSerum.close();

  // 3. Capture Cannabix Benefits & Relief Section
  console.log('\n--- 3. VERIFYING CANNABIX RELIEF BENEFITS ---');
  const pageCnx = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await pageCnx.goto('https://www.worldtv.com.co/cannabix', { waitUntil: 'networkidle' });
  
  // Scroll to benefits
  await pageCnx.evaluate(() => {
    const el = document.querySelector('.cnx-problem-grid');
    if (el) el.scrollIntoView();
  });
  await pageCnx.waitForTimeout(500);

  const cnxInfo = await pageCnx.evaluate(() => {
    const badge = document.querySelector('.cnx-section-badge');
    const cards = Array.from(document.querySelectorAll('.cnx-problem-card'));
    return {
      badgeText: badge ? badge.innerText : null,
      cardTitles: cards.map(c => c.querySelector('h3') ? c.querySelector('h3').innerText : null),
      hasRedBorder: cards.some(c => window.getComputedStyle(c).borderColor.includes('239, 68, 68'))
    };
  });
  console.log('Cannabix Benefits Check:', cnxInfo);

  await pageCnx.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cannabix_mobile_green_benefits.png',
    clip: { x: 0, y: 350, width: 390, height: 850 }
  });
  console.log('Saved: cannabix_mobile_green_benefits.png');
  await pageCnx.close();

  await browser.close();
  console.log('\nALL CHECKS FINISHED!');
})();

