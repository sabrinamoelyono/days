// Render the photo-carousel follow-up slides (photo.html) to 1080x1080 PNGs, and copy each cover in as slide 1.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'carousels-photo');
  fs.mkdirSync(out, { recursive: true });
  const covers = { K: 'koala', S: 'shanghai', E: 'amsterdam', W: 'windmill' };
  for (const [k, n] of Object.entries(covers))
    fs.copyFileSync(path.join(__dirname, 'photo', `cover_${n}.jpg`), path.join(out, `DAYS_Visa_${k}1_${n}.jpg`));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1200 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'photo.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  for (const el of await p.$$('section.s')) {
    const id = await el.getAttribute('id');
    await el.screenshot({ path: path.join(out, `DAYS_Visa_${id}_${covers[id[0]]}.png`) });
  }
  await b.close();
})();
