#!/usr/bin/env python3
"""Plum Ledger Three: Friday 4 December 2026 world news, one 1024px image."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, math

W = H = 1024
PLUM = (42, 13, 48); PLUM2 = (74, 24, 82); MAG = (176, 42, 110)
CREAM = (247, 234, 214); PAPER = (252, 246, 231); INK = (34, 24, 38)
TEAL = (13, 92, 96); GOLD = (232, 164, 44); RED = (196, 48, 49)
SKY = (168, 205, 220); SAND = (238, 205, 150); GREY = (105, 96, 110)
FD = "/usr/share/fonts/truetype/noto/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def fb(s): return F("NotoSans-CondensedBold.ttf", s)
def fr(s): return F("NotoSans-Condensed.ttf", s)
def fblack(s): return F("NotoSans-CondensedBlack.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def rect(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)
def txt(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)
def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def para(x, y, s, font, width, fill=INK, lh=None, maxlines=9):
    lh = lh or int(font.size * 1.12)
    for i, ln in enumerate(wrap(s, font, width)[:maxlines]):
        txt(x, y + i * lh, ln, font, fill)
    return y + min(len(wrap(s, font, width)), maxlines) * lh
def chip(x, y, s, fill):
    w = d.textlength(s, font=fb(11)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], 8, fill=fill)
    txt(x + 6, y + 2, s, fb(11), (255, 255, 255))
    return x + w + 6

LEADS = [
 ("1", "INDONESIA · PAPUA", "62 + 2 = 64 DEAD; 11,111 FLEE",
  "Police Friday: 62 dead in Papua + 2 in Kendari = 64, 69 hurt, 11,111 displaced; Wamena 39 dead. Riots 1-2 Dec.",
  "Reuters · AP — OFFICIAL", RED),
 ("2", "RUSSIA · SAROV", "5 DEAD AT NUCLEAR-ARMS CENTRE",
  "Five staff died Thu night 3 Dec, disclosed Friday. Powder charge exploded; radiation normal, no public threat.",
  "Reuters · AP — OFFICIAL", PLUM2),
 ("5", "IRAN · HORMUZ", "CLAIM: 3 TANKERS HIT MINES, BURN",
  "IRGC claimed Friday: 3 tankers hit mines, burned — 2 north of Khasab, 1 near Musandam. NOT verified.",
  "AP · Arab News — CLAIM", RED),
]
CARDS = [
 ("3", "UKRAINE · WAR", "Kyiv says it hit Sverdlov explosives plant",
  "Dzerzhinsk, Nizhny Novgorod, overnight to Friday; Arsenal No.53 GRAU also targeted. Governor: two industrial sites damaged by drones.", "Reuters · Ukraine General Staff — REPORTED"),
 ("4", "GAZA · AID", "Displacement sites are 'disaster zones'",
  "Winter Emergency Committee Friday urged moving to higher ground. 22,500 tents flooded/damaged was announced Thursday.", "Anadolu · ANTARA — REPORTED"),
 ("6", "RUSSIA · UK / FRANCE", "Burnham-Macron transcript row deepens",
  "Ambassador Nigel Casey at Russia's foreign ministry Friday called the transcript fake; France summoned a senior Russian official in Paris. Call allegedly 16 Oct.", "Reuters · AP — CONFIRMED"),
 ("7", "UNITED STATES · JOBS", "November payrolls FALL 6,000",
  "Far below Reuters forecast +90,000. Jobless rate 4.1% to 4.0% as workforce shrank. October revised to +144,000.", "Reuters · BLS — OFFICIAL"),
 ("8", "INDIA · RATES", "RBI hikes repo 50bp to 6.00%",
  "From 5.50%, MPC vote 5-1 Friday. October retail inflation 6.09%, above 6% tolerance cap; stance 'calibrated tightening'.", "RBI · Reuters — OFFICIAL"),
 ("9", "MARKETS · CRYPTO", "Bitcoin tests $50,000",
  "About $51,100 in Friday snapshot, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m on Thursday.", "CoinDesk · Reuters — TODAY snapshot"),
 ("10", "TECH · OPENAI", "Revenue ~$50bn, flat two months",
  "WSJ Friday: annualised revenue to end-November about $50bn, almost 20% below Q4 internal target. Nvidia about -4% early.", "WSJ · Investopedia — REPORTED"),
 ("11", "SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
  "Seoul appeals court Friday, drone-to-North-Korea martial-law pretext case. Kim Yong-hyun 23 years, Yeo In-hyung 10.", "Reuters · Yonhap — CONFIRMED"),
 ("12", "NORTH KOREA · SUBMARINE", "8,700-ton nuclear sub near final stage",
  "South Korean military intel disclosed Friday: exterior in final construction. Working reactor and service date unclear.", "Reuters · Yonhap — REPORTED"),
 ("13", "SAUDI ARABIA · HOUTHI", "Cruise missile toward Riyadh intercepted",
  "Saudi air defence Friday, second straight night. Debris that hurt four people was Thursday, not Friday.", "Al Jazeera · Gulf News/SPA — REPORTED"),
]

ALSO = [
 (14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28, published Friday — OECD · Reuters"),
 (15, "EU anti-subsidy duties Friday: China tyres 23.89-24.01%, light thermal paper 28.8-70.5%, five years — Reuters · MLex"),
 (16, "Mercosur leaders in Montevideo Friday amid Milei-Lula tension, collective vs solo trade talks — Reuters · CNA"),
 (17, "Abby Choi ex-husband and two ex-in-laws guilty in Hong Kong Friday, life in prison — AP · BBC"),
 (18, "Ethiopia parliament Friday: amended constitution effective 8 Dec; amendments passed Thu 3 Dec — Abay Times/Fana · EBC"),
 (19, "France and UK lead Paris conference Friday, about 40 states, on Russia 'shadow fleet' sanctions — Reuters · Le Monde"),
 (20, "Estonia FM Tsahkna, interview out Friday: Estonia would close Baltic Sea to Russia if EU/NATO attacked — RND · DW"),
 (21, "Kyiv mayor Friday: day of mourning; city sometimes has only 700 MW of 1,600 MW needed — Reuters · SRN News"),
 (22, "Bodies of four Syrian officers reach Damascus Friday; died Thursday in Saudi, officially training accident — SANA · MEE"),
 (23, "Trump Friday: Putin not expected at G20 Florida 14-15 Dec, Russia will send senior official — AP · NY Post"),
 (24, "John Bolton sentencing Friday 09:30 EST; prosecutors seek 5 years + $2.25m, outcome unconfirmed — Reuters · AP"),
 (25, "Japan weighs five-year defence budget about ¥70tn / $439bn vs ¥43tn plan; not decided — Reuters · Traders Union"),
 (26, "France Friday backs EU authorisation of Tesla assisted driving, ahead of 15 Dec vote — Reuters · CryptoBriefing"),
 (27, "Six EU public banks plan at least €500m defence-infrastructure funds, possibly formed 2027 — Reuters · Euronext"),
 (28, "Tesla starts sending assisted-driving upgrade to some China models Friday; ready in 2-6 weeks — Reuters · CarNewsChina"),
 (29, "Kioxia files draft US listing registration Friday, buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar"),
 (30, "AirAsia Friday: mandatory carbon surcharge RM2-RM15, international flights from 15 January — Reuters · AFP"),
 (31, "Sensex closed Friday +429.57 (+0.52%) at 83,796.94; Nifty +50.40 at 25,698.90 — Hindu BusinessLine · TradeBrains"),
 (32, "Europe opened weaker Friday, STOXX 600 -0.25% at 654.91, 08:00 GMT, after six rises — Reuters · Sharecast"),
 (33, "Brent about $93, gold about $3,735/oz in Friday snapshot amid US-Iran tension — Moneycontrol · Hindu BusinessLine"),
 (34, "Verstappen fastest Abu Dhabi GP FP1 Friday 1:26.381; Leclerc +0.254s, Hamilton +0.292 — BBC · F1i"),
 (35, "Real Madrid Friday extends captain Fede Valverde contract to 30 June 2031 — Real Madrid · Reuters"),
 (36, "Andhra chase 204/5, beat Punjab 203/8 by five wickets, first Syed Mushtaq Ali final Friday — IANS · UniqueScores"),
 (37, "BCCI Friday: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13-27 Dec — Reuters · ESPNcricinfo"),
 (38, "Captain Amarinder Singh quits BJP, returns to Congress Friday after five years — Hindu BusinessLine · Devdiscourse"),
 (39, "Esther Wanja Muthoni back in Kenya with baby Friday; Saudi 100-lashes verdict overturned 28 Nov — People Daily"),
 (40, "M5.3 quake 12:47 UTC Friday, 113 km northwest of Lata, Solomon Islands, 10 km deep — USGS · Earth Alerts"),
 (41, "Baroda beat Vidarbha by seven wickets Friday, 167/3 chasing 162; final vs Andhra Sunday — Hollywoodbets · TechWordNews"),
]

def scene(kind, x, y, w, h):
    """Small original vector scene per story number."""
    rect(x, y, x + w, y + h, SKY)
    cx, cy = x + w // 2, y + h // 2
    if kind == "1":  # Papua mountains + cross
        d.polygon([(x+4,y+h-6),(x+w*0.35,y+10),(x+w*0.55,y+h-6)], fill=TEAL)
        d.polygon([(x+w*0.4,y+h-6),(x+w*0.72,y+16),(x+w-4,y+h-6)], fill=(24,110,70))
        rect(cx-3, y+8, cx+3, y+34, RED); rect(cx-11, y+16, cx+11, y+22, RED)
    elif kind == "2":  # Sarov factory blast
        rect(x+8, y+h-24, x+w-8, y+h-6, GREY)
        for i in range(3): rect(x+14+i*22, y+h-38, x+24+i*22, y+h-24, PLUM2)
        for a in range(0, 360, 45):
            d.line([cx, cy-8, cx+26*math.cos(math.radians(a)), cy-8+22*math.sin(math.radians(a))], fill=GOLD, width=4)
        d.ellipse([cx-13, cy-21, cx+13, cy+5], fill=RED)
    elif kind == "5":  # tanker + mine
        rect(x, y+h-20, x+w, y+h, TEAL)
        d.polygon([(x+8,y+h-22),(x+w-10,y+h-22),(x+w-22,y+h-8),(x+20,y+h-8)], fill=INK)
        rect(x+18, y+h-34, x+w-30, y+h-22, RED)
        d.ellipse([cx-8, y+8, cx+8, y+24], fill=INK)
        for a in range(0, 360, 60):
            d.line([cx, y+16, cx+13*math.cos(math.radians(a)), y+16+13*math.sin(math.radians(a))], fill=INK, width=3)
        d.polygon([(cx+22,y+6),(cx+34,y+22),(cx+16,y+22)], fill=GOLD)
    elif kind == "3":  # drone
        d.line([x+10,y+12,x+w-10,y+h-12], fill=GREY, width=3); d.line([x+w-10,y+12,x+10,y+h-12], fill=GREY, width=3)
        for px, py in [(x+12,y+12),(x+w-12,y+12),(x+12,y+h-12),(x+w-12,y+h-12)]:
            d.ellipse([px-9,py-4,px+9,py+4], outline=INK, width=3)
        d.ellipse([cx-10,cy-8,cx+10,cy+8], fill=RED)
    elif kind == "4":  # tents flood
        rect(x, y+h-14, x+w, y+h, (70,140,190))
        for i, tx in enumerate([x+8, x+w//2-14]):
            d.polygon([(tx,y+h-12),(tx+14,y+14),(tx+28,y+h-12)], fill=[SAND, CREAM][i], outline=INK)
    elif kind == "6":  # two documents
        rect(x+8, y+8, cx-2, y+h-8, PAPER, INK, 2); rect(cx+2, y+8, x+w-8, y+h-8, CREAM, INK, 2)
        for i in range(4):
            d.line([x+13, y+16+i*9, cx-7, y+16+i*9], fill=GREY, width=2)
            d.line([cx+7, y+16+i*9, x+w-13, y+16+i*9], fill=GREY, width=2)
        d.line([x+10,y+h-10,x+w-10,y+10], fill=RED, width=4)
    elif kind == "7":  # jobs chart down
        pts = [(x+8,y+14),(x+w*0.35,y+22),(x+w*0.6,y+16),(x+w-12,y+h-14)]
        d.line(pts, fill=RED, width=5); d.polygon([(x+w-12,y+h-14),(x+w-24,y+h-16),(x+w-14,y+h-26)], fill=RED)
        txt(x+6, y+h-18, "-6,000", fb(15), RED)
    elif kind == "8":  # bank
        d.polygon([(x+6,y+18),(cx,y+6),(x+w-6,y+18)], fill=PLUM2)
        for i in range(4): rect(x+12+i*((w-24)//3)-3, y+22, x+12+i*((w-24)//3)+3, y+h-14, GOLD)
        rect(x+6, y+h-12, x+w-6, y+h-6, PLUM2); txt(cx, cy-8, "%", fb(20), RED, "ma")
    elif kind == "9":  # bitcoin coin
        d.ellipse([cx-24, cy-24, cx+24, cy+24], fill=GOLD, outline=(160,105,10), width=3)
        txt(cx, cy-16, "B", fblack(30), (120,75,0), "ma")
    elif kind == "10":  # chip
        rect(cx-18, cy-18, cx+18, cy+18, TEAL)
        for i in range(-2, 3):
            d.line([cx+i*9, cy-26, cx+i*9, cy-18], fill=INK, width=3); d.line([cx+i*9, cy+18, cx+i*9, cy+26], fill=INK, width=3)
            d.line([cx-26, cy+i*9, cx-18, cy+i*9], fill=INK, width=3); d.line([cx+18, cy+i*9, cx+26, cy+i*9], fill=INK, width=3)
        txt(cx, cy-9, "AI", fb(16), (255,255,255), "ma")
    elif kind == "11":  # gavel
        d.line([x+12, y+h-10, cx+8, cy+2], fill=(120,80,40), width=7)
        rect(cx-4, cy-18, cx+24, cy-4, PLUM2); rect(x+8, y+h-8, x+w-8, y+h-3, INK)
    elif kind == "12":  # submarine
        rect(x, y+h-16, x+w, y+h, TEAL)
        d.rounded_rectangle([x+8, cy-6, x+w-8, cy+14], 10, fill=INK)
        rect(cx-4, cy-20, cx+14, cy-6, INK); d.line([cx+16, cy-20, cx+16, cy-8], fill=INK, width=3)
        for i in range(4): d.ellipse([x+18+i*16, cy+1, x+24+i*16, cy+7], fill=GOLD)
    elif kind == "13":  # missile + shield
        d.polygon([(x+10,y+h-8),(x+w-16,y+10),(x+w-26,y+8),(x+18,y+h-16)], fill=RED)
        d.arc([cx-4, y+4, x+w-4, y+h-4], 270, 90, fill=TEAL, width=6)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)

# ---------- TOP: masthead LEFT (plum) + map RIGHT ----------
rect(0, 0, 548, 232, PLUM)
rect(0, 224, 548, 232, GOLD)
txt(18, 8, "THE PLUM LEDGER", fb(19), GOLD)
txt(18, 30, "FRIDAY", fblack(86), CREAM)
txt(20, 118, "4 DECEMBER 2026", fblack(52), (255, 255, 255))
txt(20, 176, "41 STORIES · 13 LEADS · 28 ALSO · ONE DAY, CHECKED", fb(19), SKY)
txt(20, 200, "World news of Friday 4 Dec 2026 only — dates on every card", fr(17), CREAM)
# map panel
rect(548, 0, 1024, 232, (214, 232, 228))
txt(562, 6, "WHERE IT HAPPENED — pins = story numbers", fb(16), PLUM)
# schematic continents (original blobs)
land = [(575,70),(640,48),(700,62),(712,105),(672,150),(640,196),(612,150),(585,112)]
d.polygon(land, fill=SAND, outline=TEAL)
d.polygon([(722,58),(800,40),(872,58),(888,105),(838,150),(770,140),(728,105)], fill=(196,220,170), outline=TEAL)
d.polygon([(790,140),(858,132),(902,168),(872,212),(812,206),(786,172)], fill=SAND, outline=TEAL)
d.polygon([(905,70),(985,58),(1008,105),(962,150),(918,128)], fill=(196,220,170), outline=TEAL)
d.polygon([(930,168),(990,160),(1006,196),(952,214)], fill=SAND, outline=TEAL)
pins = {"7":(625,92),"10":(648,108),"6":(748,72),"3":(782,78),"2":(812,66),
        "4":(800,112),"13":(822,124),"5":(838,112),"8":(862,122),
        "12":(948,92),"11":(962,108),"1":(972,182),"9":(700,178)}
for n, (px, py) in pins.items():
    d.ellipse([px-11, py-11, px+11, py+11], fill=RED, outline=(255,255,255), width=2)
    txt(px, py-8, n, fb(13), (255,255,255), "ma")
txt(562, 206, "1 Papua · 2 Sarov · 3 Ukraine · 4 Gaza · 5 Hormuz · 6 Moscow/Paris · 7+10 USA · 8 India", fr(13), INK)

# ---------- ALSO AT TOP: 14-41, four ledger columns ----------
rect(0, 232, 1024, 448, PLUM)
rect(0, 232, 1024, 256, TEAL)
txt(14, 235, "ALSO ON FRIDAY — stories 14 to 41, every one sourced", fb(19), (255,255,255))
txt(1010, 235, "28 MORE", fb(19), GOLD, "ra")
colw = 256
for i, (n, s) in enumerate(ALSO):
    cx0 = (i // 7) * colw; ry = 260 + (i % 7) * 26
    if i % 2 == 0: rect(cx0 + 4, ry, cx0 + colw - 4, ry + 24, PLUM2)
    d.ellipse([cx0 + 7, ry + 3, cx0 + 25, ry + 21], fill=GOLD)
    txt(cx0 + 16, ry + 4, str(n), fb(11), PLUM, "ma")
    para(cx0 + 27, ry + 2, s, F("NotoSans-Condensed.ttf", 10), colw - 31, CREAM, lh=10, maxlines=2)
for gx in (256, 512, 768): d.line([gx, 258, gx, 446], fill=GOLD, width=2)

# ---------- TIMELINE IN THE MIDDLE ----------
rect(0, 448, 1024, 492, PLUM2)
txt(14, 452, "TIMELINE", fb(17), GOLD)
d.line([110, 472, 990, 472], fill=CREAM, width=3)
events = [(150, "1-2 DEC riots", "announced Fri"), (330, "THU night Sarov", "disclosed Fri"),
          (520, "THU tents 22,500", "announced Thu"), (700, "FRI Hormuz CLAIM", "unverified"),
          (880, "FRI jobs -6,000", "Nov data out Fri")]
for ex, a, b in events:
    d.ellipse([ex-6, 466, ex+6, 478], fill=GOLD, outline=(255,255,255), width=2)
    txt(ex, 450, a, fb(13), (255,255,255), "ma")
    txt(ex, 478, b, fr(12), SKY, "ma")

# ---------- THREE LEAD CARDS ----------
ly = 492
for i, (n, tag, head, deck, src, accent) in enumerate(LEADS):
    x0 = i * 342; x1 = x0 + 340
    rect(x0 + 4, ly + 4, x1 - 2, ly + 196, (255, 251, 240), accent, 3)
    scene(n, x0 + 12, ly + 12, 150, 92)
    txt(x0 + 172, ly + 10, n, fblack(44), accent)
    para(x0 + 214, ly + 14, tag, fb(16), 118, PLUM, lh=16, maxlines=3)
    para(x0 + 12, ly + 106, head, fblack(20), 316, INK, lh=20, maxlines=2)
    para(x0 + 12, ly + 148, deck, fr(13), 316, INK, lh=13, maxlines=2)
    txt(x0 + 12, ly + 182, src, fb(12), TEAL)

# ---------- TEN LEDGER CARDS, two columns ----------
cy0 = 692
for i, (n, tag, head, deck, src) in enumerate(CARDS):
    x0 = (i % 2) * 512; ry = cy0 + (i // 2) * 52
    rect(x0 + 4, ry + 2, x0 + 508, ry + 50, (255,251,240) if i % 4 < 2 else CREAM, GREY, 1)
    scene(n, x0 + 8, ry + 5, 62, 42)
    txt(x0 + 76, ry + 4, n, fblack(22), MAG)
    txt(x0 + 108, ry + 5, tag, fb(13), TEAL)
    txt(x0 + 508 - 6, ry + 5, src, fb(11), GREY, "ra")
    para(x0 + 76, ry + 20, head + " — " + deck, fr(12), 426, INK, lh=13, maxlines=2)

# ---------- BOTTOM TICKER + DATE CHECK STRIP ----------
rect(0, 952, 1024, 1024, PLUM)
rect(0, 952, 1024, 958, GOLD)
txt(14, 960, "DATE CHECK — NOT Friday news, deliberately excluded:", fb(16), GOLD)
para(14, 980, "Thu 3 Dec: Gonzalez back in Venezuela · Kyiv mall strike (4 dead) · Nepal 3,915 missing declared dead · WMO El Nino warning · one-tanker Hormuz claim · Houthi debris hurt 4 · 22,500 Gaza tents announced. Wed: Gaza child drowned.",
     fr(13), 640, CREAM, lh=14, maxlines=3)
d.line([664, 960, 664, 1016], fill=GOLD, width=2)
txt(676, 960, "TICKER · FRI SNAPSHOT", fb(16), GOLD)
para(676, 980, "BTC ~$51,100 · Brent ~$93 · Gold ~$3,735 · Sensex +0.52% · STOXX -0.25% · RBI 6.00%",
     fb(14), 334, (255,255,255), lh=16, maxlines=2)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
