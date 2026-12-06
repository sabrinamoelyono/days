// Render poster.html to 1080x1350 PNG slides (Instagram 4:5) and a print PDF.
// The PDF is assembled from 2x screenshots: the grain overlay makes Chromium's
// own PDF output ~20 MB, so each page is flattened to a high-quality JPEG instead.
// Usage: node render.js <scratch-dir-for-2x-frames>   (needs python3 + Pillow)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const { execFileSync } = require('child_process');

const PY = `
import sys, glob
from PIL import Image
ims = [Image.open(f).convert('RGB') for f in sorted(glob.glob(sys.argv[1] + '/[0-9][0-9].png'))]
ims[0].save(sys.argv[2], save_all=True, append_images=ims[1:], resolution=192, quality=90)
`;

(async () => {
  const out = path.join(__dirname, 'slides');
  const hi = process.argv[2];
  if (!hi) throw new Error('pass a scratch directory for the 2x frames');
  fs.mkdirSync(out, { recursive: true });
  fs.mkdirSync(hi, { recursive: true });
  const b = await chromium.launch();
  for (const [scale, dir] of [[1, out], [2, hi]]) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
    await p.goto('file://' + path.join(__dirname, 'poster.html'), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const pages = await p.$$('.page');
    for (let i = 0; i < pages.length; i++) {
      await pages[i].screenshot({ path: `${dir}/${String(i + 1).padStart(2, '0')}.png` });
    }
    await p.close();
  }
  await b.close();
  execFileSync('python3', ['-c', PY, hi, path.join(__dirname, 'DAYS_Into_The_Blue_Banggai.pdf')]);
})();
