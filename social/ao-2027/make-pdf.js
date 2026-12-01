// Renders the DAYS slides at the approved assets' size (1485×1856) into ./build-pdf for make_pdf.py.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const out = path.join(__dirname, 'build-pdf');
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1485 / 1080 });
  await p.goto('file://' + path.join(__dirname, 'slides.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['2', '3', '4', '5', 'c2']) {
    await (await p.$(`.slide[data-id="${id}"]`)).screenshot({ path: path.join(out, `days-${id}.png`) });
  }
  await b.close();
})();
