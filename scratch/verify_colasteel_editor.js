const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await context.newPage();

  console.log('Testing Colasteel template page...');
  // Check preview of page template
  const res = await page.goto('https://worldtvcolombia.myshopify.com/?view=colasteel&preview_theme_id=189125656750', { waitUntil: 'networkidle', timeout: 30000 });
  console.log('Response status:', res.status());

  await page.waitForTimeout(2000);

  const data = await page.evaluate(() => {
    const sections = Array.from(document.querySelectorAll('.shopify-section, [class*="section-cs-"], section[class*="cs-"]')).map(s => {
      return {
        id: s.id,
        className: s.className,
        tagName: s.tagName
      };
    });

    const mainContent = document.getElementById('MainContent');
    const mainDisplay = mainContent ? window.getComputedStyle(mainContent).display : 'null';

    return {
      mainDisplay,
      sectionsCount: sections.length,
      sampleSections: sections.slice(0, 10)
    };
  });

  console.log('Page Evaluation Result:\n', JSON.stringify(data, null, 2));

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_template_live_verified.png' });
  console.log('Screenshot saved to colasteel_template_live_verified.png');

  await browser.close();
})();

