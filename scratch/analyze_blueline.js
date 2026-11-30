const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  
  // 1. Desktop inspection
  const desktopContext = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const desktopPage = await desktopContext.newPage();
  
  console.log('Navigating to bluelinecolombia.com (Desktop)...');
  await desktopPage.goto('https://bluelinecolombia.com/', { waitUntil: 'domcontentloaded', timeout: 45000 });
  await desktopPage.waitForTimeout(3000);
  
  await desktopPage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/blueline_desktop_full.png', fullPage: true });

  const siteAnalysis = await desktopPage.evaluate(() => {
    const title = document.title;
    const metaDesc = document.querySelector('meta[name="description"]')?.content || '';
    
    const shopifyInfo = {
      isShopify: !!window.Shopify,
      theme: window.Shopify?.theme || null,
      shop: window.Shopify?.shop || null,
      currency: window.Shopify?.currency || null
    };

    // Sections and blocks
    const sections = Array.from(document.querySelectorAll('section, header, footer, [id*="section"], [class*="section"]')).map(el => {
      const rect = el.getBoundingClientRect();
      if (rect.height < 30) return null;
      return {
        tag: el.tagName.toLowerCase(),
        id: el.id,
        className: (el.className || '').toString().slice(0, 100),
        height: Math.round(rect.height),
        bgColor: window.getComputedStyle(el).backgroundColor,
        color: window.getComputedStyle(el).color,
        heading: (el.querySelector('h1, h2, h3')?.innerText || '').slice(0, 100),
        textSample: (el.innerText || '').slice(0, 200).replace(/\s+/g, ' ')
      };
    }).filter(Boolean);

    // Color palette extraction
    const allElements = document.querySelectorAll('*');
    const colors = new Set();
    const bgColors = new Set();
    const fonts = new Set();

    allElements.forEach(el => {
      const style = window.getComputedStyle(el);
      if (style.color) colors.add(style.color);
      if (style.backgroundColor && style.backgroundColor !== 'rgba(0, 0, 0, 0)') bgColors.add(style.backgroundColor);
      if (style.fontFamily) fonts.add(style.fontFamily.split(',')[0].replace(/['"]/g, '').trim());
    });

    const headings = Array.from(document.querySelectorAll('h1, h2, h3, h4')).map(h => ({
      tag: h.tagName,
      text: (h.innerText || '').trim(),
      color: window.getComputedStyle(h).color,
      fontSize: window.getComputedStyle(h).fontSize,
      fontWeight: window.getComputedStyle(h).fontWeight
    })).filter(h => h.text.length > 0);

    const buttons = Array.from(document.querySelectorAll('button, a.btn, [class*="cta"], [class*="btn"], a[href*="checkout"], a[href*="cart"]')).map(btn => ({
      text: (btn.innerText || '').trim().slice(0, 80),
      tag: btn.tagName,
      href: btn.getAttribute('href') || null,
      bg: window.getComputedStyle(btn).backgroundColor,
      color: window.getComputedStyle(btn).color,
      borderRadius: window.getComputedStyle(btn).borderRadius
    })).filter(b => b.text.length > 0);

    // Full text of the page structured by sections
    const fullContent = Array.from(document.querySelectorAll('section, header, footer')).map(s => {
      return {
        heading: s.querySelector('h1, h2, h3, h4')?.innerText || '',
        text: (s.innerText || '').trim()
      };
    });

    return {
      title,
      metaDesc,
      shopifyInfo,
      fonts: Array.from(fonts).slice(0, 12),
      keyColors: Array.from(colors).slice(0, 20),
      keyBgColors: Array.from(bgColors).slice(0, 20),
      sections,
      headings,
      buttons,
      fullContent
    };
  });

  fs.writeFileSync(
    '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/blueline_analysis.json',
    JSON.stringify(siteAnalysis, null, 2)
  );

  // 2. Mobile inspection
  const mobileContext = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const mobilePage = await mobileContext.newPage();
  console.log('Navigating to bluelinecolombia.com (Mobile)...');
  await mobilePage.goto('https://bluelinecolombia.com/', { waitUntil: 'domcontentloaded', timeout: 45000 });
  await mobilePage.waitForTimeout(3000);
  await mobilePage.screenshot({ path: '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/blueline_mobile_full.png', fullPage: true });

  const mobileSticky = await mobilePage.evaluate(() => {
    const fixedElements = Array.from(document.querySelectorAll('*')).filter(el => {
      const pos = window.getComputedStyle(el).position;
      return pos === 'fixed' || pos === 'sticky';
    }).map(el => ({
      tag: el.tagName,
      className: (el.className || '').toString().slice(0, 60),
      text: (el.innerText || '').trim().slice(0, 100),
      bottom: window.getComputedStyle(el).bottom,
      zIndex: window.getComputedStyle(el).zIndex
    })).filter(e => e.text.length > 0);
    return fixedElements;
  });

  fs.writeFileSync(
    '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/blueline_mobile_sticky.json',
    JSON.stringify(mobileSticky, null, 2)
  );

  // Capture HTML
  const html = await desktopPage.content();
  fs.writeFileSync('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/blueline_live.html', html);

  await browser.close();
  console.log('COMPREHENSIVE ANALYSIS CAPTURED SUCCESSFULLY!');
})();
