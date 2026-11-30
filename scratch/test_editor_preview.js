const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  console.log('Navigating to editor preview URL: https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio...');
  await page.goto('https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 30000 });

  const info = await page.evaluate(() => {
    const main = document.getElementById('MainContent');
    const hero = document.querySelector('.cs-hero-section, #shopify-section-cs_hero, [id*="cs_hero"]');
    const sections = Array.from(document.querySelectorAll('[id*="shopify-section-"]')).map(s => s.id);
    return {
      title: document.title,
      mainDisplay: main ? window.getComputedStyle(main).display : 'none',
      mainVisibility: main ? window.getComputedStyle(main).visibility : 'none',
      hasHero: !!hero,
      sections: sections
    };
  });
  console.log('Page info:', JSON.stringify(info, null, 2));

  const shotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/editor_preview_restored.png';
  await page.screenshot({ path: shotPath, fullPage: false });
  console.log('Screenshot saved to:', shotPath);

  await browser.close();
})();

