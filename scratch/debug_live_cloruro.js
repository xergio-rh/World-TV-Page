const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });

  console.log('Visiting https://www.worldtv.com.co/cloruro-de-magnesio ...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });

  console.log('Current URL:', page.url());
  
  // Check what is visible: MainContent or wtv-view-colasteel
  const mainContentVisible = await page.locator('#MainContent').isVisible();
  const colasteelViewVisible = await page.locator('#wtv-view-colasteel').isVisible();
  console.log('MainContent visible:', mainContentVisible);
  console.log('#wtv-view-colasteel visible:', colasteelViewVisible);

  // Check if openColasteelModal is defined on window
  const hasModalFunc = await page.evaluate(() => typeof window.openColasteelModal);
  console.log('typeof window.openColasteelModal:', hasModalFunc);

  // Check if csStickyBar exists and if it is visible
  const stickyBarCount = await page.locator('.cs-sticky-bottom-bar, #csStickyBar').count();
  console.log('Sticky bar count in DOM:', stickyBarCount);

  // Scroll down to see if sticky bar appears
  await page.evaluate(() => window.scrollTo(0, 1000));
  await page.waitForTimeout(1000);
  const stickyBarVisible = await page.locator('.cs-sticky-bottom-bar, #csStickyBar').first().isVisible().catch(() => false);
  console.log('Sticky bar visible after scroll:', stickyBarVisible);

  // Check clicking hero cta
  const heroCta = page.locator('.cs-hero-cta, a:has-text("COMPRAR AHORA"), button:has-text("COMPRAR AHORA")').first();
  console.log('Hero CTA count:', await heroCta.count());
  if (await heroCta.count() > 0) {
    const onclickAttr = await heroCta.getAttribute('onclick');
    const hrefAttr = await heroCta.getAttribute('href');
    console.log('Hero CTA onclick:', onclickAttr, 'href:', hrefAttr);
    await heroCta.click();
    await page.waitForTimeout(1000);
    const modalActive = await page.locator('#csOrderModalOverlay').evaluate(el => el.classList.contains('active')).catch(e => e.message);
    console.log('Modal active after click:', modalActive);
  }

  await page.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/debug_live_cloruro.png' });
  await browser.close();
})();

