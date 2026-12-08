// Render flyer.html to an A4 PDF and a shareable PNG (for WhatsApp / Instagram stories).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'flyer.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'DAYS-Visa-Services-Flyer.pdf'), preferCSSPageSize: true, printBackground: true });
  await (await p.$('.page')).screenshot({ path: path.join(__dirname, 'DAYS-Visa-Services-Flyer.png') });
  const ov = await p.evaluate(() => [...document.querySelectorAll('.page *')].filter(e => e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1).map(e => e.className));
  const body = await p.evaluate(() => { const r = document.querySelector('.body').getBoundingClientRect(), c = document.querySelector('.cta').getBoundingClientRect(), s=[...document.querySelectorAll('.body > *')].map(x=>x.getBoundingClientRect().bottom); return {bodyBottom: Math.max(...s), ctaTop: c.top, ctaBottom: c.bottom}; });
  console.log(JSON.stringify({ov, body}));
  await b.close();
})();
