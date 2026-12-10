// Render the loud IG feed carousel (loud.html) to 1080x1350 PNGs.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'loud.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['loud-1', 'loud-2', 'loud-3'])
    await (await p.$('#' + id)).screenshot({ path: path.join(__dirname, `DAYS_VisaDesk_${id}.png`) });
  await b.close();
})();
