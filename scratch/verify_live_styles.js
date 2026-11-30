const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  console.log('Navigating to live view URL...');
  const res = await page.goto('https://worldtvcolombia.myshopify.com/pages/calidad-de-nuestros-productos?view=cloruro-de-magnesio', { waitUntil: 'networkidle' });
  console.log('Status:', res.status());

  await page.waitForTimeout(1500);

  const data = await page.evaluate(() => {
    const getStyles = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const cs = window.getComputedStyle(el);
      return {
        bg: cs.backgroundColor,
        color: cs.color,
        border: cs.border,
        boxShadow: cs.boxShadow
      };
    };

    return {
      bodyBg: window.getComputedStyle(document.body).backgroundColor,
      mainContentBg: document.querySelector('#MainContent') ? window.getComputedStyle(document.querySelector('#MainContent')).backgroundColor : null,
      absorptionSection: getStyles('.cs-absorption-section'),
      absorptionTitle: getStyles('.cs-absorption-section .cs-section-title'),
      absorptionCard: getStyles('.cs-card-mechanism'),
      comparisonSection: getStyles('.cs-comparison-section'),
      comparisonBoxBad: getStyles('.cs-compare-box.bad'),
      comparisonBoxGood: getStyles('.cs-compare-box.good'),
      ingredientsSection: getStyles('.cs-ingredients-section'),
      tableSection: getStyles('.cs-table-section'),
      tableCell: getStyles('.cs-compare-table td')
    };
  });

  console.log('Computed styles:\n', JSON.stringify(data, null, 2));

  // Take screenshots of sections
  const absEl = await page.$('.cs-absorption-section');
  if (absEl) {
    await absEl.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verified_absorption_white.png' });
  }

  const compEl = await page.$('.cs-comparison-section');
  if (compEl) {
    await compEl.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verified_comparison_light.png' });
  }

  const tableEl = await page.$('.cs-table-section');
  if (tableEl) {
    await tableEl.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verified_table_white.png' });
  }

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verified_full_page.png', fullPage: true });

  await browser.close();
  console.log('DONE!');
})();

