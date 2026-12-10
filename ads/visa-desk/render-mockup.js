// Render the in-feed preview of slide 1 as a phone-sized screenshot.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 430, height: 932 }, deviceScaleFactor: 3 });
  await p.goto('file://' + path.join(__dirname, 'feed-mockup.html'), { waitUntil: 'networkidle' });
  await p.screenshot({ path: path.join(__dirname, 'DAYS_VisaDesk_feed-preview.png') });
  await b.close();
})();
