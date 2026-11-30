const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });

  console.log('Testing Cannabix Switcher...');
  await page.goto('https://www.worldtv.com.co/cannabix', { waitUntil: 'networkidle' });

  const initial = await page.evaluate(() => {
    return {
      heroPrice: document.querySelector('#cnxHeroPrice') ? document.querySelector('#cnxHeroPrice').innerText : null,
      stickyPrice: document.querySelector('#cnxStickyPrice') ? document.querySelector('#cnxStickyPrice').innerText : null,
      heroImg: document.querySelector('#cnxHeroImg') ? document.querySelector('#cnxHeroImg').src : null
    };
  });
  console.log('Initial Cannabix:', initial);

  // Click 3 units button
  await page.evaluate(() => {
    const buttons = Array.from(document.querySelectorAll('.cnx-switcher-btn'));
    const btn3 = buttons.find(b => b.innerText.includes('3 Unidades'));
    if (btn3) btn3.click();
  });
  await page.waitForTimeout(400);

  const after3 = await page.evaluate(() => {
    return {
      heroPrice: document.querySelector('#cnxHeroPrice') ? document.querySelector('#cnxHeroPrice').innerText : null,
      stickyPrice: document.querySelector('#cnxStickyPrice') ? document.querySelector('#cnxStickyPrice').innerText : null,
      heroImg: document.querySelector('#cnxHeroImg') ? document.querySelector('#cnxHeroImg').src : null
    };
  });
  console.log('After Clicking 3 Units:', after3);

  // Click 1 unit button
  await page.evaluate(() => {
    const buttons = Array.from(document.querySelectorAll('.cnx-switcher-btn'));
    const btn1 = buttons.find(b => b.innerText.includes('1 Unidad'));
    if (btn1) btn1.click();
  });
  await page.waitForTimeout(400);

  const after1 = await page.evaluate(() => {
    return {
      heroPrice: document.querySelector('#cnxHeroPrice') ? document.querySelector('#cnxHeroPrice').innerText : null,
      stickyPrice: document.querySelector('#cnxStickyPrice') ? document.querySelector('#cnxStickyPrice').innerText : null,
      heroImg: document.querySelector('#cnxHeroImg') ? document.querySelector('#cnxHeroImg').src : null
    };
  });
  console.log('After Clicking 1 Unit:', after1);

  await browser.close();
  console.log('\nTEST COMPLETED SUCCESSFULLY!');
})();
