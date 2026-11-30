
const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.goto('https://www.worldtv.com.co/citrato-de-magnesio', { waitUntil: 'networkidle' });
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(500);

  const visibleElements = await page.evaluate(() => {
    const footer = document.querySelector('#wtv-view-citrato .wtv-unified-landing-footer');
    if (!footer) return 'NO FOOTER IN #wtv-view-citrato';
    const r = footer.getBoundingClientRect();
    return {
      top: r.top,
      bottom: r.bottom,
      height: r.height,
      windowHeight: window.innerHeight,
      scrollY: window.scrollY,
      maxScrollY: document.body.scrollHeight - window.innerHeight,
      inViewport: (r.top < window.innerHeight && r.bottom > 0)
    };
  });
  console.log('VISIBLE FOOTER CHECK:', visibleElements);
  await browser.close();
})();
