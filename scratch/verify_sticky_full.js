const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  
  // 1. Test Mobile Viewport
  console.log('Testing Mobile Sticky Bar on https://www.worldtv.com.co/cloruro-de-magnesio...');
  const pageMobile = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await pageMobile.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });
  
  // Initially at top: sticky bar should not be visible
  let isVisInitial = await pageMobile.$eval('.cs-sticky-bottom-bar', el => el.classList.contains('is-visible')).catch(() => false);
  console.log('Mobile - Sticky visible at top (scrollY = 0):', isVisInitial);

  // Scroll down 600px: sticky bar should become visible
  await pageMobile.evaluate(() => window.scrollTo(0, 600));
  await pageMobile.waitForTimeout(500);
  let isVisScrolled = await pageMobile.$eval('.cs-sticky-bottom-bar', el => el.classList.contains('is-visible')).catch(() => false);
  console.log('Mobile - Sticky visible after scroll (scrollY = 600):', isVisScrolled);

  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_sticky_mobile_scroll.png' });

  // Click on "COMPRAR AHORA" button in the sticky bar
  console.log('Clicking COMPRAR AHORA on sticky bar...');
  await pageMobile.click('.cs-sticky-btn');
  await pageMobile.waitForTimeout(500);

  const modalActive = await pageMobile.$eval('#csOrderModalOverlay', el => el.classList.contains('active')).catch(() => false);
  console.log('Modal opened successfully:', modalActive);

  await pageMobile.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_modal_from_sticky.png' });

  // 2. Test Desktop Viewport
  console.log('Testing Desktop Sticky Bar...');
  const pageDesktop = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await pageDesktop.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });
  await pageDesktop.evaluate(() => window.scrollTo(0, 700));
  await pageDesktop.waitForTimeout(500);

  const desktopStickyVis = await pageDesktop.$eval('.cs-sticky-bottom-bar', el => el.classList.contains('is-visible')).catch(() => false);
  console.log('Desktop - Sticky visible after scroll:', desktopStickyVis);

  await pageDesktop.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_sticky_desktop_scroll.png' });

  await browser.close();
  console.log('All sticky bar tests completed successfully!');
})();

