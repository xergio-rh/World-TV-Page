const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const page = await browser.newPage();
  
  let htmlPath = '/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/blueline_live.html';
  if (!fs.existsSync(htmlPath)) {
    htmlPath = '/home/camper/Escritorio/World-TV-Page/scratch/blueline.html';
  }
  console.log('Reading from:', htmlPath);
  const html = fs.readFileSync(htmlPath, 'utf8');
  await page.setContent(html);

  const data = await page.evaluate(() => {
    const header = document.querySelector('header');
    const sections = Array.from(document.querySelectorAll('section'));
    const footer = document.querySelector('footer');

    const parseEl = (el, idx) => {
      const heading = el.querySelector('h1, h2, h3, h4')?.innerText?.trim() || '';
      return {
        index: idx,
        tagName: el.tagName.toLowerCase(),
        className: el.className,
        heading,
        html: el.outerHTML
      };
    };

    return {
      header: header ? parseEl(header, -1) : null,
      sections: sections.map((s, idx) => parseEl(s, idx)),
      footer: footer ? parseEl(footer, 999) : null
    };
  });

  fs.writeFileSync('/home/camper/Escritorio/World-TV-Page/scratch/blueline_parsed_sections.json', JSON.stringify(data, null, 2));

  console.log('Total sections parsed:', data.sections.length);
  data.sections.forEach(s => {
    console.log(`[Section ${s.index}] (${s.className.slice(0, 40)}...) -> "${s.heading}"`);
  });

  await browser.close();
})();
