const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const context = await browser.newContext({
    viewport: { width: 1280, height: 800 }
  });
  const page = await context.newPage();

  console.log('Navigating to https://www.worldtv.com.co/cloruro-de-magnesio...');
  await page.goto('https://www.worldtv.com.co/cloruro-de-magnesio', { waitUntil: 'networkidle', timeout: 30000 });

  // Scroll down so sticky bar is active
  await page.evaluate(() => window.scrollTo(0, 800));
  await page.waitForTimeout(1000);

  // Click Comprar Ahora on the sticky bar
  console.log('Clicking COMPRAR AHORA on sticky bar...');
  const stickyBtn = await page.$('#csStickyBar button, .cs-sticky-bottom-bar button');
  if (stickyBtn) {
    await stickyBtn.click();
  } else {
    // Fallback: click openColasteelModal directly or hero button
    await page.evaluate(() => window.openColasteelModal('46782984323246', 101031, '1 Frasco (Prueba 20 días)'));
  }

  await page.waitForTimeout(800);

  // Verify modal visibility
  const modalVisible = await page.evaluate(() => {
    const overlay = document.getElementById('csOrderModalOverlay');
    return overlay && overlay.classList.contains('active');
  });
  console.log('Modal visible:', modalVisible);

  // Check form inputs are NOT present
  const hasInputs = await page.evaluate(() => {
    const nombre = document.getElementById('csNombre');
    const dir = document.getElementById('csDireccion');
    const form = document.getElementById('csOrderForm');
    return { hasNombre: !!nombre, hasDir: !!dir, hasForm: !!form };
  });
  console.log('Input fields check (should all be false):', hasInputs);

  // Check packages and confirm button
  const modalState = await page.evaluate(() => {
    const btn = document.getElementById('csConfirmBtn');
    const pkgs = Array.from(document.querySelectorAll('.cs-modal-pkg-item')).map(el => ({
      text: el.innerText.trim(),
      isActive: el.classList.contains('active')
    }));
    return {
      btnText: btn ? btn.innerText.trim() : null,
      pkgs: pkgs
    };
  });
  console.log('Modal state with default selection:', JSON.stringify(modalState, null, 2));

  // Take screenshot of simplified modal
  const modalShotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_simplified_modal.png';
  await page.screenshot({ path: modalShotPath, fullPage: false });
  console.log('Screenshot saved to:', modalShotPath);

  // Click on package 2 ($179.800)
  console.log('Selecting package 2 ($179.800)...');
  await page.evaluate(() => {
    const pkg2 = document.querySelectorAll('.cs-modal-pkg-item')[1];
    if (pkg2) pkg2.click();
  });
  await page.waitForTimeout(500);

  const btnTextAfterPkg2 = await page.evaluate(() => {
    const btn = document.getElementById('csConfirmBtn');
    return btn ? btn.innerText.trim() : null;
  });
  console.log('Confirm button text after selecting package 2:', btnTextAfterPkg2);

  // Take screenshot with package 2 selected
  const pkg2ShotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/cloruro_modal_pkg2_selected.png';
  await page.screenshot({ path: pkg2ShotPath, fullPage: false });

  // Now click CONTINUAR AL PAGO SEGURO
  console.log('Clicking CONTINUAR AL PAGO SEGURO...');
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle', timeout: 30000 }).catch(e => console.log('Navigation wait info:', e.message)),
    page.evaluate(() => {
      document.getElementById('csConfirmBtn').click();
    })
  ]);

  await page.waitForTimeout(2000);
  const checkoutUrl = page.url();
  console.log('Current URL after click:', checkoutUrl);

  const checkoutShotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/shopify_checkout_after_redirect.png';
  await page.screenshot({ path: checkoutShotPath, fullPage: false });
  console.log('Checkout screenshot saved to:', checkoutShotPath);

  await browser.close();
  console.log('Test completed successfully!');
})();

