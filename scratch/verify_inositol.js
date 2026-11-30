const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

async function main() {
  const browser = await chromium.launch({ headless: true });
  
  // 1. Mobile iPhone 14 Pro Max (430x932)
  console.log('Testing Mobile iPhone 14 Pro Max...');
  const ctxMobile430 = await browser.newContext({
    viewport: { width: 430, height: 932 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const page430 = await ctxMobile430.newPage();
  await page430.goto('https://www.worldtv.com.co/inositol', { waitUntil: 'networkidle', timeout: 30000 });
  await page430.waitForTimeout(2000);
  
  // Mobile Above The Fold
  await page430.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/inositol_mobile_above_the_fold_430.png',
    clip: { x: 0, y: 0, width: 430, height: 932 }
  });

  // Test Modal Opening on Mobile
  console.log('Testing Modal Click on Mobile...');
  const btnCta = await page430.$('.ino-btn-cta-master, .ino-nav-cta-btn, [onclick*="openInositolModal"]');
  if (btnCta) {
    await btnCta.click();
    await page430.waitForTimeout(1000);
    await page430.screenshot({
      path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/inositol_modal_open.png',
      clip: { x: 0, y: 0, width: 430, height: 932 }
    });
  }

  // 2. Desktop (1440x900)
  console.log('Testing Desktop View...');
  const ctxDesktop = await browser.newContext({
    viewport: { width: 1440, height: 900 }
  });
  const pageDesk = await ctxDesktop.newPage();
  await pageDesk.goto('https://www.worldtv.com.co/inositol', { waitUntil: 'networkidle', timeout: 30000 });
  await pageDesk.waitForTimeout(2000);
  
  await pageDesk.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/inositol_desktop_hero.png',
    clip: { x: 0, y: 0, width: 1440, height: 900 }
  });

  // Desktop Bundles Section
  console.log('Testing Bundles Section...');
  await pageDesk.evaluate(() => {
    const el = document.getElementById('ofertas');
    if (el) el.scrollIntoView();
  });
  await pageDesk.waitForTimeout(1500);
  await pageDesk.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/inositol_bundles_section.png',
    clip: { x: 0, y: 0, width: 1440, height: 900 }
  });

  // 3. Isolation Check: Verify official product page
  console.log('Testing Official Product URL Isolation...');
  const pageOfficial = await ctxDesktop.newPage();
  await pageOfficial.goto('https://www.worldtv.com.co/products/inositol-en-polvo-con-biotina-acido-folico-y-vitamina-b12', { waitUntil: 'networkidle', timeout: 30000 });
  await pageOfficial.waitForTimeout(2000);
  await pageOfficial.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verify_official_inositol_product.png',
    clip: { x: 0, y: 0, width: 1440, height: 900 }
  });

  console.log('All Inositol verifications completed successfully!');
  await browser.close();
}

main().catch(err => {
  console.error('Error running verification:', err);
  process.exit(1);
});
