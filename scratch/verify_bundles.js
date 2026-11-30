const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto('https://www.worldtv.com.co/resveratrol', { waitUntil: 'networkidle' });

  const pricingSection = await page.$('.res-pricing-section');
  if (pricingSection) {
    await pricingSection.scrollIntoViewIfNeeded();
    await page.waitForTimeout(1000);
    await pricingSection.screenshot({
      path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verify_resveratrol_bundles_transparent.png'
    });
    console.log('Saved verify_resveratrol_bundles_transparent.png');
  } else {
    console.log('Pricing section not found!');
  }
  await browser.close();
})();

