const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  console.log('Navigating to editor preview URL...');
  await page.goto('https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio', { waitUntil: 'networkidle' });

  const result = await page.evaluate(() => {
    const body = document.body;
    const bodyClass = body.className;
    const bodyBg = window.getComputedStyle(body).backgroundImage || window.getComputedStyle(body).backgroundColor;

    const absSec = document.querySelector('.cs-absorption-section');
    let absStyles = null;
    if (absSec) {
      const computed = window.getComputedStyle(absSec);
      absStyles = {
        className: absSec.className,
        bgColor: computed.backgroundColor,
        color: computed.color,
        display: computed.display
      };
    }

    const titleEl = document.querySelector('.cs-absorption-section .cs-section-title');
    let titleStyles = null;
    if (titleEl) {
      const computed = window.getComputedStyle(titleEl);
      titleStyles = {
        color: computed.color,
        fontSize: computed.fontSize
      };
    }

    // Check stylesheets loaded
    const sheets = Array.from(document.styleSheets).map(s => s.href).filter(Boolean);

    return { bodyClass, bodyBg, absStyles, titleStyles, sheets };
  });

  console.log('Evaluation Result:', JSON.stringify(result, null, 2));

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/editor_preview_eval.png' });
  await browser.close();
})();

