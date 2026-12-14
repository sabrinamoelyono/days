"""Itinerary data for Girls Therapy: After Dark, Bangkok, and the generator for the
day-by-day "treatment schedule" slides (07–10) in slides.html (4:5) and stories.html (9:16).

Edit DAYS below, then run:  python3 itinerary.py && node render.js && node render-stories.js && node render-pdf.js
"""
import re
from pathlib import Path

HERE = Path(__file__).parent

# (time, activity, picks) — picks are (label, names) pairs shown under the activity.
DAYS = [
    dict(n="01", date="Wed 30 Dec 2026", name="Intake", theme="light", photo="bar.jpg", main=6,
         rx=("Take with", "Messenger Service", "Side effects", "forgetting what day it is"), rows=[
        ("10:00", "Jakarta to Bangkok", []),
        ("13:00", "Airport pick-up", []),
        ("15:00", "Hotel check-in", []),
        ("", "Rest &amp; refresh", []),
        ("19:00", "First drink", [("Bar", "Messenger Service, Chinatown")]),
        ("20:00", "Dinner", [("Table", "Supanniga")]),
        ("22:00", "Bar crawl", [("Route", "Find The Locker Room · Tichuca Rooftop Bar · Rabbit Hole"),
                                 ("Or", "Bar 335 · Havana Social · Abandoned Mansion")]),
    ]),
    dict(n="02", date="Thu 31 Dec 2026", name="The countdown", theme="dark", photo="chinatown-clean.jpg", main=6,
         rx=("Take with", "comfortable shoes", "Side effects", "shopping bags, hugging strangers at midnight"), rows=[
        ("08:00", "Breakfast", []),
        ("09:00", "Song Wat &amp; Talat Noi", [
            ("Bread", "Ega Songwat / Wabi's"),
            ("Coffee", "Local Boys Coffee / Song Wat Coffee Roaster"),
            ("Matcha", "Matchamaru"),
            ("Pho", "Song Viet"),
            ("Shop", "Garçon · Copenn (perfume) · Tudi (eyewear)"),
            ("Listen", "Such A Small World · Ssoundnamm"),
        ]),
        ("12:00", "Lunch", [("Table", "Lim Lao Sar fishball noodle / Urai braised goose")]),
        ("13:00", "Shopping at Platinum Mall", []),
        ("17:00", "Back to the hotel", []),
        ("20:00", "Rest &amp; refresh, dinner", []),
        ("21:00", "New Year's Eve: Fatboy Slim", [("Pre-party", "Aether (optional)")]),
    ]),
    dict(n="03", date="Fri 01 Jan 2027", name="Aftercare", theme="light", photo="windmill.jpg", main=2,
         rx=("Dosage", "one slow valley day", "Side effects", "too many flower photos"), rows=[
        ("", "Breakfast at the hotel, slow morning", []),
        ("10:00", "Lunch", [("Table", "Phed Mark / Som Tum Pot")]),
        ("11:00", "To Toscana Valley, Khao Yai", []),
        ("15:00", "Café at Toscana Valley", [("Café", "Ravello")]),
        ("16:00", "Hokkaido Flower Park", []),
        ("", "Back to Bangkok", []),
        ("19:00", "Dinner around Banthat Thong", []),
        ("21:00", "Bar crawl, pick your route", [
            ("Route", "Don't Open The Fridge · Dry Wave Cocktail · Muin"),
            ("Chinatown", "Teens of Thailand · G.O.D · Hex Bar · Clutch"),
            ("Sathorn", "smalls (jazz) · Mod Kaew (natural wine)"),
            ("Vinyl", "Yayyyyy Record Bar · aftersun Listening Bar"),
        ]),
    ]),
    dict(n="04", date="Sat 02 Jan 2027", name="Discharge", theme="dark", photo="room.jpg", main=None,
         rx=("Prognosis", "excellent", "Side effects", "already planning the next one"), rows=[
        ("10:00", "Hotel check-out", []),
        ("11:00", "To the airport", []),
        ("15:00", "Flight to Jakarta", []),
        ("19:00", "Arrive in Jakarta", []),
    ]),
]
TOTAL = 10


MAIN_LABEL = {"01": "First session", "02": "The main event", "03": "The cure"}


def rows_html(d):
    out = []
    for i, (t, act, picks) in enumerate(d["rows"]):
        p = "".join(f'<div class="pk"><small>{l}</small><span>{v}</span></div>' for l, v in picks)
        main = i == d["main"]
        tag = f'<em class="mt">★ {MAIN_LABEL[d["n"]]}</em>' if main else ""
        out.append(f'      <div class="row{" main" if main else ""}"><b class="t">{t}</b><div>{tag}<p>{act}</p>{p}</div></div>')
    return "\n".join(out)


def extras_html(d):
    a, av, b, bv = d["rx"]
    stamp = '\n  <div class="dstamp">Discharged<b>Prognosis: excellent</b></div>' if d["n"] == "04" else ""
    return f'''  <div class="snap"><div style="background-image:url(img/{d["photo"]})"></div></div>
  <div class="rxtag"><div class="h"><span>Rx · Day {d["n"]}</span><i>℞</i></div><p><small>{a}</small>{av}</p><p><small>{b}</small>{bv}</p></div>{stamp}'''


def feed_section(i, d):
    cls = "butter" if d["theme"] == "light" else "red"
    last = d["n"] == "04"
    cta = '\n  <div class="cta mono">Book your session <span>→</span></div>' if last else ""
    return f'''<!-- {6 + i + 1:02d} · TREATMENT SCHEDULE · DAY {d["n"]} -->
<section class="slide {cls} ds">
  <div class="chrome top"><span>Treatment schedule</span><span>Day {int(d["n"])} of 4</span></div>
  <div class="logo"></div>
  <div class="eyebrow mono">{d["date"]}</div>
  <h2><span class="wide">Day {d["n"]}</span><span class="it">{d["name"]}</span></h2>
{extras_html(d)}
  <div class="tl">
{rows_html(d)}
  </div>{cta}
  <div class="chrome bot"><span>Girls Therapy · NYE Bangkok</span><span>{7 + i:02d} / {TOTAL:02d}</span></div>
</section>'''


def story_section(i, d):
    cls = "light" if d["theme"] == "light" else "dark"
    last = d["n"] == "04"
    cta = '\n  <div class="cta"><span>Book your session</span><span>→</span></div>' if last else ""
    return f'''<!-- {6 + i + 1:02d} · TREATMENT SCHEDULE · DAY {d["n"]} -->
<section class="st {cls} ds">
  <div class="logo"></div>
  <div class="hd"><span>Treatment schedule</span><span>Day {int(d["n"])} of 4</span></div>
  <div class="eb mono">{d["date"]}</div>
  <h2><span class="wide">Day {d["n"]}</span><span class="it">{d["name"]}</span></h2>
{extras_html(d)}
  <div class="tl">
{rows_html(d)}
  </div>{cta}
  <div class="ft"><span>Girls Therapy · NYE Bangkok</span><span>{7 + i:02d} / {TOTAL:02d}</span></div>
</section>'''


def splice(html, sections):
    start = html.index("<!-- 07 · TREATMENT SCHEDULE")
    end = html.index("</body>")
    return html[:start] + "\n\n".join(sections) + "\n\n" + html[end:]


if __name__ == "__main__":
    for fname, make in (("slides.html", feed_section), ("stories.html", story_section)):
        p = HERE / fname
        h = p.read_text()
        h = re.sub(r"(\d\d) / 0[67]</span>", lambda m: f"{m.group(1)} / {TOTAL:02d}</span>", h)
        h = splice(h, [make(i, d) for i, d in enumerate(DAYS)])
        p.write_text(h)
    print("wrote slides 07–10")
