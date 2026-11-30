const { chromium } = require('playwright');
const path = require('path');

async function testMelena() {
  const browser = await chromium.launch({ headless: true });
  
  // 1. Mobile Above the Fold Test (iPhone 14 Pro Max 430x932)
  console.log('Testing Mobile iPhone 14 Pro Max...');
  const mobileContext = await browser.newContext({
    viewport: { width: 430, height: 932 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const mobilePage = await mobileContext.newPage();
  await mobilePage.goto('https://www.worldtv.com.co/melena', { waitUntil: 'networkidle', timeout: 30000 });
  
  await mobilePage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_mobile_above_the_fold_430.png',
    fullPage: false
  });
  console.log('Saved melena_mobile_above_the_fold_430.png');

  // Also standard iPhone (390x844)
  const mobileStd = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const mobileStdPage = await mobileStd.newPage();
  await mobileStdPage.goto('https://www.worldtv.com.co/melena', { waitUntil: 'networkidle', timeout: 30000 });
  await mobileStdPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_mobile_above_the_fold_390.png',
    fullPage: false
  });
  console.log('Saved melena_mobile_above_the_fold_390.png');

  // Full page mobile
  await mobilePage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_mobile_full.png',
    fullPage: true
  });
  console.log('Saved melena_mobile_full.png');

  // Test Modal Click on Mobile
  console.log('Testing Modal Click...');
  const ctaBtn = await mobilePage.$('.ml-btn-cta-master');
  if (ctaBtn) {
    await ctaBtn.click();
    await mobilePage.waitForTimeout(600);
    await mobilePage.screenshot({
      path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_modal_open.png',
      fullPage: false
    });
    console.log('Saved melena_modal_open.png');
  }

  // 2. Desktop Full Page Test (1440x900)
  console.log('Testing Desktop...');
  const desktopContext = await browser.newContext({
    viewport: { width: 1440, height: 900 }
  });
  const desktopPage = await desktopContext.newPage();
  await desktopPage.goto('https://www.worldtv.com.co/melena', { waitUntil: 'networkidle', timeout: 30000 });
  await desktopPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_desktop_hero.png',
    fullPage: false
  });
  await desktopPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_desktop_full.png',
    fullPage: true
  });
  console.log('Saved melena_desktop_full.png');

  // 3. Verify Colasteel isolation
  console.log('Verifying Colasteel...');
  const csPage = await desktopContext.newPage();
  await csPage.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 30000 });
  await csPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verify_colasteel_still_perfect.png',
    fullPage: false
  });
  console.log('Saved verify_colasteel_still_perfect.png');

  await browser.close();
  console.log('Verification Complete!');
}

testMelena().catch(err => {
  console.error('Error during verification:', err);
  process.exit(1);
});

