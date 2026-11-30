const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  const filePath = 'file://' + path.resolve('cloruro-de-magnesio.html');
  await page.goto(filePath, { waitUntil: 'networkidle' });

  // Full page screenshot
  await page.screenshot({ path: 'scratch/local_replica_full.png', fullPage: true });

  // Capture individual sections
  const sections = await page.$$('section');
  console.log(`Found ${sections.length} sections`);

  for (let i = 0; i < Math.min(sections.length, 12); i++) {
    const sec = sections[i];
    const box = await sec.boundingBox();
    if (box && box.height > 20) {
      await sec.screenshot({ path: `scratch/local_sec_${i}.png` });
      console.log(`Section ${i}: height ${box.height}px`);
    }
  }

  await browser.close();
  console.log('Screenshots captured successfully!');
})();
