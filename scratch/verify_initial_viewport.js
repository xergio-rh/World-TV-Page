const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  console.log('Navigating to https://www.worldtv.com.co/cloruro-de-magnesio...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 35000 });
  await page.waitForTimeout(2000);

  // Take screenshot of viewport on initial load (not fullPage)
  await page.screenshot({ path: 'scratch/viewport_initial_load.png' });

  // Check headline text
  const h1Text = await page.evaluate(() => {
    const el = document.querySelector('section[data-testid="hero"]');
    return el ? el.innerText.slice(0, 300) : '';
  });
  console.log('Hero text preview:\n', h1Text);

  // Check if header is visible
  const headerVisible = await page.evaluate(() => {
    const h = document.querySelector('header');
    if (!h) return false;
    const rect = h.getBoundingClientRect();
    return rect.top >= 0 && rect.height > 0 && window.getComputedStyle(h).visibility !== 'hidden';
  });
  console.log('Header is visible on load:', headerVisible);

  // Check if sticky bar is hidden on initial load
  const stickyBarHidden = await page.evaluate(() => {
    const bar = document.getElementById('csStickyBar');
    if (!bar) return false;
    const rect = bar.getBoundingClientRect();
    // It should be translated out of the viewport
    return rect.top >= window.innerHeight || bar.classList.contains('translate-y-full');
  });
  console.log('Sticky bar is hidden on initial load:', stickyBarHidden);

  // Check if whatsapp float button is hidden
  const waHidden = await page.evaluate(() => {
    const wa = document.querySelector('.wtv-whatsapp-float');
    if (!wa) return true;
    return window.getComputedStyle(wa).display === 'none';
  });
  console.log('WhatsApp float button is hidden:', waHidden);

  await browser.close();
  console.log('Done!');
})();
