const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // Desktop
  const pageDesktop = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Navigating to https://www.worldtv.com.co/colasteel (Desktop)...');
  await pageDesktop.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 30000 });
  await pageDesktop.waitForTimeout(2500);
  
  // Take above-the-fold hero screenshot
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_restored_desktop_hero.png', fullPage: false });
  
  // Scroll to bundles and take screenshot
  await pageDesktop.evaluate(() => {
    const el = document.getElementById('ofertas');
    if (el) el.scrollIntoView();
  });
  await pageDesktop.waitForTimeout(1000);
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_restored_desktop_pricing.png', fullPage: false });
  
  // Take full desktop page screenshot
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_restored_desktop_full.png', fullPage: true });

  // Mobile
  const pageMobile = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  console.log('Navigating to https://www.worldtv.com.co/colasteel (Mobile)...');
  await pageMobile.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle', timeout: 30000 });
  await pageMobile.waitForTimeout(2500);
  
  // Mobile hero screenshot
  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_restored_mobile_hero.png', fullPage: false });
  
  // Mobile pricing screenshot
  await pageMobile.evaluate(() => {
    const el = document.getElementById('ofertas');
    if (el) el.scrollIntoView();
  });
  await pageMobile.waitForTimeout(1000);
  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_restored_mobile_pricing.png', fullPage: false });

  // Full mobile screenshot
  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/colasteel_restored_mobile_full.png', fullPage: true });

  // Check state
  const state = await pageDesktop.evaluate(() => {
    return {
      currentUrl: window.location.href,
      bodyClass: document.body.className,
      activeView: document.querySelector('.wtv-spa-view.active') ? document.querySelector('.wtv-spa-view.active').id : 'none',
      heroHeadline: document.querySelector('.cs-hero-headline') ? document.querySelector('.cs-hero-headline').innerText : 'missing',
      navCta: document.querySelector('.cs-nav-cta-btn') ? document.querySelector('.cs-nav-cta-btn').innerText : 'missing',
      ctaBtnText: document.querySelector('.cs-btn-cta-master') ? document.querySelector('.cs-btn-cta-master').innerText : 'missing'
    };
  });
  console.log('State:', JSON.stringify(state, null, 2));

  await browser.close();
})();
