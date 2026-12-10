// Render the departure-board carousel (board.html) to 1080x1350 PNGs in carousels/.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'carousels');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'board.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const el of await p.$$('section.post')) {
    const id = await el.getAttribute('id');
    await el.screenshot({ path: path.join(out, `DAYS_VisaDesk_${id}.png`) });
  }
  await b.close();
})();
