const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.goto('https://www.worldtv.com.co/citrato-de-magnesio', { waitUntil: 'networkidle' });

  const result = await page.evaluate(() => {
    const el = document.querySelector('#wtv-view-citrato .wtv-unified-landing-footer');
    if (!el) return { found: false };
    const cs = window.getComputedStyle(el);
    return {
      found: true,
      display: cs.display,
      visibility: cs.visibility,
      opacity: cs.opacity,
      height: cs.height,
      padding: cs.padding,
      offsetParent: el.offsetParent ? el.offsetParent.tagName + '.' + el.offsetParent.className : null,
      parentStyle: {
        display: window.getComputedStyle(el.parentElement).display,
        height: window.getComputedStyle(el.parentElement).height
      },
      html: el.outerHTML
    };
  });

  console.log('CITRATO FOOTER COMPUTED STYLE:', JSON.stringify(result, null, 2));
  await browser.close();
})();

