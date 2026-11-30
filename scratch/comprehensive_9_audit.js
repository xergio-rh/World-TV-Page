const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

const pages = [
  { name: 'Colasteel', url: 'https://www.worldtv.com.co/colasteel', id: 'wtv-view-colasteel', prefix: 'cs' },
  { name: 'Melena de León', url: 'https://www.worldtv.com.co/melena', id: 'wtv-view-melena', prefix: 'ml' },
  { name: 'Resveratrol', url: 'https://www.worldtv.com.co/resveratrol', id: 'wtv-view-resveratrol', prefix: 'res' },
  { name: 'Inositol', url: 'https://www.worldtv.com.co/inositol', id: 'wtv-view-inositol', prefix: 'ino' },
  { name: 'Amalaki', url: 'https://www.worldtv.com.co/amalaki', id: 'wtv-view-amalaki', prefix: 'ama' },
  { name: 'Colágeno Marino', url: 'https://www.worldtv.com.co/colageno-marino', id: 'wtv-view-colageno-marino', prefix: 'cm' },
  { name: 'Citrato de Magnesio', url: 'https://www.worldtv.com.co/citrato-de-magnesio', id: 'wtv-view-citrato', prefix: 'cit' },
  { name: 'Sérum Facial', url: 'https://www.worldtv.com.co/serum', id: 'wtv-view-serum', prefix: 'sf' },
  { name: 'Cannabix', url: 'https://www.worldtv.com.co/cannabix', id: 'wtv-view-cannabix', prefix: 'cnx' }
];

(async () => {
  const browser = await chromium.launch({ headless: true });
  const report = [];

  for (const p of pages) {
    console.log('\n========================================');
    console.log('AUDITING: ' + p.name + ' (' + p.url + ')');
    console.log('========================================');

    const page = await browser.newPage({
      viewport: { width: 390, height: 844 },
      deviceScaleFactor: 2
    });

    const consoleErrors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') {
        const text = msg.text();
        if (!text.includes('shop.app') && !text.includes('favicon')) {
          consoleErrors.push(text);
        }
      }
    });

    try {
      await page.goto(p.url, { waitUntil: 'networkidle', timeout: 35000 });
      await page.waitForTimeout(1000);

      // 1. Smoothly scroll down page to trigger all lazy loading & animations
      await page.evaluate(async () => {
        await new Promise(resolve => {
          let totalHeight = 0;
          const distance = 400;
          const timer = setInterval(() => {
            const scrollHeight = document.body.scrollHeight;
            window.scrollBy(0, distance);
            totalHeight += distance;
            if (totalHeight >= scrollHeight) {
              clearInterval(timer);
              resolve();
            }
          }, 100);
        });
      });
      await page.waitForTimeout(1500);

      // 2. Check all images in the active view
      const imgReport = await page.evaluate((viewId) => {
        const container = document.getElementById(viewId) || document.body;
        const imgs = Array.from(container.querySelectorAll('img'));
        const broken = imgs.filter(img => img.complete && img.naturalWidth === 0).map(img => img.src);
        return {
          total: imgs.length,
          brokenCount: broken.length,
          brokenUrls: broken
        };
      }, p.id);

      // 3. Scroll back to mid-page and check sticky bar
      await page.evaluate(() => window.scrollTo(0, 1200));
      await page.waitForTimeout(400);

      const stickyReport = await page.evaluate(() => {
        const bar = document.querySelector('[class*="sticky-bottom-bar"]');
        if (!bar) return { exists: false };
        const cs = window.getComputedStyle(bar);
        const btn = bar.querySelector('button, a');
        return {
          exists: true,
          className: bar.className,
          isVisible: bar.classList.contains('is-visible'),
          display: cs.display,
          opacity: cs.opacity,
          transform: cs.transform,
          btnText: btn ? btn.innerText.trim() : null
        };
      });

      // 4. Test Modal Opening and Closing
      const modalReport = await page.evaluate(() => {
        const ctaBtn = document.querySelector('button[onclick*="Modal"], a[onclick*="Modal"], .cs-sticky-btn, [class*="sticky-btn"]');
        if (ctaBtn) ctaBtn.click();
        
        const modal = document.querySelector('[class*="modal-overlay"], [class*="modal-backdrop"], [class*="modal-container"], [id*="Modal"]');
        if (!modal) return { tested: false, reason: 'Modal element not found' };

        const isOpenBefore = modal.classList.contains('active') || modal.classList.contains('is-open') || window.getComputedStyle(modal).display !== 'none';
        
        // Try closing modal
        const closeBtn = modal.querySelector('[class*="modal-close"], button[onclick*="close"], [onclick*="close"]');
        if (closeBtn) closeBtn.click();
        
        return {
          tested: true,
          modalId: modal.id || modal.className,
          openedSuccessfully: isOpenBefore
        };
      });

      // 5. Check Footer status
      const footerReport = await page.evaluate((name) => {
        const hasWorldTvFooter = !!document.querySelector('.ama-landing-footer, .cnx-landing-footer, .cit-landing-footer, .cm-landing-footer, .cs-landing-footer, .ino-landing-footer, .ml-footer-section, .res-footer');
        const serumSpecificFooter = !!document.querySelector('.sf-landing-footer');
        return {
          hasLandingFooter: hasWorldTvFooter,
          serumHasFooter: serumSpecificFooter
        };
      }, p.name);

      // Take screenshot of hero & sticky
      const screenshotPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/audit_' + p.prefix + '.png';
      await page.screenshot({ path: screenshotPath, fullPage: false });

      const pageResult = {
        name: p.name,
        url: p.url,
        status: (imgReport.brokenCount === 0 && stickyReport.isVisible && modalReport.openedSuccessfully) ? 'PASSED_CLEAN' : 'NEEDS_ATTENTION',
        images: imgReport,
        sticky: stickyReport,
        modal: modalReport,
        footer: footerReport,
        consoleErrors,
        screenshot: screenshotPath
      };

      report.push(pageResult);
      console.log('RESULT FOR ' + p.name + ': ' + pageResult.status + ' (Broken Imgs: ' + imgReport.brokenCount + ')');

    } catch (err) {
      console.error('ERROR ON ' + p.name + ':', err.message);
      report.push({
        name: p.name,
        url: p.url,
        status: 'CRITICAL_ERROR',
        error: err.message,
        consoleErrors
      });
    } finally {
      await page.close();
    }
  }

  await browser.close();

  console.log('\n\n========================================');
  console.log('COMPLETE 9-LANDING FINAL AUDIT REPORT');
  console.log('========================================');
  console.log(JSON.stringify(report, null, 2));
})();
