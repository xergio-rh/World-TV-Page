const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

const pagesToTest = [
  { name: 'Colasteel', url: 'https://www.worldtv.com.co/colasteel', prefix: 'cs' },
  { name: 'Melena de León', url: 'https://www.worldtv.com.co/melena', prefix: 'ml' },
  { name: 'Resveratrol', url: 'https://www.worldtv.com.co/resveratrol', prefix: 'res' },
  { name: 'Inositol', url: 'https://www.worldtv.com.co/inositol', prefix: 'ino' },
  { name: 'Amalaki', url: 'https://www.worldtv.com.co/amalaki', prefix: 'ama' },
  { name: 'Colágeno Marino', url: 'https://www.worldtv.com.co/colageno-marino', prefix: 'cm' },
  { name: 'Citrato de Magnesio', url: 'https://www.worldtv.com.co/citrato-de-magnesio', prefix: 'cit' },
  { name: 'Sérum Facial', url: 'https://www.worldtv.com.co/serum', prefix: 'sf' },
  { name: 'Cannabix', url: 'https://www.worldtv.com.co/cannabix', prefix: 'cnx' }
];

(async () => {
  const browser = await chromium.launch({ headless: true });
  const results = [];

  for (const item of pagesToTest) {
    console.log('\n--- Testing ' + item.name + ' (' + item.url + ') ---');
    const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
    
    const consoleLogs = [];
    const pageErrors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') {
        consoleLogs.push(msg.text());
      }
    });
    page.on('pageerror', err => {
      pageErrors.push(err.message);
    });

    try {
      await page.goto(item.url, { waitUntil: 'domcontentloaded', timeout: 30000 });
      await page.waitForTimeout(1500);

      // Check title and view
      const title = await page.title();
      const bodyClass = await page.evaluate(() => document.body.className);
      
      // Check active view
      const activeView = await page.evaluate(() => {
        const active = document.querySelector('.wtv-spa-view.active');
        return active ? active.id : null;
      });

      // Check product images
      const imagesInfo = await page.evaluate(() => {
        const imgs = Array.from(document.querySelectorAll('.wtv-spa-view.active img'));
        return {
          total: imgs.length,
          broken: imgs.filter(i => i.naturalWidth === 0).map(i => i.src)
        };
      });

      // Check sticky bar
      await page.evaluate(() => window.scrollTo(0, 1000));
      await page.waitForTimeout(500);
      const stickyVisible = await page.evaluate(() => {
        const bar = document.querySelector('[class*="sticky-bottom-bar"]');
        if (!bar) return null;
        const rect = bar.getBoundingClientRect();
        return {
          className: bar.className,
          isVisible: bar.classList.contains('is-visible'),
          display: window.getComputedStyle(bar).display,
          opacity: window.getComputedStyle(bar).opacity,
          transform: window.getComputedStyle(bar).transform,
          buttonText: bar.querySelector('button') ? bar.querySelector('button').innerText.trim() : null
        };
      });

      // Check FAQ click
      const faqWorked = await page.evaluate(() => {
        const btn = document.querySelector('[class*="faq-question"]');
        if (!btn) return false;
        btn.click();
        const parent = btn.closest('[class*="faq-item"]');
        return parent ? parent.classList.contains('active') : false;
      });

      // Check modal opening
      const modalInfo = await page.evaluate(() => {
        const cta = document.querySelector('button[onclick*="Modal"], a[onclick*="Modal"], .cs-btn-cta-master, [class*="btn-cta-master"]');
        if (cta) cta.click();
        const modal = document.querySelector('[class*="modal-backdrop"], [class*="modal-container"], [id*="Modal"]');
        if (!modal) return null;
        return {
          id: modal.id,
          isOpen: modal.classList.contains('is-open') || modal.classList.contains('active') || window.getComputedStyle(modal).display !== 'none'
        };
      });

      // Check forms and submission logic
      const formInfo = await page.evaluate(() => {
        const forms = Array.from(document.querySelectorAll('.wtv-spa-view.active form'));
        return forms.map(f => ({
          id: f.id,
          onsubmit: f.getAttribute('onsubmit'),
          inputCount: f.querySelectorAll('input').length,
          hasSubmitBtn: !!f.querySelector('button[type="submit"]')
        }));
      });

      results.push({
        name: item.name,
        url: item.url,
        title,
        bodyClass,
        activeView,
        imagesInfo,
        stickyVisible,
        faqWorked,
        modalInfo,
        formInfo,
        consoleErrors: consoleLogs,
        pageErrors
      });

      console.log('SUCCESS: ' + item.name + ' audited.');

    } catch (e) {
      results.push({
        name: item.name,
        url: item.url,
        error: e.message,
        consoleErrors: consoleLogs,
        pageErrors
      });
      console.log('FAIL: ' + item.name + ' - ' + e.message);
    } finally {
      await page.close();
    }
  }

  await browser.close();
  console.log('\n\n=== FINAL AUDIT SUMMARY ===');
  console.log(JSON.stringify(results, null, 2));
})();

