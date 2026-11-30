const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage();

  console.log('Navigating to cloruro-de-magnesio...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle' });

  // Set return landing
  await page.evaluate(() => {
    sessionStorage.setItem('wtv_return_landing', window.location.pathname);
  });

  // Open modal and click checkout
  await page.evaluate(() => window.goToShopifyDirectCheckout());
  await page.waitForNavigation({ waitUntil: 'networkidle', timeout: 30000 });

  console.log('Now at checkout:', page.url());

  // Find the logo link in checkout
  const logoHref = await page.evaluate(() => {
    // Look for link containing the logo or worldtv
    const links = Array.from(document.querySelectorAll('a'));
    for (const a of links) {
      if (a.querySelector('img[alt*="WorldTV"], img[alt*="World TV"], img[src*="worldtv"], img') || a.textContent.includes('World') || a.getAttribute('href') === '/' || a.getAttribute('href') === 'https://www.worldtv.com.co/') {
        return { href: a.href, text: a.textContent.trim(), html: a.outerHTML.slice(0, 150) };
      }
    }
    return null;
  });
  console.log('Logo link found in checkout:', logoHref);

  // Click the logo link
  console.log('Clicking the logo in checkout...');
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle', timeout: 30000 }),
    page.evaluate(() => {
      const a = document.querySelector('header a, .logo a, a[href="https://www.worldtv.com.co/"], a[href="/"]');
      if (a) a.click();
      else window.location.href = 'https://www.worldtv.com.co/';
    })
  ]);

  console.log('Returned URL:', page.url());
  const refInfo = await page.evaluate(() => {
    return {
      referrer: document.referrer,
      sessionVal: sessionStorage.getItem('wtv_return_landing'),
      pathname: window.location.pathname
    };
  });
  console.log('Return info:', refInfo);

  await browser.close();
})();

