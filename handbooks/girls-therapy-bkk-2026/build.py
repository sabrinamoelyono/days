"""Build the Girls Therapy: After Dark, Bangkok handbook (A4, print-ready HTML).

Run:  python3 build.py && node render.js

Venue photos: save a photo as img/venues/<slug>.jpg (slug = lower-case name, spaces → hyphens,
see the list `python3 build.py` prints) and rebuild. Until then the card shows a placeholder frame.
The itinerary comes from campaigns/girls-therapy-bangkok/itinerary.py, so the guide and the
slides never disagree.
"""
import re
import sys
from html import escape as e
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "campaigns" / "girls-therapy-bangkok"))
from itinerary import DAYS  # noqa: E402

RUNNING = "Girls Therapy · After Dark: Bangkok · NYE 2026"


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# ---------------------------------------------------------------- content

TIPS = [
    ("Time", "No jet lag", "Bangkok runs on the same clock as Jakarta (UTC+7). Land, drop your bags, and the day is still yours."),
    ("Heat", "The good season", "Late December is Bangkok's cool, dry season — warm days around 30°C, easier evenings. Light layers, one cover-up for air-con."),
    ("Move", "Grab, boats, MRT", "Grab is the default for getting around. For Chinatown and Talat Noi, the MRT stops at Wat Mangkon; the river boats are the scenic option."),
    ("Cash", "Baht in your pocket", "Bars and restaurants take cards; street stalls, noodle shops and markets want cash. Keep some baht on you at all times."),
    ("Book", "Book the big ones", "New Year's Eve tables, Supanniga and the cocktail bars fill up. Your DAYS lead handles the bookings in the schedule — tell us early if you want to add one."),
    ("Holiday", "1 Jan is a public holiday", "Some places change their hours on New Year's Day. Everything in this guide is worth a quick check before you head out."),
]

HOODS = [
    ("Chinatown", "Yaowarat after dark", "Neon, street food and some of the best bars in Asia hidden in old shophouses. Messenger Service, G.O.D, Teens of Thailand and Hex Bar are all here — Soi Nana (not the Sukhumvit one) is the bar alley."),
    ("Talat Noi & Song Wat", "The creative riverside", "Old warehouses and Chinese-Thai shophouses turned into bakeries, coffee roasters, record bars and shops. Day 2 morning lives here; Clutch and Such A Small World too."),
    ("Old Town", "Nang Loeng & Rattanakosin", "Bangkok's historic heart, slower and more local. Two of the trip's listening spots — Ssoundnamm by day and Yayyyyy Record Bar by night — are here."),
    ("Sukhumvit", "Thonglor & Phrom Phong", "Glossy, late and full of speakeasies. Find The Locker Room, Rabbit Hole, Tichuca, Bar 335 and Havana Social make the Day 1 route."),
    ("Sathorn", "Jazz & natural wine", "Business by day, quietly good by night: smalls for jazz, Mod Kaew for natural wine."),
    ("Khao Yai", "The day trip", "Around three hours north-east of the city: rolling hills, fresh air, Toscana Valley and the Hokkaido Flower Park. The cool-down after the countdown."),
]

# (name, area, line, body, when, tag)
EAT = [
    ("Supanniga Eating Room", "Bangkok · Thai home cooking", "Family recipes, properly done",
     "Home-style Thai cooking built on family recipes from Trat and Khon Kaen. Order more than you think, share everything.",
     "Day 1 · 20:00 dinner", "Dinner"),
    ("Lim Lao Sar", "Chinatown · Fishball noodles", "The Chinatown noodle stop",
     "Bouncy fishballs, clear broth, an old-school counter. Eat fast, eat well, move on.",
     "Day 2 · 12:00 lunch", "Lunch"),
    ("Urai Braised Goose", "Chinatown · Braised goose", "The other lunch option",
     "Slow-braised goose, the Teochew way. The alternative to noodles if you want something richer.",
     "Day 2 · 12:00 lunch", "Option"),
    ("Phed Mark", "Ekkamai · Pad kra pao", "Spicy basil, done right",
     "A whole menu built around pad kra pao, from food YouTuber Mark Wiens. Choose your spice level honestly.",
     "Day 3 · 10:00 lunch", "Lunch"),
    ("Som Tum Pot", "Bangkok · Papaya salad", "Som tum before the road trip",
     "Papaya salad and Isaan plates, the right fuel before three hours to Khao Yai.",
     "Day 3 · 10:00 lunch", "Option"),
    ("Banthat Thong", "Near Chula · Street food road", "Dinner, wherever smells best",
     "A whole road of street food near Chulalongkorn University. We walk it and stop wherever the queue is longest.",
     "Day 3 · 19:00 dinner", "Street food"),
]

DAYTIME = [
    ("Ega Songwat", "Song Wat · Bakery", "Bread for breakfast", "Day 2 · morning"),
    ("Wabi's", "Song Wat · Bakery", "The other bread stop", "Day 2 · morning"),
    ("Local Boys Coffee", "Song Wat · Coffee", "Coffee, round one", "Day 2 · morning"),
    ("Song Wat Coffee Roaster", "Song Wat · Coffee", "Coffee, round two", "Day 2 · morning"),
    ("Matchamaru", "Talat Noi · Matcha", "For the matcha girls", "Day 2 · morning"),
    ("Song Viet", "Song Wat · Vietnamese", "Pho on Song Wat Road", "Day 2 · morning"),
    ("Such A Small World", "Talat Noi · Listening room & café", "Headphones, no walls", "Day 2 · daytime"),
    ("Ssoundnamm", "Nang Loeng · Listening café", "Thai '80s and '90s on vinyl", "Day 2 · daytime"),
    ("Ravello", "Toscana Valley, Khao Yai · Café", "Coffee with a valley view", "Day 3 · 15:00"),
]
DAYTIME_DESC = {
    "Such A Small World": "A co-playing space by a DJ-founded creative group: living-room corners, a listening room with headphones and a café. Open noon to 10pm.",
    "Ssoundnamm": "Part café, part listening bar, playing Thai music from the '80s and '90s on real vinyl. Daytime only (9am–6pm), closed Wednesdays.",
}

SHOPS = [("Garçon", "Song Wat"), ("Copenn", "Perfume"), ("Tudi", "Eyewear")]

# (name, area, line, body, when, tag)
BARS = [
    ("Messenger Service", "Chinatown · Cocktails", "The first drink of the trip",
     "Now in Baan Trok Tua Ngork, a century-old shophouse on Santiphap Road. Serious cocktails, no theatrics, evenings only.",
     "Day 1 · 19:00", "First drink"),
    ("Find The Locker Room", "Thonglor · Speakeasy", "Find the door first",
     "A Thonglor speakeasy hidden behind a wall of lockers. Part of the fun is getting in.",
     "Day 1 · 22:00 route", "Route"),
    ("Tichuca Rooftop Bar", "Sukhumvit · Rooftop", "The view of the night",
     "A jungle-styled rooftop high above Sukhumvit. Go for the skyline, stay for one more.",
     "Day 1 · 22:00 route", "Route"),
    ("Rabbit Hole", "Thonglor · Cocktails", "Down the rabbit hole",
     "Multi-level cocktail bar on Thonglor, open 7pm to 2am. The last stop that turns into two.",
     "Day 1 · 22:00 route", "Route"),
    ("Bar 335", "Phrom Phong · Cocktails", "Quiet, serious, very good",
     "Discreet bar on Sukhumvit 39 with a cocktail menu that changes almost daily. An escape from Sukhumvit's louder side.",
     "Day 1 · alternative", "Or"),
    ("Havana Social", "Sukhumvit Soi 11 · Cuban", "Dial in",
     "A Cuban-themed speakeasy you enter through a phone booth. Live music, rum and a room that feels like 1950s Havana.",
     "Day 1 · alternative", "Or"),
    ("Abandoned Mansion", "Sukhumvit · Bar", "One for the Sukhumvit route",
     "On the Day 1 list as a Sukhumvit alternative. Pair it with Bar 335 or Havana Social.",
     "Day 1 · alternative", "Or"),
    ("Aether", "Bangkok · Pre-party", "Before the countdown",
     "The optional New Year's Eve pre-party, before Fatboy Slim takes over at 21:00.",
     "Day 2 · pre-party", "Option"),
    ("Teens of Thailand", "Chinatown · Soi Nana · Gin", "Tiny, wooden, always full",
     "The gin bar that put Chinatown's Soi Nana on the map. Small room, big gin list, a crowd that spills onto the street.",
     "Day 3 · Chinatown route", "Chinatown"),
    ("G.O.D", "Chinatown · Cocktails", "Genius On Drugs",
     "On Asia's 50 Best Bars list. The team builds whole bars around one idea — they've done G&T, wild honey, even vinegar.",
     "Day 3 · Chinatown route", "Chinatown"),
    ("Hex Bar", "Chinatown · Soi Wanit 1", "Coffee by day, spells by night",
     "A quiet café in the day, a craft cocktail bar at night, with a supernatural interior that leans into it.",
     "Day 3 · Chinatown route", "Chinatown"),
    ("Clutch", "Talat Noi · Records & bar", "Vintage speakers, concrete walls",
     "Second floor of The Warehouse Talad Noi: antique furniture, vintage speakers, music first. Open Tuesday to Friday, 6pm–2am.",
     "Day 3 · Chinatown route", "Chinatown"),
    ("smalls", "Sathorn · Jazz bar", "The jazz session",
     "A small, characterful jazz bar in Sathorn. Live sets, a crowd that listens.",
     "Day 3 · Sathorn route", "Sathorn"),
    ("Mod Kaew", "Sathorn · Natural wine", "Skin contact, low lights",
     "Natural wine in Sathorn. The slower option for the last night.",
     "Day 3 · Sathorn route", "Sathorn"),
    ("Yayyyyy Record Bar", "Nang Loeng · Record bar", "As cosy as it gets",
     "A record bar in the historic Nang Loeng neighbourhood of the Old Town. Small, warm, all about the music.",
     "Day 3 · vinyl", "Vinyl"),
    ("aftersun Listening Bar", "Bang Bon · Listening bar", "A '70s room on the edge of town",
     "In a former dormitory room in Bang Bon: dark walls, low light, rotating taps and live vinyl sets. Open 5pm–midnight, closed Tuesdays. Far west — plan the ride.",
     "Day 3 · vinyl", "Vinyl"),
    ("Don't Open The Fridge", "Bangkok · Bar", "On the Day 3 route",
     "Part of the original Day 3 crawl from your treatment schedule.",
     "Day 3 · 21:00 route", "Route"),
    ("Dry Wave Cocktail", "Bangkok · Cocktails", "On the Day 3 route",
     "Part of the original Day 3 crawl from your treatment schedule.",
     "Day 3 · 21:00 route", "Route"),
    ("Muin", "Bangkok · Bar", "On the Day 3 route",
     "Part of the original Day 3 crawl from your treatment schedule.",
     "Day 3 · 21:00 route", "Route"),
]

LOGISTICS = [
    ("Arrival", "Flights from Jakarta and an airport pick-up are included. Your DAYS lead meets you on arrival on 30 December."),
    ("Getting around", "Private transport is included for the schedule. For anything extra, Grab is the easiest option; the MRT and river boats are good for Chinatown and Talat Noi."),
    ("Money", "Thai baht. Cards work in bars, restaurants and malls; street food, noodle shops and markets are cash. Wise or Jenius-style cards avoid bad exchange rates."),
    ("Phone & data", "Check your Indonesian roaming package, or pick up a tourist SIM (AIS, TrueMove H or dtac) or an eSIM at the airport."),
    ("Dress", "Light clothes for the day, something you'd wear to a rooftop for the night, and shoes you can walk Chinatown in. A light layer for air-con and Khao Yai evenings."),
    ("Day 4", "Check-out at 10:00, airport at 11:00, flight to Jakarta at 15:00. Pack the night before — you'll thank yourself."),
]


# ---------------------------------------------------------------- components

venue_missing = []


def num(i):
    return f'<span class="num">{i:02d}</span>'


def head(n):
    return f'''<header class="run"><img class="mark" src="img/days-cherry.png" alt="DAYS"><span>{e(RUNNING)}</span><span class="pg">{n:02d}</span></header>'''


def head_dark(n):
    return head(n).replace("days-cherry.png", "days-champ.png")


def page(n, body, cls=""):
    h = head_dark(n) if "dark" in cls else head(n)
    return f'<section class="page {cls}">{h}<div class="body">{body}</div></section>'


def opener(eyebrow, title, it, lede, meta=None):
    m = f'<p class="meta">{e(meta)}</p>' if meta else ""
    it_html = f' <span class="it">{e(it)}</span>' if it else ""
    return f'''<div class="opener"><p class="eyebrow">{e(eyebrow)}</p><h1>{e(title)}{it_html}</h1><p class="lede">{e(lede)}</p>{m}</div>'''


def photo(name):
    s = slug(name)
    if (HERE / "img" / "venues" / f"{s}.jpg").exists():
        return f'<img class="pic" src="img/venues/{s}.jpg" alt="{e(name)}">'
    venue_missing.append(s)
    return f'<div class="pic ph"><b>Photo</b><i>{e(name)}</i></div>'


def card(i, name, area, line, body, when, tag):
    return f'''<article class="card">{photo(name)}
  <div class="top">{num(i)}<span class="tag">{e(tag)}</span></div>
  <h2>{e(name)}</h2><p class="area">{e(area)}</p><p class="line">{e(line)}</p>
  <p class="desc">{e(body)}</p><p class="when">{e(when)}</p>
</article>'''


def cards(items, start, three=False):
    return f'<div class="cards{" three" if three else ""}">' + "".join(card(start + i, *it) for i, it in enumerate(items)) + "</div>"


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")


# ---------------------------------------------------------------- pages

pages = []
pages.append('''<section class="page cover">
  <div class="ph" style="background-image:url(img/chinatown-clean.jpg)"></div><div class="shade"></div>
  <img class="cover-mark" src="img/days-champ.png" alt="DAYS">
  <div class="cover-main">
    <p class="eyebrow">The handbook · New Year's Eve · 2026</p>
    <h1>GIRLS<br>THERAPY</h1>
    <p class="sub">After dark: Bangkok</p>
  </div>
  <div class="rxslip"><div class="h"><b>Rx</b><span>Patient: you + the girls<br>30 Dec 2026 — 02 Jan 2027</span></div>
    <dl><dt>Prescribed</dt><dd>New Year's in Bangkok</dd><dt>Dosage</dt><dd>Taken nightly, after dark</dd><dt>Side effects</dt><dd>Sore feet, no regrets</dd></dl></div>
  <dl class="facts"><div><dt>Dates</dt><dd>30 Dec — 02 Jan</dd></div><div><dt>The night</dt><dd>NYE with Fatboy Slim</dd></div><div><dt>Course</dt><dd>4 days, 3 nights</dd></div></dl>
</section>''')

toc = [("Before you land", "Pre-session notes", 3), ("Bangkok, decoded", "The city", 4), ("Treatment schedule", "Day by day", 5),
       ("Where to eat", "Restaurants", 6), ("By day", "Cafés, coffee & listening", 8), ("After dark", "Bars", 9),
       ("On the ground", "Logistics", 15)]
toc_html = "".join(f'<li><span class="num">{p:02d}</span><span class="t">{e(t)}</span><span class="s">{e(s)}</span></li>' for t, s, p in toc)
pages.append(page(2, opener("Inside", "Your", "file.", "Everything we'd tell a friend flying in for New Year's: where to eat, where to drink, which neighbourhood is which, and how the four days run. Built by DAYS so you spend zero time searching and all of it being there.")
                  + f'<ol class="toc">{toc_html}</ol>'))

tips = "".join(f'<div class="tip"><span class="code">{e(c)}</span><h3>{e(t)}</h3><p>{e(b)}</p></div>' for c, t, b in TIPS)
pages.append(page(3, opener("Pre-session notes", "Before you", "land.", "Six things to know before you touch down in Bangkok.") + f'<div class="tips">{tips}</div>'))

hoods = "".join(f'<div class="hood"><div><h2>{e(n)}</h2><p class="kick">{e(k)}</p></div><p class="desc">{e(d)}</p></div>' for n, k, d in HOODS)
pages.append(page(4, '<div class="band" style="background-image:url(img/street.jpg)"><span class="cap">Bangkok after dark</span></div>'
                  + opener("The city", "Bangkok,", "decoded.", "A city of neighbourhoods that feel like different cities. Here's where the trip takes you.") + f'<div class="hoods">{hoods}</div>'))

sched = []
for d in DAYS:
    items = []
    for i, (t, act, _picks) in enumerate(d["rows"]):
        items.append(f'<li class="{"main" if i == d["main"] else ""}"><span class="t">{e(t)}</span><span>{e(strip_tags(act))}</span></li>')
    sched.append(f'''<div class="sday"><div class="hd"><b>Day {d["n"]}</b><span>{e(d["date"])}</span></div>
<p class="nm">{e(d["name"])}</p><ol>{"".join(items)}</ol></div>''')
pages.append(page(5, opener("Day by day", "Treatment", "schedule.", "Four days, two kinds of session: the days are for the food, the nights are the treatment. Every venue in the schedule has its own page in this guide.")
                  + f'<div class="sched">{"".join(sched)}</div>', "dark"))

pages.append(page(6, opener("Restaurants", "Where to", "eat.", "The tables, counters and street-food roads in your schedule.", "6 picks · Day 1 to Day 3") + cards(EAT[:2], 1)))
pages.append(page(7, cards(EAT[2:], 3)))

day_items = [(n, a, l, DAYTIME_DESC.get(n, ""), w, "By day") for n, a, l, w in DAYTIME]
shops = "".join(f'<div><b>{e(n)}</b><span>{e(s)}</span></div>' for n, s in SHOPS)
pages.append(page(8, opener("Cafés, coffee & listening", "By", "day.", "Day 2 morning in Song Wat and Talat Noi, plus the Khao Yai coffee stop.")
                  + cards(day_items[:6], 1, three=True)))
pages.append(page(9, cards(day_items[6:], 7, three=True)
                  + f'<div class="shops"><span class="k">Shop the street</span>{shops}</div>'
                  + opener("Bars", "After", "dark.", "The nights are the treatment. Every bar on the routes, grouped by night and neighbourhood.", "19 bars · Chinatown · Sukhumvit · Sathorn · Vinyl").replace('class="opener"', 'class="opener" style="margin-top:9mm"'),
                  "dark"))
pages.append(page(10, cards(BARS[0:4], 1), "dark"))
pages.append(page(11, cards(BARS[4:8], 5), "dark"))
pages.append(page(12, cards(BARS[8:12], 9), "dark"))
pages.append(page(13, cards(BARS[12:16], 13), "dark"))
pages.append(page(14, cards(BARS[16:19], 17)
                  + '''<div class="night"><p class="eyebrow">How to do a Bangkok bar night</p><ol>
<li><span class="t">19:00</span><span>First drink somewhere serious — Messenger Service sets the tone</span></li>
<li><span class="t">20:00</span><span>Dinner, then a short rest. Nobody peaks at 9pm</span></li>
<li><span class="t">22:00</span><span>Pick one neighbourhood and stay in it: Sukhumvit, Chinatown or Sathorn</span></li>
<li><span class="t">01:00</span><span>One listening bar to land the night</span></li></ol></div>''', "dark"))

logi = "".join(f'<div class="logi"><h3>{e(t)}</h3><p>{e(b)}</p></div>' for t, b in LOGISTICS)
pages.append(page(15, opener("Logistics", "On the", "ground.", "Arrival, transport, money and data. The practical bit, so the rest can be anything but.")
                  + f'<div class="logis">{logi}</div>'
                  + '<aside class="contact"><p class="eyebrow">Your DAYS lead</p><p>Your DAYS trip lead is on WhatsApp the whole way. If anything goes sideways — hotel, bookings, transport, a bar that\'s closed — that\'s your first call.</p></aside>'))

pages.append('''<section class="page closing">
  <img class="cover-mark" src="img/days-champ.png" alt="DAYS">
  <div class="letter"><p class="eyebrow" style="color:var(--champ)">Discharge notes</p>
    <p class="big">You didn't book this trip to tick a box. You booked it because some years need a group chat, and this one needed Bangkok.</p>
    <p>We built this guide so you spend zero time figuring out where to eat, drink or be — and all of it doing exactly that, with your girls. The rest is yours.</p></div>
  <div class="stamp">Discharged<small>Prognosis: excellent</small></div>
  <p class="sign">DAYS · Jakarta · New Year's 2026 &nbsp;·&nbsp; talkaboutdays.com</p>
</section>''')

css = (HERE / "handbook.css").read_text()
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Girls Therapy — After Dark: Bangkok (handbook)</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,500..800&family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..800;1,6..96,400..800&family=DM+Sans:opsz,wght@9..40,400..600&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style></head>
<body>{"".join(pages)}</body></html>'''
(HERE / "handbook.html").write_text(html)
print("wrote handbook.html,", len(pages), "pages")
if venue_missing:
    print(f"{len(venue_missing)} venue photos missing — add these to img/venues/:")
    for s in venue_missing:
        print("  " + s + ".jpg")
