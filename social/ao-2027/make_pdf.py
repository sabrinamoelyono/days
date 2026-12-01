"""Builds DAYS-x-AO27-Packages.pdf for private sharing (WhatsApp). One slide per page, 4:5.
AO-approved assets are embedded losslessly (PNG/Flate), so their pixels are unchanged."""
import io, os, pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda f: os.path.join(HERE, 'approved', f)
D = lambda f: os.path.join(HERE, 'build-pdf', f)
pages = [
    A('AO27-cover.webp'),            # AO cover
    D('days-2.png'),                 # For those who want to experience the game closer
    D('days-3.png'),                 # Not all seats are created equal (official map)
    D('days-4.png'),                 # Make a trip out of it
    D('days-c2.png'),                # Choose your round (cover)
    A('AO27-quarterfinals.png'),
    A('AO27-semifinals.png'),
    A('AO27-finals.png'),
    A('AO27-semifinal-final.png'),
    D('days-5.png'),                 # Package summary + how to enquire
    A('AO27-end-card.webp'),
]
W, H = 1485 * 0.48, 1856 * 0.48      # page size in points (about 9.9 × 12.4 in)
doc = pymupdf.open()
for f in pages:
    im = Image.open(f).convert('RGB')
    assert im.size == (1485, 1856), (f, im.size)
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    pg = doc.new_page(width=W, height=H)
    pg.insert_image(pg.rect, stream=buf.getvalue())
doc.set_metadata({'title': 'DAYS × Australian Open 2027', 'author': 'DAYS · AO Travel & Experiences official reseller'})
out = os.path.join(HERE, 'export', 'DAYS-x-AO27-Packages.pdf')
doc.save(out, garbage=4, deflate=True)
print(out, round(os.path.getsize(out) / 1e6, 1), 'MB', len(pages), 'pages')
