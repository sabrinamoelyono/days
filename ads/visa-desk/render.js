// Render each ad in ads.html to a PNG at Instagram's native size.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'ads.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['feed-1', 'feed-2', 'feed-3', 'story-1'])
    await (await p.$('#' + id)).screenshot({ path: path.join(__dirname, `DAYS_VisaDesk_${id}.png`) });
  await b.close();
})();
