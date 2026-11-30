const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.goto('https://www.worldtv.com.co/citrato-de-magnesio', { waitUntil: 'networkidle' });

  const rule = await page.evaluate(() => {
    const el = document.querySelector('#wtv-view-citrato .wtv-unified-landing-footer');
    if (!el) return 'Element not found';
    
    // Find all stylesheet rules matching this element
    const matching = [];
    for (const sheet of document.styleSheets) {
      try {
        for (const r of sheet.cssRules) {
          if (r.selectorText && el.matches(r.selectorText)) {
            matching.push({
              href: sheet.href,
              selector: r.selectorText,
              cssText: r.cssText
            });
          }
        }
      } catch (e) {}
    }
    return matching;
  });

  console.log('MATCHING RULES:', JSON.stringify(rule, null, 2));
  await browser.close();
})();

