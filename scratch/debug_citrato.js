const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  
  await page.goto('https://www.worldtv.com.co/citrato-de-magnesio', { waitUntil: 'networkidle' });

  const info = await page.evaluate(() => {
    const active = document.querySelector('.wtv-spa-view.active');
    const footerInsideActive = active ? active.querySelector('.wtv-unified-landing-footer') : null;
    const allFooters = document.querySelectorAll('.wtv-unified-landing-footer');
    return {
      activeId: active ? active.id : null,
      hasFooterInsideActive: !!footerInsideActive,
      totalFootersInDOM: allFooters.length,
      lastTags: active ? Array.from(active.children).slice(-4).map(el => el.tagName + '.' + el.className) : []
    };
  });

  console.log('ACTIVE VIEW CITRATO INFO:', JSON.stringify(info, null, 2));

  // Also check inositol, colageno-marino, amalaki
  for (const slug of ['inositol', 'colageno-marino', 'amalaki', 'serum']) {
    await page.goto('https://www.worldtv.com.co/' + slug, { waitUntil: 'networkidle' });
    const res = await page.evaluate(() => {
      const active = document.querySelector('.wtv-spa-view.active');
      const footerInsideActive = active ? active.querySelector('.wtv-unified-landing-footer') : null;
      return {
        activeId: active ? active.id : null,
        hasFooterInsideActive: !!footerInsideActive,
        lastTags: active ? Array.from(active.children).slice(-4).map(el => el.tagName + '.' + el.className) : []
      };
    });
    console.log(slug.toUpperCase() + ':', JSON.stringify(res, null, 2));
  }

  await browser.close();
})();
