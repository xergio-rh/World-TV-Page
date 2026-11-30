const { chromium } = require('playwright');
const fs = require('fs');

async function testMelena() {
  const browser = await chromium.launch({ headless: true });
  
  // 1. Desktop Test for /melena
  const pageDesktop = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Navigating to https://www.worldtv.com.co/melena ...');
  await pageDesktop.goto('https://www.worldtv.com.co/melena', { waitUntil: 'networkidle', timeout: 30000 });
  await pageDesktop.waitForTimeout(2000);

  // Check title & elements
  const title = await pageDesktop.title();
  console.log('Page Title:', title);

  const melenaActive = await pageDesktop.evaluate(() => {
    const el = document.getElementById('wtv-view-landing-melena');
    const isLandingClass = document.body.classList.contains('is-landing-melena');
    const headerDisplay = window.getComputedStyle(document.getElementById('headerWrapper') || document.body).display;
    return {
      hasActiveView: el ? el.classList.contains('active') : false,
      isLandingClass: isLandingClass,
      headerHidden: headerDisplay === 'none'
    };
  });
  console.log('Desktop Melena State:', JSON.stringify(melenaActive, null, 2));

  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_desktop_hero.png' });
  console.log('Desktop hero screenshot captured');

  // Scroll to pricing
  await pageDesktop.evaluate(() => {
    const el = document.getElementById('ofertas');
    if (el) el.scrollIntoView();
  });
  await pageDesktop.waitForTimeout(1000);
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_desktop_pricing.png' });

  // Scroll to checkout form
  await pageDesktop.evaluate(() => {
    const el = document.getElementById('checkout-form');
    if (el) el.scrollIntoView();
  });
  await pageDesktop.waitForTimeout(1000);
  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_desktop_checkout.png' });

  // 2. Mobile Test for /melena (iPhone 13 / 390x844)
  const pageMobile = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await pageMobile.goto('https://www.worldtv.com.co/melena', { waitUntil: 'networkidle', timeout: 30000 });
  await pageMobile.waitForTimeout(2000);

  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_mobile_hero.png' });

  // Scroll down to test sticky bar and WhatsApp placement
  await pageMobile.evaluate(() => window.scrollBy(0, 1000));
  await pageMobile.waitForTimeout(1000);
  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/melena_mobile_sticky_wa.png' });
  console.log('Mobile screenshots captured');

  // 3. Storefront Isolation Test for https://www.worldtv.com.co/
  const pageHome = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  console.log('Navigating to official store https://www.worldtv.com.co/ ...');
  await pageHome.goto('https://www.worldtv.com.co/', { waitUntil: 'networkidle', timeout: 30000 });
  await pageHome.waitForTimeout(2000);

  const homeIsolation = await pageHome.evaluate(() => {
    const melenaView = document.getElementById('wtv-view-landing-melena');
    const colasteelView = document.getElementById('wtv-view-landing-colasteel');
    const mainContent = document.getElementById('MainContent');
    const headerWrapper = document.getElementById('headerWrapper');
    return {
      melenaVisible: melenaView ? melenaView.classList.contains('active') : false,
      colasteelVisible: colasteelView ? colasteelView.classList.contains('active') : false,
      mainContentVisible: mainContent ? window.getComputedStyle(mainContent).display !== 'none' : false,
      headerVisible: headerWrapper ? window.getComputedStyle(headerWrapper).display !== 'none' : false
    };
  });
  console.log('Home Store Isolation State:', JSON.stringify(homeIsolation, null, 2));

  await pageHome.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/home_store_isolation_verified.png' });
  console.log('Home isolation screenshot captured');

  await browser.close();
}

testMelena().catch(err => {
  console.error('Test error:', err);
  process.exit(1);
});

