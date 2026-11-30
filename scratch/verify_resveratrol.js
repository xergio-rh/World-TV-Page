const { chromium } = require('playwright');

async function testResveratrol() {
  const browser = await chromium.launch({ headless: true });
  
  // 1. Mobile Above the Fold Test (iPhone 14 Pro Max 430x932)
  console.log('Testing Mobile iPhone 14 Pro Max (Resveratrol)...');
  const mobileContext = await browser.newContext({
    viewport: { width: 430, height: 932 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const mobilePage = await mobileContext.newPage();
  await mobilePage.goto('https://www.worldtv.com.co/resveratrol', { waitUntil: 'networkidle', timeout: 35000 });
  
  await mobilePage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/resveratrol_mobile_above_the_fold_430.png',
    fullPage: false
  });
  console.log('Saved resveratrol_mobile_above_the_fold_430.png');

  // Standard iPhone (390x844)
  const mobileStd = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const mobileStdPage = await mobileStd.newPage();
  await mobileStdPage.goto('https://www.worldtv.com.co/resveratrol', { waitUntil: 'networkidle', timeout: 35000 });
  await mobileStdPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/resveratrol_mobile_above_the_fold_390.png',
    fullPage: false
  });
  console.log('Saved resveratrol_mobile_above_the_fold_390.png');

  // Full page mobile
  await mobilePage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/resveratrol_mobile_full.png',
    fullPage: true
  });
  console.log('Saved resveratrol_mobile_full.png');

  // Test Modal Click on Mobile
  console.log('Testing Modal Click on Resveratrol...');
  const ctaBtn = await mobilePage.$('.res-btn-cta-master');
  if (ctaBtn) {
    await ctaBtn.click();
    await mobilePage.waitForTimeout(600);
    await mobilePage.screenshot({
      path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/resveratrol_modal_open.png',
      fullPage: false
    });
    console.log('Saved resveratrol_modal_open.png');
  }

  // 2. Desktop Full Page Test (1440x900)
  console.log('Testing Desktop (Resveratrol)...');
  const desktopContext = await browser.newContext({
    viewport: { width: 1440, height: 900 }
  });
  const desktopPage = await desktopContext.newPage();
  await desktopPage.goto('https://www.worldtv.com.co/resveratrol', { waitUntil: 'networkidle', timeout: 35000 });
  await desktopPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/resveratrol_desktop_hero.png',
    fullPage: false
  });
  await desktopPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/resveratrol_desktop_full.png',
    fullPage: true
  });
  console.log('Saved resveratrol_desktop_full.png');

  // 3. Verify Colasteel isolation
  console.log('Verifying Colasteel remains intact...');
  const csPage = await desktopContext.newPage();
  await csPage.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 35000 });
  await csPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verify_colasteel_after_res.png',
    fullPage: false
  });
  console.log('Saved verify_colasteel_after_res.png');

  // 4. Verify Melena isolation
  console.log('Verifying Melena remains intact...');
  const mlPage = await desktopContext.newPage();
  await mlPage.goto('https://www.worldtv.com.co/melena', { waitUntil: 'networkidle', timeout: 35000 });
  await mlPage.screenshot({
    path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/verify_melena_after_res.png',
    fullPage: false
  });
  console.log('Saved verify_melena_after_res.png');

  await browser.close();
  console.log('Verification Complete!');
}

testResveratrol().catch(err => {
  console.error('Error during verification:', err);
  process.exit(1);
});

