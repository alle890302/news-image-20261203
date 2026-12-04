#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261203.

"THE WORLD IN ONE DAY — Thursday 3 December 2026": 46 dated stories,
10 regions, 24 fields. Cream paper, dark navy masthead, red + blue
accents, flat vector-style scenes drawn in PIL code (not photos).

VERIFIED STORY LIST (re-researched live 4 Dec 2026, 2+ reputable sources
each; every story was reported, decided or followed up on Thu 3 Dec 2026;
chips give the day of the underlying event where it differs):
 1 Kim ends Beijing visit, heads home (BBC/Reuters/KCNA) — China FM
   confirmed on 3 Dec the visit had ended; Kim left Tianjin by train Thu.
 2 UN presses states to act on Lebanon war-crimes findings (OHCHR/Reuters)
   — report itself published 1 Dec; 3 Dec = UN call to action + reactions.
   60 villages razed, 23,000 homes (OHCHR).
 3 Kyiv mall hit, 4 killed Thu; 5 killed in the capital that day; 25 dead
   across Ukraine in WEDNESDAY's strikes (Reuters/BBC/Guardian) — missile
   hit the Oasis centre, Obolon, Thu morning; German embassy damaged in
   Wed strikes; Berlin summoned Russia's envoy Thu.
 4 Hormuz: LNG carrier Glasgow hit by an unknown projectile Wed, named
   Thu; crew safe (Reuters/UKMTO/India shipping minister) — IRGC claims
   3 tankers hit mines Tue + 2 more Tue night = 5, none named or
   independently confirmed (CLAIM); Brent $96.20 Wed morning, closed
   Wed $95.33, ~$95.50 early Thu.
 5 Epstein files bill: White House won't say if Trump signs (CNN/WSJ) —
   Senate passed it by unanimous consent WED 2 Dec; House 419-4 Tue 1 Dec.
   3 Dec news = the White House non-commitment.
 6 Gukesh-Sindarov Game 8 drawn, 41 moves; Sindarov leads 5-3
   (Chess.com/FIDE) — played Thu 3 Dec in Geneva; first to 7.5 wins.
 7 Bitcoin crashes to a two-year low, down as much as 14% (Reuters) —
   after the NSA + Big Tech urged an urgent move to post-quantum crypto.
 8 November first month ever past +2C (Copernicus/WMO) — Nov averaged
   +2.05C vs pre-industrial; WMO (3 Dec): strongest El Nino on record.
 9 EU boards 'shadow fleet' tanker Soufia 1 off Oman (EUNAVFOR/BBC) —
   boarding Tue 1 Dec, first in the Indian Ocean; reported Thu 3 Dec.
10 Rajya Sabha clears delimitation bills (Parliament/The Hindu) —
    3 Dec; Lok Sabha passed them 363-166 Tue; seats would rise to 850.
11 Second storm floods Gaza tents (Save the Children/UN) — 20,000+ tents
    flooded/damaged; 200,000 children at extreme flood risk; 23 children
    dead in two months (disease, flooding, cold, strikes).
12 Record storm floods Southern California (Fox/NWS) — storm Tue 2 Dec;
    3 Dec = aftermath: 10+ in rain in places, 200+ rescued, 1 presumed dead.
13 Cape Town parlour fraud: 122 bodies (Cape Times/SAPS) — total confirmed
    Wed 2 Dec; 3 Dec = funeral director's call for action + bail coverage.
14 Bargny mourns; boat toll put at 224 (BBC) — 395 aboard, 171 survived,
    per a Bargny mayor's-office official; neither government has confirmed.
15 Taybeh churches reject Israel's repair cash; EU bishops condemn
    (COMECE/Semblen) — attacks overnight 30 Nov-1 Dec; 3 Dec = the rejection.
16 Trump: Iran 'possibly' used Starlink on US troops (WaPo/CNN) —
    WaPo report 28 Nov; 3 Dec = Trump's remark. SpaceX/Pentagon deny.
17 Pentagon confirms China space-weapon test (Reuters/Le Monde) —
    confirmed Wed 2 Dec; test late Oct in low-Earth orbit; China silent.
18 Bougainville vows to fight on after PNG says no, 81-25 (Reuters) —
    vote Wed 2 Dec; 3 Dec = President Toroama's response.
19 Hokkaido snow grounds 70+ flights (ANA/Hokkaido Shimbun) — Thu 3 Dec;
    up to 30 cm forecast in east Hokkaido.
20 Salesforce -10% on weak outlook; Huang faces Senate (WSJ) — premarket
    Thu 3 Dec; Nvidia -3.16% Wed on China-chip testimony.
21 Army review: radars missed drone in Kuwait attack that killed 6 (AP)
    — review obtained by AP, reported Thu 3 Dec; attack 1 Mar 2026.
22 Nvidia chips trained satellite AI that eyed US bases (CNBC) —
    documents reviewed by CNBC, reported Thu 3 Dec.
23 Eisenkot back on track to unseat Netanyahu (Just Security) — Thu 3 Dec.
24 Denmark and France sign nuclear-deterrence pact (Just Security) — Thu.
25 Nobel Peace Prize chief Frydnes removed (Just Security) — Thu 3 Dec.
26 Nepal declares 3,915 missing in August floods dead (Nepal govt) — Thu.
27 Houthi debris wounds 4 in Riyadh; 4 children killed in Yemen
    (Al Jazeera) — Thu 3 Dec.
28 South Sudan parties threaten election boycott (NNN) — Thu 3 Dec.
29 Rwanda rolls out twice-yearly HIV prevention shot (NNN) — Thu 3 Dec.
30 Australia approves biggest NSW coalmine expansion (NNN) — Thu 3 Dec.
31 Supreme Court sceptical of AR-15 bans (AP) — Thu 3 Dec.
32 NSA urges urgent switch to post-quantum encryption (NSA) — Thu 3 Dec.
33 Google launches Gemini 4 Live (Google) — Thu 3 Dec.
34 Europa Clipper slingshots past Earth to Jupiter (NASA) — Thu 3 Dec.
35 Canada takes export-permit system offline after AI hack (Ottawa) — Thu.
36 RCMP raids BC home over N. Korean 'laptop farm' (RCMP) — Thu 3 Dec.
37 Perplexity catches autonomous AI hacker stealing tokens — Thu 3 Dec.
38 Spotify Wrapped: Bad Bunny tops chart a 5th time (Spotify) — Thu.
39 Oxford word of the year 'slopaganda', use up 1,300% (OUP) —
    announced Tue 1 Dec; still the week's culture story.
40 Pantone's 2027 colour 'Aqua Splash' goes on show in Miami (Pantone)
    — named 1 Dec; exhibition 3 Dec.
41 Tributes pour in for Buffett, 96, and Caine, 93 (AP/BBC) — both died
    Tue 1 Dec; 3 Dec = the tributes.
42 Myanmar bus-crash families plan to sue school (AP/local media) —
    crash Sun 29 Nov, 24 dead; lawsuit plan reported around 1-3 Dec.
43 MSF condemns Gaza clinic strike that killed two staff (MSF) —
    strike Fri 28 Nov; condemnation covered again 3 Dec.
44 Estonia's Russia border stays shut (ERR/Euronews) — closed 1 Dec;
    3 Dec = closure holding, minister urges neighbours to follow.
45 US Treasury cuts off Pakistani bank's UAE branches (Treasury) —
    announced Wed 2 Dec, over Iran sanctions evasion.
46 Trump calls Schumer to congratulate; floats food rules (AP) — Thu.

DROPPED / EXCLUDED (see DATE CHECK box on the image):
- Alaska 7.5 quake (29-30 Nov) and Mexico 6.8 quake (30 Nov): not 3 Dec.
- Buffett / Caine deaths (1 Dec): only the tributes are 3 Dec news.
- Kim's ARRIVAL in Beijing (1 Dec): 3 Dec news is the departure.
- China space-weapon test first reported 1 Dec; Pentagon confirmation 2 Dec.
- UN Lebanon report published 1 Dec; 3 Dec news is the follow-up.
- Gukesh Game 7 (2 Dec): 3 Dec news is Game 8.
- Mauritania sinking first reported 2 Dec: 3 Dec news is the toll/mourning.
- OpenAI countersues Apple: filed 27 Nov, reported 1 Dec — not 3 Dec.
- Air Force Cloud One breach: first reported 27 Nov — not 3 Dec.
- MSF Gaza clinic strike itself 28 Nov; Myanmar bus crash 29 Nov;
  slopaganda / Pantone named 1 Dec — all kept only as dated follow-ups.
- India GDP 7.9% (released 30 Nov), IND-NZ Test drawn (1 Dec),
  Lok Sabha delimitation vote (1 Dec), Sensex fall (1 Dec): not 3 Dec.
  Only the Rajya Sabha approval (3 Dec) is used.
- RBI decides 4 Dec; Fed 9 Dec: not yet, excluded.
- Fringe/conspiracy sources (e.g. disclosurenews.it) excluded entirely.

Verification tags: OFFICIAL = an authority's own word/count; CONFIRMED =
two or more outlets; REPORTED = one outlet/monitor; CLAIM = one side's
word, unverified. Chips: WED/TUE/etc = day of the underlying event where
it differs from Thursday 3 Dec (UTC).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)
NAVY = (20, 33, 61)
NAVY2 = (30, 48, 88)
RED = (179, 18, 46)
BLUE = (29, 78, 137)
INK = (26, 26, 26)
GREY = (74, 74, 68)
CARD = (255, 255, 255)
BORDER = (216, 210, 192)
LIGHTBLUE = (220, 233, 242)
LIGHTGREEN = (217, 232, 201)
SAND = (232, 220, 192)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(SANS, size)


def wrap(d, text, f, max_w):
    """Word-wrap text to lines that fit max_w; never splits a word."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, path, size, max_w, max_lines, min_size=10):
    """Shrink font until text wraps to <= max_lines lines; returns (lines, f)."""
    s = size
    while s >= min_size:
        f = font(path, s)
        lines = wrap(d, text, f, max_w)
        if len(lines) <= max_lines:
            return lines, f
        s -= 1
    f = font(path, min_size)
    lines = wrap(d, text, f, max_w)
    while len(lines) > max_lines:
        lines = lines[:-1]
    return lines, f


def fit_one_line(d, text, path, size, max_w, min_size=9):
    """One line that fits: shrink font, then cut at a word boundary + ellipsis."""
    s = size
    while s >= min_size:
        f = font(path, s)
        if d.textlength(text, font=f) <= max_w:
            return text, f
        s -= 1
    f = font(path, min_size)
    words = text.split()
    out = ""
    for w_ in words:
        t = (out + " " + w_).strip()
        if d.textlength(t + " ...", font=f) <= max_w:
            out = t
        else:
            break
    return (out + " ...") if out else text[:12] + " ...", f


TAG_STYLE = {
    "OFFICIAL": ((30, 122, 52), (223, 242, 227)),
    "CONFIRMED": ((29, 78, 137), (220, 232, 245)),
    "REPORTED": ((90, 90, 90), (232, 232, 232)),
    "CLAIM": ((180, 83, 9), (253, 232, 200)),
}


def draw_tag(d, x, y, tag, size=10):
    fg, bg = TAG_STYLE[tag]
    f = font(SANS_B, size)
    tw = d.textlength(tag, font=f)
    pad = 5
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + size + 7],
                        radius=3, fill=bg, outline=fg, width=1)
    d.text((x + pad, y + 3), tag, font=f, fill=fg)
    return x + tw + pad * 2


def draw_badge(d, x, y, n, r=11, fill=RED):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=2)
    f = font(SANS_B, 13 if n < 10 else 11)
    t = str(n)
    d.text((x - d.textlength(t, font=f) / 2, y - 7 if n < 10 else y - 6),
           t, font=f, fill=(255, 255, 255))


def draw_chip(d, x, y, chip):
    f = font(SANS_B, 9)
    tw = d.textlength(chip, font=f)
    d.rounded_rectangle([x, y, x + tw + 8, y + 13], radius=3, fill=NAVY)
    d.text((x + 4, y + 2), chip, font=f, fill=(255, 255, 255))
    return x + tw + 8


# ---------------------------------------------------------------- data
STATS = [
    ("224", "MIGRANT BOAT TOLL, MAURITANIA"),
    ("$96", "BRENT CRUDE, NEAR"),
    ("-14%", "BITCOIN'S DAY"),
    ("+2.05\u00b0C", "NOVEMBER VS PRE-INDUSTRIAL"),
    ("5\u20133", "SINDAROV LEADS GUKESH"),
    ("122", "BODIES, CAPE TOWN PARLOUR"),
]

REGIONS = [
    ("E. ASIA", 2), ("MIDDLE EAST", 9), ("EUROPE", 5), ("USA", 7),
    ("CANADA", 2), ("S. ASIA", 2), ("AFRICA", 4), ("OCEANIA", 2),
    ("S.E. ASIA", 1), ("GLOBAL", 12),
]

UTC_STRIP = [
    ("OVERNIGHT", "Glasgow named in Hormuz strike"),
    ("MORNING", "Kyiv mall strike kills 4"),
    ("MIDDAY", "Kim leaves Tianjin by train"),
    ("AFTERNOON", "White House silent on Epstein"),
    ("EVENING", "Game 8 drawn in Geneva"),
    ("TONIGHT", "Bitcoin sinks to 2-year low"),
]

TOP3 = [
    dict(n=1, scene="kim", tag="CONFIRMED", chip=None,
         kicker="EAST ASIA \u00b7 CHINA \u2014 DIPLOMACY",
         headline="Kim ends his first state visit to China and heads home",
         deck="China says the visit ended Thursday; Kim toured Tianjin, "
              "then took his train home \u2014 the first since 1982.",
         stat="44 YEARS", statlabel="SINCE THE LAST STATE VISIT",
         why="WHY IT MATTERS: Xi and Kim pledged closer ties as Beijing "
             "drops denuclearisation talk.",
         source="BBC \u00b7 Reuters \u00b7 KCNA"),
    dict(n=2, scene="un", tag="OFFICIAL", chip=None,
         kicker="MIDDLE EAST \u00b7 LEBANON \u2014 HUMAN RIGHTS",
         headline="UN presses states to act on Lebanon war-crimes findings",
         deck="The rights office cites reasonable grounds Israel committed "
              "war crimes \u2014 and Hezbollah attacks too.",
         stat="60 VILLAGES", statlabel="RAZED, SAYS THE UN REPORT",
         why="WHY IT MATTERS: First UN call for accountability since the "
             "1 Dec report; Israel rejects it.",
         source="OHCHR \u00b7 Reuters"),
    dict(n=3, scene="kyiv", tag="CONFIRMED", chip="WED",
         kicker="EUROPE \u00b7 UKRAINE \u2014 WAR",
         headline="Kyiv mall hit on a third day of strikes; 4 killed",
         deck="A missile hit the Oasis centre in Obolon; 4 killed. "
              "Wednesday's toll across Ukraine: 25 dead.",
         stat="5 KILLED", statlabel="KYIV ON THURSDAY",
         why="WHY IT MATTERS: Daytime strikes on the capital are now a "
             "daily pattern.",
         source="Reuters \u00b7 Kyiv mayor"),
]

SMALL = [
    dict(n=4, scene="hormuz", tag="REPORTED", chip="WED",
         kicker="MIDDLE EAST \u00b7 HORMUZ \u2014 ENERGY",
         headline="LNG carrier Glasgow hit in Hormuz; Brent nears $96",
         summary="Glasgow was hit by an unknown projectile Wed; crew safe. "
                 "IRGC mine claims unconfirmed.",
         source="Reuters \u00b7 UKMTO"),
    dict(n=5, scene="epstein", tag="CONFIRMED", chip="WED",
         kicker="USA \u00b7 WASHINGTON \u2014 JUSTICE",
         headline="Epstein bill on Trump's desk; will he sign?",
         summary="Senate passed it by unanimous consent Wed; House 419\u20134 "
                 "Tue. Survivors could sue the DOJ.",
         source="CNN \u00b7 WSJ"),
    dict(n=6, scene="chess", tag="OFFICIAL", chip=None,
         kicker="GLOBAL \u00b7 GENEVA \u2014 SPORT",
         headline="Game 8 drawn; Sindarov still leads Gukesh 5\u20133",
         summary="Gukesh, with White, found nothing in 41 moves. Six games "
                 "left; first to 7\u00bd wins.",
         source="Chess.com \u00b7 FIDE"),
    dict(n=7, scene="bitcoin", tag="CONFIRMED", chip=None,
         kicker="GLOBAL \u00b7 MARKETS",
         headline="Bitcoin crashes to a two-year low",
         summary="Down as much as 14% after the NSA and Big Tech urged an "
                 "urgent move to post-quantum encryption.",
         source="Reuters \u00b7 Newsquawk"),
    dict(n=8, scene="climate", tag="OFFICIAL", chip=None,
         kicker="GLOBAL \u00b7 CLIMATE",
         headline="November: first month ever past +2\u00b0C",
         summary="Copernicus: November averaged 2.05\u00b0C above "
                 "pre-industrial. WMO: the strongest El Ni\u00f1o on record.",
         source="Copernicus \u00b7 WMO"),
    dict(n=9, scene="soufia", tag="OFFICIAL", chip="TUE",
         kicker="MIDDLE EAST \u00b7 OMAN \u2014 SANCTIONS",
         headline="EU boards 'shadow fleet' tanker off Oman",
         summary="Spanish commandos boarded the Soufia 1 on Tue; she sailed "
                 "flagless \u2014 a first in the Indian Ocean.",
         source="EUNAVFOR \u00b7 BBC"),
    dict(n=10, scene="india", tag="OFFICIAL", chip="TUE",
         kicker="S. ASIA \u00b7 NEW DELHI \u2014 POLITICS",
         headline="Rajya Sabha clears bills to redraw India's map",
         summary="Seats would rise to 850; a 33% women's quota is set. "
                 "Lok Sabha passed the bills 363\u2013166 Tue.",
         source="Parliament \u00b7 The Hindu"),
    dict(n=11, scene="gaza", tag="REPORTED", chip=None,
         kicker="MIDDLE EAST \u00b7 GAZA \u2014 HUMANITARIAN",
         headline="Second storm floods Gaza's tents",
         summary="20,000+ tents flooded or damaged; 200,000 children at "
                 "extreme flood risk, Save the Children says.",
         source="Save the Children \u00b7 UN"),
    dict(n=12, scene="socal", tag="CONFIRMED", chip="TUE",
         kicker="USA \u00b7 CALIFORNIA \u2014 WEATHER",
         headline="Record storm floods Southern California",
         summary="10+ in of rain in places; 200+ rescued. One man, 72, "
                 "presumed dead in Ventura County.",
         source="Fox Weather \u00b7 NWS"),
    dict(n=13, scene="capetown", tag="CONFIRMED", chip="WED",
         kicker="AFRICA \u00b7 CAPE TOWN \u2014 CRIME",
         headline="122 bodies in a funeral-parlour fraud probe",
         summary="Families got wood ash and fake cremation papers, police "
                 "say. One owner arrested; 30 identified.",
         source="Cape Times \u00b7 SAPS"),
]

TAIL = [
    (14, "Bargny mourns; toll put at 224", "BBC", None),
    (15, "Taybeh rejects repair cash", "COMECE", None),
    (16, "Trump: Iran 'possibly' used Starlink", "WaPo", None),
    (17, "China space test", "Reuters", "WED"),
    (18, "Bougainville vows to fight", "Reuters", "WED"),
    (19, "Hokkaido snow grounds 70+ flights", "ANA", None),
    (20, "Salesforce \u221210%, Huang in Senate", "WSJ", None),
    (21, "Army: radars missed Kuwait drone", "AP", None),
    (22, "Nvidia chips trained Iran satellite AI", "CNBC", None),
    (23, "Eisenkot back on track", "Just Security", None),
    (24, "Denmark, France sign pact", "Just Security", None),
    (25, "Nobel chief Frydnes removed", "Just Security", None),
    (26, "Nepal: 3,915 missing dead", "Nepal govt", None),
    (27, "Houthi debris wounds 4", "Al Jazeera", None),
    (28, "S. Sudan parties threaten boycott", "NNN", None),
    (29, "Rwanda's twice-yearly HIV shot", "NNN", None),
    (30, "Australia OKs record coalmine plan", "NNN", None),
    (31, "Supreme Court sceptical of AR-15 bans", "AP", None),
    (32, "NSA: switch to post-quantum crypto", "NSA", None),
    (33, "Google launches Gemini 4 Live", "Google", None),
    (34, "Europa Clipper flies past Earth", "NASA", None),
    (35, "Canada export system offline", "Ottawa", None),
    (36, "RCMP raids BC 'laptop farm' home", "RCMP", None),
    (37, "Perplexity catches AI hacker", "Perplexity", None),
    (38, "Bad Bunny tops Spotify Wrapped", "Spotify", None),
    (39, "Oxford word: 'slopaganda'", "OUP", "TUE"),
    (40, "Pantone 'Aqua Splash'", "Pantone", "TUE"),
    (41, "Tributes for Buffett, Caine", "AP", "DIED TUE"),
    (42, "Myanmar families sue school", "AP", "29 NOV"),
    (43, "MSF condemns clinic strike", "MSF", "28 NOV"),
    (44, "Estonia border stays shut", "ERR", "1 DEC"),
    (45, "US cuts off Pakistani bank", "Treasury", "WED"),
    (46, "Trump calls Schumer to congratulate", "AP", None),
]

PINS = [
    (1, 116.4, 39.9, "BEIJING \u2014 KIM HEADS HOME"),
    (2, 35.5, 33.9, "BEIRUT \u2014 UN WAR CRIMES"),
    (3, 30.5, 50.4, "KYIV \u2014 MALL HIT"),
    (4, 56.5, 26.5, "HORMUZ \u2014 GLASGOW HIT"),
    (5, -77.0, 38.9, "WASHINGTON \u2014 EPSTEIN BILL"),
    (6, 6.1, 46.2, "GENEVA \u2014 GAME 8 DRAW"),
    (7, -74.0, 40.7, "NEW YORK \u2014 BITCOIN CRASH"),
    (8, -0.1, 51.5, "LONDON \u2014 +2\u00b0C RECORD"),
    (9, 58.5, 23.5, "OMAN \u2014 SHADOW FLEET"),
    (10, 77.2, 28.6, "NEW DELHI \u2014 DELIMITATION"),
    (11, 34.5, 31.5, "GAZA \u2014 STORM FLOODS"),
    (12, -118.2, 34.1, "LOS ANGELES \u2014 FLOOD"),
    (13, 18.4, -33.9, "CAPE TOWN \u2014 122 BODIES"),
]

DATE_CHECK = ("DATE CHECK \u2014 LEFT OUT ON PURPOSE: Buffett died 1 Dec "
    "(today: the tributes) \u00b7 Caine died 1 Dec \u00b7 Alaska quake "
    "29\u201330 Nov \u00b7 Mexico quake 30 Nov \u00b7 China space test reported "
    "1 Dec \u00b7 UN report published 1 Dec \u00b7 Kim arrived 1 Dec "
    "(today: he heads home) \u00b7 Game 7 on 2 Dec (today: Game 8) \u00b7 "
    "OpenAI\u2013Apple suit filed 27 Nov \u00b7 Cloud One breach 27 Nov \u00b7 "
    "NOT YET: RBI 4 Dec \u00b7 Fed 9 Dec.")


# ---------------------------------------------------------------- scenes
def _sky(d, x, y, w, h, top, bot):
    d.rectangle([x, y, x + w, y + h], fill=top)
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=bot)


def _sun(d, x, y, r, c=(255, 200, 60)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)


def paint_scene(d, key, x, y, w, h):
    """Flat vector-style drawn scene for one story, in the box (x,y,w,h)."""
    if key == "kim":
        _sky(d, x, y, w, h, (168, 208, 232), (120, 170, 120))
        d.polygon([(x, y + h), (x + w * 0.25, y + h * 0.35),
                   (x + w * 0.45, y + h), (x + w * 0.7, y + h * 0.3),
                   (x + w * 0.9, y + h), (x + w, y + h)], fill=(90, 130, 90))
        d.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.38, y + h * 0.72],
                    fill=(240, 235, 220))
        d.polygon([(x + w * 0.05, y + h * 0.42), (x + w * 0.23, y + h * 0.28),
                   (x + w * 0.41, y + h * 0.42)], fill=(179, 18, 46))
        d.rectangle([x + w * 0.55, y + h * 0.55, x + w * 0.94, y + h * 0.78],
                    fill=(30, 110, 60))
        for i in range(5):
            wx = x + w * (0.58 + i * 0.07)
            d.rectangle([wx, y + h * 0.60, wx + w * 0.045, y + h * 0.70],
                        fill=(255, 240, 180))
        d.rectangle([x, y + h * 0.78, x + w, y + h * 0.84], fill=(60, 60, 60))
        for i in range(6):
            d.line([x + w * i / 5, y + h * 0.84, x + w * i / 5, y + h],
                   fill=(60, 60, 60), width=2)
    elif key == "un":
        _sky(d, x, y, w, h, (190, 215, 235), (210, 220, 225))
        d.rectangle([x + w * 0.12, y + h * 0.18, x + w * 0.55, y + h * 0.85],
                    fill=(140, 175, 205))
        for r in range(4):
            for c in range(3):
                d.rectangle([x + w * (0.16 + c * 0.13),
                             y + h * (0.24 + r * 0.14),
                             x + w * (0.24 + c * 0.13),
                             y + h * (0.32 + r * 0.14)],
                            fill=(220, 235, 245))
        d.line([x + w * 0.335, y + h * 0.18, x + w * 0.335, y + h * 0.06],
               fill=NAVY, width=2)
        d.rectangle([x + w * 0.335, y + h * 0.06, x + w * 0.42, y + h * 0.13],
                    fill=(40, 90, 160))
        d.rectangle([x + w * 0.60, y + h * 0.30, x + w * 0.92, y + h * 0.85],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        d.ellipse([x + w * 0.68, y + h * 0.36, x + w * 0.84, y + h * 0.52],
                  outline=BLUE, width=3)
        d.ellipse([x + w * 0.73, y + h * 0.41, x + w * 0.79, y + h * 0.47],
                  fill=BLUE)
        for i in range(3):
            d.line([x + w * 0.64, y + h * (0.60 + i * 0.08),
                    x + w * 0.88, y + h * (0.60 + i * 0.08)],
                   fill=(120, 120, 120), width=2)
    elif key == "kyiv":
        _sky(d, x, y, w, h, (18, 24, 52), (40, 48, 80))
        for sx, sy in [(0.15, 0.2), (0.4, 0.12), (0.65, 0.25), (0.85, 0.15)]:
            d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                       y + h * sy + 2], fill=(255, 255, 255))
        d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.22, y + h * 0.85],
                    fill=(70, 75, 100))
        d.rectangle([x + w * 0.28, y + h * 0.35, x + w * 0.44, y + h * 0.85],
                    fill=(85, 90, 120))
        d.ellipse([x + w * 0.30, y + h * 0.25, x + w * 0.42, y + h * 0.37],
                  fill=(120, 125, 150))
        d.rectangle([x + w * 0.55, y + h * 0.55, x + w * 0.75, y + h * 0.85],
                    fill=(70, 75, 100))
        cx, cy = x + w * 0.80, y + h * 0.30
        for ang in range(0, 360, 30):
            import math
            r1, r2 = min(w * 0.04, h * 0.10), min(w * 0.13, h * 0.30)
            d.line([cx + r1 * math.cos(math.radians(ang)),
                    cy + r1 * math.sin(math.radians(ang)),
                    cx + r2 * math.cos(math.radians(ang)),
                    cy + r2 * math.sin(math.radians(ang))],
                   fill=(255, 150, 40), width=4)
        d.ellipse([cx - w * 0.05, cy - w * 0.05, cx + w * 0.05, cy + w * 0.05],
                  fill=(255, 200, 60))
        d.ellipse([cx - w * 0.02, cy + h * 0.10, cx + w * 0.08, cy + h * 0.22],
                  fill=(120, 120, 130))
        d.ellipse([cx - w * 0.10, cy + h * 0.14, cx - w * 0.01, cy + h * 0.26],
                  fill=(100, 100, 110))
        d.rectangle([x, y + h * 0.85, x + w, y + h], fill=(25, 25, 35))
    elif key == "hormuz":
        _sky(d, x, y, w, h, (200, 225, 240), (60, 120, 160))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 100, 140))
        d.rectangle([x + w * 0.10, y + h * 0.42, x + w * 0.75, y + h * 0.62],
                    fill=(120, 60, 40))
        d.rectangle([x + w * 0.62, y + h * 0.22, x + w * 0.72, y + h * 0.42],
                    fill=(150, 150, 150))
        d.rectangle([x + w * 0.78, y + h * 0.30, x + w * 0.84, y + h * 0.62],
                    fill=(255, 255, 255))
        d.polygon([(x + w * 0.18, y + h * 0.42), (x + w * 0.26, y + h * 0.15),
                   (x + w * 0.34, y + h * 0.42)], fill=(255, 140, 30))
        d.polygon([(x + w * 0.30, y + h * 0.42), (x + w * 0.38, y + h * 0.20),
                   (x + w * 0.46, y + h * 0.42)], fill=(255, 200, 60))
        for i in range(3):
            d.arc([x + w * (0.05 + i * 0.3), y + h * 0.72,
                   x + w * (0.25 + i * 0.3), y + h * 0.95],
                  0, 180, fill=(200, 230, 245), width=3)
    elif key == "epstein":
        _sky(d, x, y, w, h, (200, 215, 235), (230, 230, 225))
        d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.90, y + h * 0.85],
                    fill=(240, 240, 235))
        d.ellipse([x + w * 0.38, y + h * 0.18, x + w * 0.62, y + h * 0.55],
                  fill=(220, 225, 230), outline=NAVY, width=2)
        d.rectangle([x + w * 0.47, y + h * 0.10, x + w * 0.53, y + h * 0.22],
                    fill=NAVY)
        d.rectangle([x + w * 0.16, y + h * 0.60, x + w * 0.34, y + h * 0.80],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        d.rectangle([x + w * 0.66, y + h * 0.60, x + w * 0.84, y + h * 0.80],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        for i in range(3):
            d.line([x + w * 0.19, y + h * (0.65 + i * 0.05),
                    x + w * 0.31, y + h * (0.65 + i * 0.05)],
                   fill=GREY, width=2)
            d.line([x + w * 0.69, y + h * (0.65 + i * 0.05),
                    x + w * 0.81, y + h * (0.65 + i * 0.05)],
                   fill=GREY, width=2)
        d.rectangle([x + w * 0.38, y + h * 0.62, x + w * 0.62, y + h * 0.78],
                    fill=(179, 18, 46))
        f = font(SANS_B, max(10, int(h * 0.14)))
        d.text((x + w * 0.40, y + h * 0.66), "FILE", font=f, fill=(255, 255, 255))
    elif key == "chess":
        d.rectangle([x, y, x + w, y + h], fill=(245, 235, 210))
        sq = min(w / 8, h / 4)
        bw, bh = sq * 8, sq * 4
        bx, by = x + 6, y + (h - bh) / 2
        d.rectangle([bx, by, bx + bw, by + bh], fill=(240, 220, 180),
                    outline=(60, 50, 40), width=2)
        for r in range(4):
            for c in range(8):
                if (r + c) % 2 == 0:
                    d.rectangle([bx + c * sq, by + r * sq,
                                 bx + (c + 1) * sq, by + (r + 1) * sq],
                                fill=(60, 50, 40))
        kx = bx + bw + 14
        d.ellipse([kx, y + h * 0.30, kx + w * 0.13, y + h * 0.75],
                  fill=(255, 255, 255), outline=NAVY, width=3)
        d.rectangle([kx + w * 0.03, y + h * 0.18, kx + w * 0.10, y + h * 0.32],
                    fill=(255, 255, 255), outline=NAVY, width=3)
        d.polygon([(kx + w * 0.015, y + h * 0.18),
                   (kx + w * 0.065, y + h * 0.08),
                   (kx + w * 0.115, y + h * 0.18)], fill=(255, 255, 255),
                  outline=NAVY)
        d.ellipse([kx + w * 0.16, y + h * 0.45, kx + w * 0.27, y + h * 0.75],
                  fill=NAVY)
        d.rectangle([kx + w * 0.185, y + h * 0.35, kx + w * 0.245,
                     y + h * 0.47], fill=NAVY)
        d.polygon([(kx + w * 0.17, y + h * 0.35),
                   (kx + w * 0.215, y + h * 0.26),
                   (kx + w * 0.26, y + h * 0.35)], fill=NAVY)
    elif key == "bitcoin":
        _sky(d, x, y, w, h, (235, 225, 200), (220, 200, 170))
        d.line([x + w * 0.08, y + h * 0.25, x + w * 0.35, y + h * 0.35,
                x + w * 0.55, y + h * 0.30, x + w * 0.85, y + h * 0.70],
               fill=RED, width=4)
        d.polygon([(x + w * 0.85, y + h * 0.70), (x + w * 0.78, y + h * 0.62),
                   (x + w * 0.80, y + h * 0.75)], fill=RED)
        d.ellipse([x + w * 0.12, y + h * 0.45, x + w * 0.48, y + h * 0.95],
                  fill=(247, 147, 26), outline=(180, 100, 0), width=3)
        f = font(SANS_B, max(16, int(h * 0.42)))
        d.text((x + w * 0.22, y + h * 0.52), "B", font=f, fill=(255, 255, 255))
    elif key == "climate":
        _sky(d, x, y, w, h, (255, 230, 180), (255, 200, 140))
        _sun(d, x + w * 0.78, y + h * 0.28, int(h * 0.20))
        d.ellipse([x + w * 0.12, y + h * 0.30, x + w * 0.48, y + h * 0.78],
                  fill=(90, 160, 90), outline=(40, 110, 60), width=3)
        d.arc([x + w * 0.16, y + h * 0.34, x + w * 0.44, y + h * 0.74],
              200, 340, fill=(255, 80, 40), width=4)
        d.rectangle([x + w * 0.60, y + h * 0.35, x + w * 0.66, y + h * 0.80],
                    fill=(255, 255, 255), outline=RED, width=2)
        d.ellipse([x + w * 0.57, y + h * 0.72, x + w * 0.69, y + h * 0.88],
                  fill=RED)
        d.rectangle([x + w * 0.615, y + h * 0.45, x + w * 0.645, y + h * 0.75],
                    fill=RED)
    elif key == "soufia":
        _sky(d, x, y, w, h, (190, 215, 235), (50, 110, 150))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 100, 140))
        d.rectangle([x + w * 0.12, y + h * 0.45, x + w * 0.80, y + h * 0.62],
                    fill=(90, 90, 90))
        d.rectangle([x + w * 0.60, y + h * 0.25, x + w * 0.68, y + h * 0.45],
                    fill=(200, 200, 200))
        d.line([x + w * 0.64, y + h * 0.25, x + w * 0.64, y + h * 0.10],
               fill=(60, 60, 60), width=3)
        d.line([x + w * 0.64, y + h * 0.10, x + w * 0.78, y + h * 0.14],
               fill=(255, 255, 255), width=2)
        d.text((x + w * 0.66, y + h * 0.10), "?", font=font(SANS_B, 12),
               fill=RED)
        d.ellipse([x + w * 0.15, y + h * 0.12, x + w * 0.35, y + h * 0.32],
                  fill=(120, 120, 120))
        d.rectangle([x + w * 0.22, y + h * 0.22, x + w * 0.28, y + h * 0.45],
                    fill=(120, 120, 120))
        d.line([x + w * 0.25, y + h * 0.32, x + w * 0.25, y + h * 0.45],
               fill=(60, 60, 60), width=2)
    elif key == "india":
        _sky(d, x, y, w, h, (240, 220, 180), (230, 205, 160))
        d.rectangle([x + w * 0.15, y + h * 0.55, x + w * 0.85, y + h * 0.85],
                    fill=(200, 160, 110))
        d.polygon([(x + w * 0.32, y + h * 0.55), (x + w * 0.50, y + h * 0.30),
                   (x + w * 0.68, y + h * 0.55)], fill=(180, 130, 80))
        for i in range(5):
            d.rectangle([x + w * (0.20 + i * 0.13), y + h * 0.62,
                         x + w * (0.27 + i * 0.13), y + h * 0.80],
                        fill=(255, 245, 220))
        d.ellipse([x + w * 0.47, y + h * 0.38, x + w * 0.53, y + h * 0.44],
                  fill=(255, 255, 255))
        for i in range(6):
            col = RED if i < 3 else BLUE
            d.rectangle([x + w * (0.08 + i * 0.15), y + h * (0.90 - (0.12 + (i % 3) * 0.08)),
                         x + w * (0.18 + i * 0.15), y + h * 0.90], fill=col)
    elif key == "gaza":
        _sky(d, x, y, w, h, (120, 140, 160), (90, 110, 130))
        for i in range(12):
            rx = x + w * (0.05 + (i % 4) * 0.24)
            ry = y + h * (0.05 + (i // 4) * 0.18)
            d.line([rx, ry, rx - 3, ry + 12], fill=(180, 200, 220), width=2)
        d.polygon([(x + w * 0.15, y + h * 0.75), (x + w * 0.35, y + h * 0.40),
                   (x + w * 0.55, y + h * 0.75)], fill=(220, 210, 180))
        d.polygon([(x + w * 0.55, y + h * 0.75), (x + w * 0.72, y + h * 0.45),
                   (x + w * 0.90, y + h * 0.75)], fill=(200, 190, 160))
        d.rectangle([x, y + h * 0.75, x + w, y + h * 0.82],
                    fill=(70, 120, 170))
        d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(60, 90, 120))
    elif key == "socal":
        _sky(d, x, y, w, h, (110, 120, 140), (90, 100, 120))
        for i in range(10):
            rx = x + w * (0.05 + (i % 5) * 0.2)
            ry = y + h * (0.05 + (i // 5) * 0.2)
            d.line([rx, ry, rx - 3, ry + 12], fill=(200, 210, 230), width=2)
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(70, 110, 150))
        d.rectangle([x + w * 0.15, y + h * 0.55, x + w * 0.45, y + h * 0.68],
                    fill=(200, 60, 60))
        d.rectangle([x + w * 0.18, y + h * 0.48, x + w * 0.42, y + h * 0.56],
                    fill=(180, 50, 50))
        d.ellipse([x + w * 0.18, y + h * 0.62, x + w * 0.24, y + h * 0.68],
                  fill=(30, 30, 30))
        d.ellipse([x + w * 0.36, y + h * 0.62, x + w * 0.42, y + h * 0.68],
                  fill=(30, 30, 30))
        d.line([x + w * 0.70, y + h * 0.62, x + w * 0.70, y + h * 0.15],
               fill=(90, 70, 50), width=4)
        for a in range(5):
            import math
            d.line([x + w * 0.70, y + h * 0.15,
                    x + w * (0.70 + 0.12 * math.cos(a * 1.2)),
                    y + h * (0.15 + 0.10 * math.sin(a * 1.2))],
                   fill=(60, 120, 60), width=3)
    elif key == "capetown":
        _sky(d, x, y, w, h, (210, 205, 190), (190, 185, 170))
        d.rectangle([x + w * 0.12, y + h * 0.35, x + w * 0.88, y + h * 0.85],
                    fill=(230, 225, 210), outline=NAVY, width=2)
        d.polygon([(x + w * 0.30, y + h * 0.35), (x + w * 0.50, y + h * 0.15),
                   (x + w * 0.70, y + h * 0.35)], fill=NAVY)
        for i in range(4):
            d.rectangle([x + w * (0.18 + i * 0.18), y + h * 0.45,
                         x + w * (0.24 + i * 0.18), y + h * 0.80],
                        fill=(180, 170, 150))
        d.ellipse([x + w * 0.62, y + h * 0.55, x + w * 0.88, y + h * 0.80],
                  outline=NAVY, width=3)
        d.line([x + w * 0.75, y + h * 0.55, x + w * 0.75, y + h * 0.80],
               fill=NAVY, width=3)
        d.line([x + w * 0.62, y + h * 0.68, x + w * 0.88, y + h * 0.68],
               fill=NAVY, width=3)
    elif key == "mauritania":
        _sky(d, x, y, w, h, (200, 220, 235), (60, 120, 160))
        d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(50, 110, 150))
        d.polygon([(x + w * 0.10, y + h * 0.55), (x + w * 0.90, y + h * 0.55),
                   (x + w * 0.80, y + h * 0.72), (x + w * 0.20, y + h * 0.72)],
                  fill=(150, 100, 50))
        d.line([x + w * 0.50, y + h * 0.55, x + w * 0.50, y + h * 0.20],
               fill=(80, 60, 40), width=3)
        d.polygon([(x + w * 0.50, y + h * 0.20), (x + w * 0.50, y + h * 0.45),
                   (x + w * 0.72, y + h * 0.45)], fill=(255, 255, 255))
        for i in range(3):
            d.arc([x + w * (0.05 + i * 0.3), y + h * 0.75,
                   x + w * (0.28 + i * 0.3), y + h * 0.98],
                  0, 180, fill=(200, 230, 245), width=3)
    elif key == "churches":
        _sky(d, x, y, w, h, (230, 220, 200), (210, 200, 180))
        d.rectangle([x + w * 0.15, y + h * 0.45, x + w * 0.85, y + h * 0.85],
                    fill=(235, 225, 200), outline=NAVY, width=2)
        d.polygon([(x + w * 0.35, y + h * 0.45), (x + w * 0.50, y + h * 0.25),
                   (x + w * 0.65, y + h * 0.45)], fill=(180, 60, 50))
        d.rectangle([x + w * 0.47, y + h * 0.12, x + w * 0.53, y + h * 0.28],
                    fill=NAVY)
        d.rectangle([x + w * 0.42, y + h * 0.18, x + w * 0.58, y + h * 0.22],
                    fill=NAVY)
        d.polygon([(x + w * 0.60, y + h * 0.45), (x + w * 0.68, y + h * 0.20),
                   (x + w * 0.76, y + h * 0.45)], fill=(255, 140, 30))
        d.polygon([(x + w * 0.68, y + h * 0.45), (x + w * 0.74, y + h * 0.28),
                   (x + w * 0.82, y + h * 0.45)], fill=(255, 200, 60))
        d.rectangle([x + w * 0.44, y + h * 0.62, x + w * 0.56, y + h * 0.85],
                    fill=(120, 80, 50))
    elif key == "starlink":
        _sky(d, x, y, w, h, (15, 20, 45), (30, 40, 70))
        for sx, sy in [(0.1, 0.15), (0.3, 0.3), (0.7, 0.1), (0.9, 0.35)]:
            d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                       y + h * sy + 2], fill=(255, 255, 255))
        d.rectangle([x + w * 0.35, y + h * 0.40, x + w * 0.65, y + h * 0.55],
                    fill=(180, 190, 200), outline=(255, 255, 255), width=2)
        d.rectangle([x + w * 0.10, y + h * 0.44, x + w * 0.33, y + h * 0.52],
                    fill=(40, 80, 160))
        d.rectangle([x + w * 0.67, y + h * 0.44, x + w * 0.90, y + h * 0.52],
                    fill=(40, 80, 160))
        d.line([x + w * 0.50, y + h * 0.55, x + w * 0.30, y + h * 0.85],
               fill=(255, 200, 60), width=2)
        d.line([x + w * 0.50, y + h * 0.55, x + w * 0.70, y + h * 0.85],
               fill=(255, 200, 60), width=2)
        d.ellipse([x + w * 0.24, y + h * 0.80, x + w * 0.36, y + h * 0.92],
                  fill=(90, 140, 90))
        d.ellipse([x + w * 0.64, y + h * 0.80, x + w * 0.76, y + h * 0.92],
                  fill=(90, 140, 90))
    elif key == "spaceweapon":
        _sky(d, x, y, w, h, (10, 15, 40), (25, 35, 65))
        for sx, sy in [(0.12, 0.2), (0.35, 0.1), (0.75, 0.25), (0.88, 0.12)]:
            d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                       y + h * sy + 2], fill=(255, 255, 255))
        d.ellipse([x + w * 0.08, y + h * 0.55, x + w * 0.42, y + h * 0.95],
                  fill=(60, 120, 180), outline=(120, 180, 220), width=2)
        d.ellipse([x + w * 0.16, y + h * 0.63, x + w * 0.34, y + h * 0.87],
                  fill=(40, 90, 140))
        d.ellipse([x + w * 0.55, y + h * 0.30, x + w * 0.62, y + h * 0.37],
                  fill=(220, 220, 220))
        d.ellipse([x + w * 0.62, y + h * 0.22, x + w * 0.90, y + h * 0.50],
                  outline=(255, 200, 60), width=3)
        d.polygon([(x + w * 0.72, y + h * 0.30), (x + w * 0.80, y + h * 0.42),
                   (x + w * 0.68, y + h * 0.42)], fill=(255, 200, 60))
    elif key == "bougainville":
        _sky(d, x, y, w, h, (190, 220, 235), (60, 140, 160))
        d.rectangle([x, y + h * 0.65, x + w, y + h], fill=(50, 130, 150))
        d.ellipse([x + w * 0.15, y + h * 0.35, x + w * 0.85, y + h * 0.75],
                  fill=(90, 170, 90))
        d.ellipse([x + w * 0.30, y + h * 0.42, x + w * 0.55, y + h * 0.62],
                  fill=(60, 140, 70))
        d.rectangle([x + w * 0.38, y + h * 0.55, x + w * 0.62, y + h * 0.80],
                    fill=(200, 60, 60), outline=(255, 255, 255), width=2)
        d.rectangle([x + w * 0.44, y + h * 0.45, x + w * 0.56, y + h * 0.56],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        d.line([x + w * 0.50, y + h * 0.45, x + w * 0.50, y + h * 0.56],
               fill=NAVY, width=2)
    elif key == "hokkaido":
        _sky(d, x, y, w, h, (210, 225, 240), (230, 235, 240))
        d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(245, 245, 250))
        d.polygon([(x + w * 0.10, y + h * 0.70), (x + w * 0.30, y + h * 0.30),
                   (x + w * 0.50, y + h * 0.70)], fill=(200, 210, 220))
        d.polygon([(x + w * 0.45, y + h * 0.70), (x + w * 0.68, y + h * 0.25),
                   (x + w * 0.90, y + h * 0.70)], fill=(180, 195, 210))
        d.ellipse([x + w * 0.55, y + h * 0.55, x + w * 0.95, y + h * 0.68],
                  fill=(255, 255, 255), outline=BLUE, width=2)
        d.polygon([(x + w * 0.95, y + h * 0.60), (x + w * 1.0, y + h * 0.55),
                   (x + w * 1.0, y + h * 0.66)], fill=BLUE)
        for sx, sy in [(0.15, 0.2), (0.4, 0.12), (0.7, 0.18), (0.85, 0.3)]:
            cx, cy = x + w * sx, y + h * sy
            for a in range(6):
                import math
                d.line([cx, cy, cx + 8 * math.cos(a * 1.047),
                        cy + 8 * math.sin(a * 1.047)],
                       fill=(255, 255, 255), width=2)
    elif key == "salesforce":
        _sky(d, x, y, w, h, (235, 230, 220), (220, 215, 200))
        d.line([x + w * 0.10, y + h * 0.30, x + w * 0.35, y + h * 0.35,
                x + w * 0.55, y + h * 0.55, x + w * 0.85, y + h * 0.80],
               fill=RED, width=4)
        d.polygon([(x + w * 0.85, y + h * 0.80), (x + w * 0.79, y + h * 0.72),
                   (x + w * 0.81, y + h * 0.86)], fill=RED)
        d.rectangle([x + w * 0.12, y + h * 0.55, x + w * 0.30, y + h * 0.85],
                    fill=(60, 90, 140))
        d.rectangle([x + w * 0.34, y + h * 0.45, x + w * 0.50, y + h * 0.85],
                    fill=(80, 110, 160))
        for i in range(3):
            d.rectangle([x + w * (0.14 + i * 0.05), y + h * 0.60,
                         x + w * (0.17 + i * 0.05), y + h * 0.68],
                        fill=(255, 240, 180))
    elif key == "army":
        _sky(d, x, y, w, h, (220, 210, 180), (200, 185, 150))
        d.ellipse([x + w * 0.15, y + h * 0.30, x + w * 0.55, y + h * 0.80],
                  outline=NAVY, width=3)
        d.line([x + w * 0.35, y + h * 0.55, x + w * 0.35, y + h * 0.32],
               fill=NAVY, width=3)
        d.line([x + w * 0.35, y + h * 0.32, x + w * 0.55, y + h * 0.20],
               fill=NAVY, width=3)
        d.ellipse([x + w * 0.60, y + h * 0.25, x + w * 0.90, y + h * 0.45],
                  fill=(120, 120, 120))
        d.rectangle([x + w * 0.68, y + h * 0.32, x + w * 0.82, y + h * 0.38],
                    fill=(90, 90, 90))
        d.line([x + w * 0.82, y + h * 0.35, x + w * 0.95, y + h * 0.35],
               fill=(60, 60, 60), width=2)
    elif key == "nvidiac":
        _sky(d, x, y, w, h, (15, 20, 45), (30, 40, 70))
        for sx, sy in [(0.1, 0.15), (0.3, 0.3), (0.7, 0.1), (0.9, 0.35)]:
            d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                       y + h * sy + 2], fill=(255, 255, 255))
        d.rectangle([x + w * 0.30, y + h * 0.35, x + w * 0.70, y + h * 0.75],
                    fill=(20, 60, 40), outline=(120, 200, 120), width=2)
        for i in range(3):
            for j in range(3):
                d.rectangle([x + w * (0.36 + i * 0.11), y + h * (0.41 + j * 0.11),
                             x + w * (0.43 + i * 0.11), y + h * (0.48 + j * 0.11)],
                            fill=(120, 200, 120))
        d.rectangle([x + w * 0.72, y + h * 0.15, x + w * 0.88, y + h * 0.28],
                    fill=(180, 190, 200), outline=(255, 255, 255), width=2)
        d.line([x + w * 0.70, y + h * 0.50, x + w * 0.80, y + h * 0.28],
               fill=(255, 200, 60), width=2)
    elif key == "denmark":
        _sky(d, x, y, w, h, (190, 210, 230), (210, 220, 230))
        d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.45, y + h * 0.85],
                    fill=(200, 60, 60))
        d.rectangle([x + w * 0.10, y + h * 0.66, x + w * 0.45, y + h * 0.72],
                    fill=(255, 255, 255))
        d.rectangle([x + w * 0.22, y + h * 0.55, x + w * 0.28, y + h * 0.85],
                    fill=(255, 255, 255))
        d.rectangle([x + w * 0.55, y + h * 0.55, x + w * 0.90, y + h * 0.85],
                    fill=(40, 60, 140))
        d.rectangle([x + w * 0.55, y + h * 0.66, x + w * 0.90, y + h * 0.72],
                    fill=(255, 255, 255))
        d.rectangle([x + w * 0.67, y + h * 0.55, x + w * 0.73, y + h * 0.85],
                    fill=(255, 255, 255))
        d.ellipse([x + w * 0.42, y + h * 0.20, x + w * 0.58, y + h * 0.40],
                  fill=(255, 220, 80), outline=(200, 150, 0), width=2)
        d.line([x + w * 0.50, y + h * 0.40, x + w * 0.50, y + h * 0.52],
               fill=(120, 90, 0), width=3)
    else:
        _sky(d, x, y, w, h, (210, 220, 230), (200, 205, 210))
        d.ellipse([x + w * 0.3, y + h * 0.3, x + w * 0.7, y + h * 0.7],
                  fill=BLUE)


# ---------------------------------------------------------------- layout
def draw_map(d, x, y, w, h):
    """Stylised world map (equirectangular) with numbered pins + place key."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHTBLUE, outline=BORDER, width=1)
    map_w, map_h = int(w * 0.62), h
    mx, my = x, y

    def px(lon, lat):
        return mx + (lon + 180) / 360 * map_w, my + (90 - lat) / 180 * map_h

    NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
          (-85, 73), (-75, 62), (-55, 52), (-60, 45), (-75, 35), (-80, 25),
          (-90, 20), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
          (-150, 60), (-168, 66)]
    SA = [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -20),
          (-45, -30), (-55, -35), (-65, -45), (-70, -55), (-75, -40),
          (-80, -20), (-80, -5), (-80, 10)]
    AF = [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
          (35, 28), (43, 12), (48, 10), (40, 0), (35, -15), (30, -25),
          (20, -35), (15, -30), (12, -18), (9, -2), (9, 4), (-8, 5),
          (-17, 15)]
    EU = [(0, 36), (10, 38), (20, 40), (30, 36), (35, 36), (40, 42),
          (45, 40), (50, 45), (55, 50), (60, 55), (70, 60), (80, 68),
          (90, 72), (100, 75), (110, 73), (120, 72), (130, 70), (140, 72),
          (150, 70), (160, 66), (170, 66), (178, 65), (170, 60), (160, 60),
          (150, 60), (140, 55), (135, 45), (130, 40), (127, 35), (120, 30),
          (110, 25), (105, 20), (100, 15), (95, 10), (90, 15), (85, 20),
          (80, 15), (75, 8), (70, 20), (65, 25), (60, 25), (55, 26),
          (50, 30), (48, 30), (43, 35), (40, 38), (35, 36), (30, 36),
          (25, 35), (20, 40), (15, 43), (10, 44), (5, 43), (0, 40), (0, 36)]
    AU = [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
          (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
          (153, -32), (150, -25), (146, -19), (142, -11), (140, -17),
          (135, -12), (130, -13), (125, -14), (120, -20), (113, -22)]
    GL = [(-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 75), (-35, 78),
          (-50, 76), (-55, 70), (-45, 60)]
    for poly in (NA, SA, AF, EU, AU, GL):
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LIGHTGREEN,
                  outline=(140, 170, 120))
    for lon, lat, rx, ry in [(-2, 54, 3, 2), (138, 38, 3, 5), (172, -41, 4, 2)]:
        cx, cy = px(lon, lat)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LIGHTGREEN)
    for n, lon, lat, _label in PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = font(SANS_B, 9)
        t = str(n)
        d.text((cx - d.textlength(t, font=f) / 2, cy - 5), t, font=f,
               fill=(255, 255, 255))
    # place key, right of the map
    kx = x + map_w + 10
    kw = w - map_w - 10
    f = font(SANS_B, 11)
    d.text((kx, y + 2), "PLACE KEY", font=f, fill=NAVY)
    kf = font(SANS, 11)
    col_w = kw / 2
    for i, (_n, _lon, _lat, label) in enumerate(PINS):
        col = i // 7
        row = i % 7
        tx = kx + col * col_w
        ty = y + 20 + row * 13
        t, ff = fit_one_line(d, f"{_n} {label}", SANS, 11, col_w - 4, 10)
        d.text((tx, ty), t, font=ff, fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 14
    CW = W - 2 * MX

    # (1) banner with counts
    d.rectangle([0, 0, W, 20], fill=NAVY)
    banner = ("46 DATED STORIES  \u00b7  10 REGIONS  \u00b7  24 FIELDS  \u00b7  "
              "EVERY ONE FROM THURSDAY 3 DECEMBER 2026, UTC")
    bf = font(SANS_B, 12)
    d.text(((W - d.textlength(banner, font=bf)) / 2, 3), banner, font=bf,
           fill=(255, 255, 255))

    # (2) masthead
    y = 20
    mf = font(SANS_B, 13)
    t = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(t, font=mf)) / 2, y + 4), t, font=mf, fill=NAVY)
    df = font(SERIF_B, 46)
    t = "Thursday 3 December 2026"
    d.text(((W - d.textlength(t, font=df)) / 2, y + 20), t, font=df, fill=INK)
    sf = font(SERIF_I, 17)
    t = ("Kim ends his Beijing visit  \u00b7  UN presses its Lebanon "
         "war-crimes case  \u00b7  Kyiv mall hit \u2014 4 dead")
    d.text(((W - d.textlength(t, font=sf)) / 2, y + 70), t, font=sf, fill=RED)

    # (3) six-number stats bar
    y = 108
    box_w = CW / 6
    for i, (num, label) in enumerate(STATS):
        bx = MX + i * box_w
        d.rectangle([bx + 1, y, bx + box_w - 1, y + 38], fill=CARD,
                    outline=BORDER, width=1)
        nf = font(SANS_B, 21)
        d.text((bx + box_w / 2 - d.textlength(num, font=nf) / 2, y + 2),
               num, font=nf, fill=RED if i % 2 == 0 else NAVY)
        lf = font(SANS, 8)
        lw = d.textlength(label, font=lf)
        d.text((bx + box_w / 2 - lw / 2, y + 27), label, font=lf, fill=GREY)

    # (4) region-count strip
    y = 146
    d.rectangle([MX, y, MX + CW, y + 24], fill=(232, 226, 205))
    parts = []
    for name, cnt in REGIONS:
        parts.append(f"{name} {cnt}")
    rt = "REGIONS:  " + "  \u00b7  ".join(parts) + f"  =  {sum(c for _, c in REGIONS)}"
    rf = font(SANS_B, 12)
    d.text((MX + 6, y + 5), rt, font=rf, fill=NAVY)

    # (5) THURSDAY IN UTC strip
    y = 170
    d.rectangle([MX, y, MX + CW, y + 24], fill=NAVY)
    slot_w = CW / 6
    for i, (slot, text) in enumerate(UTC_STRIP):
        sx = MX + i * slot_w
        sf2 = font(SANS_B, 9)
        d.text((sx + 6, y + 2), slot, font=sf2, fill=(255, 200, 60))
        tt, tf = fit_one_line(d, text, SANS, 10, slot_w - 12, 9)
        d.text((sx + 6, y + 12), tt, font=tf, fill=(255, 255, 255))

    # (6) three large top cards (fixed slots, no overlap by construction)
    y = 194
    card_w = (CW - 24) / 3
    card_h = 226
    for i, s in enumerate(TOP3):
        cx0 = MX + i * (card_w + 12)
        d.rectangle([cx0, y, cx0 + card_w, y + card_h], fill=CARD,
                    outline=BORDER, width=1)
        paint_scene(d, s["scene"], cx0 + 1, y + 1, card_w - 2, 80)
        draw_badge(d, cx0 + 16, y + 16, s["n"])
        tx = cx0 + 8
        kf = font(SANS_B, 10)
        d.text((tx, y + 84), s["kicker"], font=kf, fill=RED)
        ty = y + 97
        lines, hf = fit_lines(d, s["headline"], SANS_B, 16, card_w - 16, 2, 13)
        for ln in lines:
            d.text((tx, ty), ln, font=hf, fill=INK)
            ty += 17
        ty = y + 133
        lines, df2 = fit_lines(d, s["deck"], SANS, 12, card_w - 16, 2, 11)
        for ln in lines:
            d.text((tx, ty), ln, font=df2, fill=GREY)
            ty += 13
        # stat strip
        sy = y + 161
        d.rectangle([cx0 + 8, sy, cx0 + card_w - 8, sy + 18], fill=(253, 240, 235),
                    outline=RED, width=1)
        st = f"{s['stat']} \u2014 {s['statlabel']}"
        stt, stf = fit_one_line(d, st, SANS_B, 11, card_w - 24, 9)
        d.text((cx0 + 14, sy + 3), stt, font=stf, fill=RED)
        wy = y + 183
        lines, wf = fit_lines(d, s["why"], SANS_O, 11, card_w - 16, 2, 10)
        for ln in lines:
            d.text((tx, wy), ln, font=wf, fill=NAVY)
            wy += 12
        # source + tag, bottom row
        by = y + 211
        bx2 = draw_tag(d, tx, by, s["tag"], 10)
        if s["chip"]:
            bx2 = draw_chip(d, bx2 + 4, by, s["chip"])
        sf3 = font(SANS, 10)
        d.text((bx2 + 5, by + 2), s["source"], font=sf3, fill=GREY)

    # (7) ten smaller illustrated cards, 2 rows x 5 (fixed slots)
    y = 428
    sw = (CW - 4 * 8) / 5
    sh = 132
    for idx, s in enumerate(SMALL):
        row, col = divmod(idx, 5)
        cx0 = MX + col * (sw + 8)
        cy0 = y + row * (sh + 8)
        d.rectangle([cx0, cy0, cx0 + sw, cy0 + sh], fill=CARD,
                    outline=BORDER, width=1)
        paint_scene(d, s["scene"], cx0 + 1, cy0 + 1, sw - 2, 40)
        draw_badge(d, cx0 + 14, cy0 + 14, s["n"], r=10)
        kt, kff = fit_one_line(d, s["kicker"], SANS_B, 9, sw - 10, 8)
        d.text((cx0 + 6, cy0 + 43), kt, font=kff, fill=RED)
        ty = cy0 + 55
        lines, hf = fit_lines(d, s["headline"], SANS_B, 12, sw - 12, 2, 11)
        for ln in lines:
            d.text((cx0 + 6, ty), ln, font=hf, fill=INK)
            ty += 13
        ty = cy0 + 83
        lines, sf2 = fit_lines(d, s["summary"], SANS, 11, sw - 12, 3, 10)
        for ln in lines:
            d.text((cx0 + 6, ty), ln, font=sf2, fill=GREY)
            ty += 11
        by = cy0 + 118
        bx2 = draw_tag(d, cx0 + 6, by, s["tag"], 9)
        if s["chip"]:
            bx2 = draw_chip(d, bx2 + 3, by, s["chip"])
        sf3 = font(SANS, 9)
        d.text((bx2 + 4, by + 2), s["source"], font=sf3, fill=GREY)

    # (8) WHERE IT HAPPENED map
    y = 704
    d.text((MX, y), "WHERE IT HAPPENED \u2014 PINS 1\u201313",
           font=font(SANS_B, 13), fill=NAVY)
    draw_map(d, MX, y + 18, CW, 92)

    # (9) ALSO ON THURSDAY tail, 4 columns
    y = 818
    d.text((MX, y), "ALSO ON THURSDAY 3 DECEMBER \u2014 STORIES 14\u201346, "
                    "EACH WITH ITS SOURCE",
           font=font(SANS_B, 13), fill=NAVY)
    col_w = CW / 4
    rows = 9
    for i, (n, text, src, chip) in enumerate(TAIL):
        col, row = divmod(i, rows)
        tx = MX + col * col_w
        ty = y + 20 + row * 14
        label = f"{n} \u00b7 {text}"
        if chip:
            label += f" [{chip}]"
        label += f" \u00b7 {src}"
        t, ff = fit_one_line(d, label, SANS, 10, col_w - 8, 9)
        d.text((tx, ty), t, font=ff, fill=INK)

    # (10) red DATE CHECK box
    y = 966
    d.rectangle([MX, y, MX + CW, y + 34], fill=(253, 240, 235),
                outline=RED, width=2)
    lines, cf = fit_lines(d, DATE_CHECK, SANS, 11, CW - 16, 2, 10)
    ly = y + 4
    for ln in lines:
        d.text((MX + 8, ly), ln, font=cf, fill=(140, 10, 30))
        ly += 13

    # footer
    ft = ("Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 CNN \u00b7 KCNA "
          "\u00b7 OHCHR \u00b7 EUNAVFOR \u00b7 UKMTO \u00b7 Copernicus \u00b7 WMO "
          "\u00b7 Chess.com \u00b7 FIDE \u00b7 Save the Children \u00b7 UN "
          "\u00b7 ANA \u00b7 SAPS \u00b7 OUP \u00b7 Pantone \u00b7 NASA \u00b7 Google "
          "\u00b7 Spotify \u00b7 NNN \u00b7 Just Security.")
    t, f1 = fit_one_line(d, ft, SANS, 10, CW, 9)
    d.text((MX, 1004), t, font=f1, fill=GREY)
    ft2 = ("Scenes are original flat drawings, not photographs. Unverified "
           "claims are labelled CLAIM. Every story was reported or followed "
           "up on Thursday 3 December 2026; chips mark the day of the "
           "event.")
    t, f2 = fit_one_line(d, ft2, SANS, 10, CW, 9)
    d.text((MX, 1014), t, font=f2, fill=GREY)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
