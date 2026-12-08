// Render the flyers to A4 PDFs and shareable PNGs (for WhatsApp / Instagram).
// flyer.html -> DAYS-Visa-Services-Flyer.*   flyer-id.html -> DAYS-Layanan-Visa-Flyer-ID.*
const { chromium } = require('playwright');
const path = require('path');
const jobs = [['flyer.html', 'DAYS-Visa-Services-Flyer'], ['flyer-id.html', 'DAYS-Layanan-Visa-Flyer-ID']];
(async () => {
  const b = await chromium.launch();
  for (const [src, out] of jobs) {
    const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(__dirname, src), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, out + '.pdf'), preferCSSPageSize: true, printBackground: true });
    await (await p.$('.page')).screenshot({ path: path.join(__dirname, out + '.png') });
    // Fit check: the footer must end inside the A4 page (1123px tall).
    const ctaBottom = await p.evaluate(() => document.querySelector('.cta').getBoundingClientRect().bottom);
    console.log(src, ctaBottom <= 1123.5 ? 'fits' : `OVERFLOWS by ${Math.round(ctaBottom - 1123)}px`);
    await p.close();
  }
  await b.close();
})();
