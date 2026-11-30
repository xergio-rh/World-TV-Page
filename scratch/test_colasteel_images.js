
const { chromium } = require('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/pw/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  
  await page.goto('https://www.worldtv.com.co/colasteel', { waitUntil: 'networkidle' });
  
  // Scroll down smoothly through the page to trigger lazy loading
  await page.evaluate(async () => {
    await new Promise(resolve => {
      let totalHeight = 0;
      const distance = 300;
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
  
  await page.waitForTimeout(2000);

  const imgStatus = await page.evaluate(() => {
    const imgs = Array.from(document.querySelectorAll('#wtv-view-colasteel img'));
    return imgs.map(i => ({
      src: i.src,
      loading: i.loading,
      complete: i.complete,
      naturalWidth: i.naturalWidth,
      isBroken: i.complete && i.naturalWidth === 0
    }));
  });

  console.log(JSON.stringify(imgStatus, null, 2));
  await browser.close();
})();
