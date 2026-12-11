// Render flyer.html to a 1080x1350 PNG (@2x) and a single-page PDF.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'flyer.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, 'DAYS_After_Berlin_Manzo.png') });
  await p.pdf({ path: path.join(__dirname, 'DAYS_After_Berlin_Manzo.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
