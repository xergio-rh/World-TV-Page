const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // Desktop
  const pageDesktop = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Navigating to https://www.worldtv.com.co/colasteel (Desktop)...');
  await pageDesktop.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 30000 });
  await pageDesktop.waitForTimeout(2000);
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_broken_desktop.png', fullPage: false });
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_broken_desktop_full.png', fullPage: true });

  // Mobile
  const pageMobile = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  console.log('Navigating to https://www.worldtv.com.co/colasteel (Mobile)...');
  await pageMobile.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 30000 });
  await pageMobile.waitForTimeout(2000);
  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_broken_mobile.png', fullPage: false });
  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_broken_mobile_full.png', fullPage: true });

  // Evaluate URL and state
  const state = await pageDesktop.evaluate(() => {
    return {
      currentUrl: window.location.href,
      bodyClass: document.body.className,
      mainDisplay: window.getComputedStyle(document.getElementById('MainContent') || document.body).display,
      headerDisplay: window.getComputedStyle(document.getElementById('headerWrapper') || document.body).display,
      viewsCount: document.querySelectorAll('.wtv-spa-view').length,
      activeView: document.querySelector('.wtv-spa-view.active') ? document.querySelector('.wtv-spa-view.active').id : 'none'
    };
  });
  console.log('Current State:', JSON.stringify(state, null, 2));

  await browser.close();
})();

