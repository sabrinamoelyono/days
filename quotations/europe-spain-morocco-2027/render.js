// Render quotation.html to PDF (and optional page PNGs for review).
// Run: node render.js [png-output-dir]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'quotation.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'DAYS_Quotation_Spain_Morocco_Pak_Mustofa.pdf'), preferCSSPageSize: true, printBackground: true });
  if (process.argv[2]) {
    await p.setViewportSize({ width: 794, height: 1123 });
    const pages = await p.$$('.page');
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: `${process.argv[2]}/q${i + 1}.png` });
  }
  await b.close();
})();
