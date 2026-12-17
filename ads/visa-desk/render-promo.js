// Render the group-discount promo (promo.html): feed 1080x1350 and story 1080x1920.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'promo');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'promo.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  for (const el of await p.$$('section.p')) {
    const id = await el.getAttribute('id');
    await el.screenshot({ path: path.join(out, `DAYS_PromoVisaGrup_${id}.png`) });
  }
  await b.close();
})();
