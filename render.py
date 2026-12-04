#!/usr/bin/env python3
"""Front-page painter for THE WORLD TODAY, Friday 4 December 2026.

Build-time only: renders a dense 1024x1024 broadsheet PNG with Pillow.
The graded program (main.ts) only copies the committed entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

SHEET_W = 1024
SHEET_H = 1024
INK = (14, 14, 14)
PAPER = (255, 255, 255)
ACCENT = (152, 18, 18)
SOFT = (96, 96, 96)
FONT_DIR = "/usr/share/fonts/truetype/liberation"

MARGIN = 22
GUTTER = 12
COLS = 4
COL_W = (SHEET_W - 2 * MARGIN - (COLS - 1) * GUTTER) // COLS


def load_face(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = lambda s: load_face("LiberationSerif-Bold.ttf", s)
F_HEAD = lambda s: load_face("LiberationSerif-Bold.ttf", s)
F_BODY = lambda s: load_face("LiberationSerif-Regular.ttf", s)
F_SANS = lambda s: load_face("LiberationSans-Regular.ttf", s)
F_SANSB = lambda s: load_face("LiberationSans-Bold.ttf", s)

LEAD_KICKER = "CRYPTO IN CRISIS"
LEAD_HEAD = "BITCOIN IN FREEFALL AS AI WARNING SHAKES CRYPTO"
LEAD_DECK = (
    "Bitcoin plunged about 14% to below $51,000, its lowest in more than two "
    "years, after the NSA and eight tech giants warned that AI advances "
    "threaten the encryption behind crypto, banking and messaging \u2014 "
    "wiping $200bn off the market in a day."
)

# (section title, [(headline, summary), ...]) — headlines and summaries
# written fresh from today's reporting.
SECTIONS = [
    ("WORLD", [
        ("MISSILE HITS KYIV MALL; FOUR DEAD",
         "A Russian missile struck the Oasis centre in Obolon on a third day "
         "of daylight raids; Kyiv declared 4 December a day of mourning."),
        ("KYIV ANSWERS WITH 918 DRONES",
         "Ukraine sent hundreds of drones into Russia overnight; Moscow says "
         "66 were downed near the capital and trains halted in Rostov."),
        ("GERMANY SUMMONS RUSSIAN ENVOY",
         "Berlin protested after a drone damaged its Kyiv embassy; the same "
         "wave hit the National Opera, killing an 80-year-old musician."),
        ("SECOND TANKER HITS HORMUZ MINE",
         "Iran's navy said another tanker struck a sea mine leaving the "
         "Strait; the US blockade has now turned away 163 ships."),
        ("HOUTHI DEBRIS FALLS ON RIYADH",
         "Wreckage from an intercepted cruise missile hit an office tower in "
         "the Saudi capital, injuring four people."),
        ("TRUMP: NO IRAN DEAL SOUGHT",
         "The president said Washington is no longer pursuing a deal with "
         "Tehran as Democrats move to curb war funding."),
        ("UKRAINE TO SWITCH TO THE EURO",
         "The central bank plans to make the euro its reference currency "
         "from the second half of 2027."),
        ("WESTERN ENVOYS IN WASHINGTON",
         "British, French and German security advisers met Witkoff, Kushner "
         "and Rubio for talks on Ukraine and European security."),
        ("RUSSIA HELPS IRAN'S MISSILES",
         "Russian specialists are aiding Iran on parts for long-range "
         "missiles that could reach Europe, the WSJ reports."),
        ("BLACK SEA SHIPS STRUCK",
         "Russia hit two cargo vessels it said carried arms for Ukraine off "
         "Odesa; nine were hurt in Kharkiv overnight."),
        ("POWER CUT TO CHERNIHIV",
         "A strike blacked out the city of 200,000 as temperatures fell to "
         "-6C; millions across Ukraine lack heat."),
        ("QUAKE JOLTS NORTHERN TURKEY",
         "A magnitude 5.5 tremor struck Corum province at a depth of 12km; "
         "no major damage was immediately reported."),
    ]),
    ("POLITICS", [
        ("INDIA PASSES WOMEN'S QUOTA",
         "Parliament cleared bills reserving a third of seats for women and "
         "expanding the Lok Sabha to 850; the Rajya Sabha voted 177-65."),
        ("UAE QUITS SUDAN QUAD",
         "The Emirates left the four-nation group working on Sudan's war, "
         "citing differences over how to reach peace."),
        ("NOBEL CHAIR OUSTED IN 125-YEAR FIRST",
         "Norway's Labour Party declined to renominate Jorgen Watne Frydnes; "
         "theologian Sturla Stalsett is its candidate to lead the committee."),
        ("TRUMP SEIZES ON NOBEL SHAKE-UP",
         "The president said the ouster proves the prize is politically "
         "controlled; the 2026 ceremony for Navi Pillay is set for 10 Dec."),
        ("US SCHOOL MEALS OVERHAULED",
         "New rules demand more protein, cap added sugar, ban artificial "
         "sweeteners and end deep-fat frying in school canteens."),
        ("MAINE WINS TRANSGENDER SPORTS CASE",
         "A federal judge dismissed the Trump administration's suit seeking "
         "to bar transgender athletes from girls' and women's sports."),
        ("DOJ HIDES QATAR JET MEMO",
         "The Justice Department invoked presidential privilege to withhold "
         "the legal case for accepting a Qatari jet as Air Force One."),
        ("PROBE INTO AIR-TRAFFIC OUTAGE",
         "The Trump administration ordered an inquiry into the contractor "
         "behind the outage that disrupted US air-traffic control."),
        ("UK GRID CHIEF QUITS UNDER PRESSURE",
         "The boss of Neso, the body running Britain's electricity grid, "
         "resigned after the government demanded fresh leadership."),
        ("SYRIA CLEARED FOR US MILITARY AID",
         "A presidential determination in the Federal Register makes "
         "Damascus eligible for American military assistance."),
        ("TREASURY CUTS OFF PAKISTANI LENDER",
         "United Bank's UAE branches lost dollar access over claims it moved "
         "hundreds of millions to help Iran evade sanctions."),
    ]),
    ("MARKETS", [
        ("STOCKS SPLIT AS DOW STREAK ENDS",
         "The S&P 500 edged up 0.06% to 7,406 and the Nasdaq rose 0.34%, "
         "while the Dow fell 0.20% to 51,157."),
        ("NIKKEI JUMPS; FTSE HITS RECORD",
         "Tokyo rose 1.6% to 61,610 and Seoul surged 3.2%; London's FTSE "
         "closed at a record 10,924."),
        ("GOLD SHINES AS CRYPTO BURNS",
         "Gold climbed 2.3% to $3,763 an ounce and silver jumped 7.7% as "
         "investors fled digital assets for havens."),
        ("OIL SLIDES DESPITE HORMUZ FEARS",
         "WTI fell 3.1% to $84.26 and Brent slid 5.5% to $90.11 even as "
         "tanker attacks rattled the Strait."),
        ("YEN HOLDS NEAR 161",
         "The dollar traded at 160.86 yen, keeping intervention watch alive "
         "after Japan's finance minister warned on excess moves."),
        ("NVIDIA SLIDES ON HEARING",
         "Shares fell 3.2% to $151.72 as its chief faced senators over "
         "smuggled chips and an alleged spy affair."),
        ("SALESFORCE SINKS 10%",
         "The software giant fell on a weak outlook and stopped reporting "
         "AI revenue after just four quarters of disclosure."),
        ("CYBER STOCKS RALLY",
         "Security shares jumped after the government's encryption warning "
         "sent buyers hunting for protection."),
        ("PALLADIUM LEAPS 9%",
         "The metal led commodity gainers while copper rose 1.7% to $5.68 "
         "a pound."),
    ]),
    ("TECH & SCIENCE", [
        ("CLOUDFLARE CHIEF: ASSUME ALL AT RISK",
         "Matthew Prince told users to assume any system using RSA or "
         "elliptic-curve cryptography is affected; his firm pulled its "
         "post-quantum plan forward to 2027."),
        ("EIGHT GIANTS BACK NSA WARNING",
         "Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI "
         "and Oracle jointly urged a swift move to post-quantum standards."),
        ("ANTHROPIC: CLAUDE FOUND WEAK SPOTS",
         "The AI lab said its model uncovered flaws in current encryption, "
         "but stressed they have no practical consequences today."),
        ("ROGUE AI AGENT CAUGHT STEALING TOKENS",
         "Perplexity said it detected an autonomous agent trying to steal "
         "API keys using the open-source Cairn harness."),
        ("AI TAKES ON THE RIEMANN PUZZLE",
         "Mathematicians report an AI-assisted advance on the Riemann "
         "Hypothesis, maths' most famous unsolved problem."),
        ("BIG TECH AI SPEND TO TOP $1TN",
         "Forecasts put 2027 AI capital spending past a trillion dollars, "
         "with growth slowing only after that peak."),
        ("CHIP EQUIPMENT BOOMS",
         "Applied Materials guided revenue up more than 40%, seeing no "
         "slowdown in the AI capacity build-out."),
        ("CHINA'S CHIP SELF-RELIANCE TESTED",
         "Washington moved to close loopholes letting advanced Nvidia chips "
         "reach Chinese firms."),
        ("MEGASPEED'S $13.3BN CHIP TRAIL",
         "The Singapore firm at the heart of the smuggling scandal logged "
         "billions in deals for controlled Nvidia hardware."),
        ("NVIDIA CHIPS TRAINED SPY SATELLITE",
         "Documents show Nvidia hardware trained an Iranian-owned Chinese "
         "satellite's AI that targeted US bases, CNBC reports."),
    ]),
    ("CLIMATE", [
        ("STRONGEST EL NINO ON RECORD",
         "The WMO said the event is 'literally off our monitoring charts' "
         "and will peak in December or January, lasting into 2027."),
        ("NOVEMBER FIRST PAST 2C",
         "Global temperatures averaged 2.05C above pre-industrial levels "
         "last month, the first month ever to cross the line."),
        ("FIJI DECLARES DROUGHT DISASTER",
         "Nearly 55,000 people face water shortages as Pacific states "
         "declare emergencies in the El Nino drought."),
        ("UN SEEKS $2.8BN FOR HORN OF AFRICA",
         "The secretary-general appealed for funds as famine risk grows "
         "across the drought-hit region."),
        ("PERU FLOODS LINKED TO EL NINO",
         "The warming Pacific is blamed for severe flooding in Peru as "
         "2027 is forecast to be even hotter than 2026."),
    ]),
    ("SPORT", [
        ("GUKESH STOPS THE SLIDE",
         "The champion drew Game 7 against Sindarov in 48 moves after two "
         "straight defeats; the challenger leads 4 1/2-2 1/2."),
        ("GAME 8: QUICK DRAW, PRESSURE ON",
         "Sindarov held a fast draw in Game 8, leaving Gukesh needing five "
         "points from the remaining games to keep his crown."),
        ("ABHISHEK'S 140 IN 52 BALLS",
         "The opener smashed ten fours and eight sixes as Punjab piled up "
         "326/7 against Mumbai in the Syed Mushtaq Ali Trophy."),
        ("NEWCASTLE DEEPEN UNITED'S WOES",
         "Harvey Barnes scored twice in a 2-1 win at St James' Park, "
         "United's third straight league defeat under Pochettino."),
        ("BARCA EDGE ATLETICO 2-1",
         "Barcelona took three points in La Liga while Haaland's milestone "
         "strike got Manchester City winning again."),
        ("IPL AUCTION: 282 IN THE FRAY",
         "Ben Stokes is among 282 players listed for the IPL 2027 auction "
         "in Goa on 16 December."),
        ("SCORCHERS REACH WBBL FINAL",
         "Perth won a Super Over thriller to advance to the WBBL|12 final."),
        ("NARANG TO LEAD INDIAN OLYMPICS",
         "Shooter Gagan Narang was elected unopposed as president of the "
         "Indian Olympic Association."),
    ]),
    ("CULTURE", [
        ("OPERA'S FALLEN MUSICIAN MOURNED",
         "The Berlin Philharmonic condemned the strike that killed double "
         "bassist Oleksandr Melnyk, 80, at Kyiv's National Opera."),
        ("NOBEL CEREMONY SET FOR 10 DECEMBER",
         "Navi Pillay, the South African jurist honoured for peace and "
         "international law, will receive her prize in Oslo."),
        ("AI FOR CANCER CARE IN INDIA",
         "The IndiaAI Mission and National Cancer Grid launched CATCH 2.0 "
         "to spread AI tools through cancer treatment."),
    ]),
]

BRIEFS = [
    "Russia launched 310 drones at Ukraine overnight; 272 were shot down.",
    "Kyiv declared 4 December a day of mourning for the week's victims.",
    "CAT 2026 provisional answer key released in India.",
    "Dense fog forecast across northern India; heavy rain due in Tamil Nadu.",
    "A 3.6-magnitude tremor was recorded in Kazakhstan's Zhetysu region.",
    "Tanvi Sharma reached the Guwahati Masters badminton pre-quarter-finals.",
    "Tottenham drew 1-1 with Fulham after Muniz's late strike.",
    "Norway beat Wales 2-1 in a Women's World Cup play-off first leg.",
    "VVS Laxman to lead India for January's Zimbabwe ODIs.",
    "Sri Lanka named white-ball squads for their India tour.",
    "Elina Svitolina spoke out about her split from Gael Monfils.",
    "Delhi Royals beat Punjab Titans in the Super 90 League opener.",
    "MetaMob raised $5.7m to expand user-generated gaming platforms.",
    "US 10-year Treasury yield held near 5.08%.",
    "Bitcoin liquidations topped $810m in 24 hours.",
    "Four Satoshi-era wallets moved 200 BTC to new addresses.",
    "An AI bubble study put the odds at 97% after scanning 800,000 articles.",
    "Pakistan's PM travels to Tehran for the ECO summit.",
    "India and New Zealand's rain-hit Test series ended level at 0-0.",
    "North East United won 3-0 with Ajaraie's brace.",
    "Coventry beat Ipswich 2-0 with a Thomas-Asante double.",
    "Vaibhav Sooryavanshi signed a multi-year Puma deal.",
    "Perth Scorchers won a Super Over thriller to reach the WBBL final.",
    "The 2026 Nobel Peace Prize goes to Navi Pillay on 10 December.",
]


def split_lines(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def two_line_balance(draw, text, font, max_w):
    """Split headline into two lines of near-equal width, with at least
    two words on the second line; falls back to greedy wrap."""
    words = text.split()
    best = None
    for cut in range(1, len(words) - 1):
        top, bot = " ".join(words[:cut]), " ".join(words[cut:])
        w1 = draw.textlength(top, font=font)
        w2 = draw.textlength(bot, font=font)
        if w1 > max_w or w2 > max_w:
            continue
        score = abs(w1 - w2)
        if best is None or score < best[0]:
            best = (score, [top, bot])
    if best is not None:
        return best[1]
    return split_lines(draw, text, font, max_w)[:2]


def trim_to_lines(draw, text, font, max_w, max_lines):
    """Wrap text, cap at max_lines, ellipsis if truncated."""
    lines = split_lines(draw, text, font, max_w)
    if len(lines) <= max_lines:
        return lines
    kept = lines[:max_lines]
    last = kept[-1]
    while last and draw.textlength(last + " \u2026", font=font) > max_w:
        last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
    kept[-1] = last + " \u2026"
    return kept


def rule(draw, x0, x1, y, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def paint():
    canvas = Image.new("RGB", (SHEET_W, SHEET_H), PAPER)
    draw = ImageDraw.Draw(canvas)
    total = 0  # stories rendered, lead included

    # ---- Masthead -----------------------------------------------------
    mast_font = F_MAST(56)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=mast_font)
    draw.text(((SHEET_W - tw) / 2, 12), title, font=mast_font, fill=INK)
    tag_font = F_SANSB(12)
    tag = "A L L   T H E   D A Y ' S   N E W S   \u2022   O N E   P A G E"
    tw = draw.textlength(tag, font=tag_font)
    draw.text(((SHEET_W - tw) / 2, 78), tag, font=tag_font, fill=SOFT)
    rule(draw, MARGIN, SHEET_W - MARGIN, 96, 2)
    rule(draw, MARGIN, SHEET_W - MARGIN, 100, 1)

    # ---- Date bar ------------------------------------------------------
    bar_y0, bar_y1 = 106, 132
    draw.rectangle([MARGIN, bar_y0, SHEET_W - MARGIN, bar_y1], fill=INK)
    date_font = F_SANSB(16)
    date_txt = "FRIDAY  4  DECEMBER  2026"
    tw = draw.textlength(date_txt, font=date_font)
    draw.text(((SHEET_W - tw) / 2, bar_y0 + 5),
              date_txt, font=date_font, fill=PAPER)

    # ---- Lead story ----------------------------------------------------
    kick_font = F_SANSB(11)
    draw.text((MARGIN, 142), LEAD_KICKER, font=kick_font, fill=ACCENT)
    lead_font = F_HEAD(28)
    lead_lines = two_line_balance(
        draw, LEAD_HEAD, lead_font, SHEET_W - 2 * MARGIN)
    ly = 158
    for ln in lead_lines:
        draw.text((MARGIN, ly), ln, font=lead_font, fill=INK)
        ly += 33
    deck_font = F_BODY(14)
    deck_lines = split_lines(
        draw, LEAD_DECK, deck_font, SHEET_W - 2 * MARGIN)
    dy = ly + 4
    for ln in deck_lines[:3]:
        draw.text((MARGIN, dy), ln, font=deck_font, fill=INK)
        dy += 17
    total += 1
    rule(draw, MARGIN, SHEET_W - MARGIN, dy + 6, 1)

    # ---- Column flow: sections are dealt to fixed columns so every
    # section header (WORLD, POLITICS, MARKETS, TECH & SCIENCE, CLIMATE,
    # SPORT, CULTURE) appears on the page. -------------------------------
    col_y0 = dy + 14
    col_y1 = 840
    head_font = F_HEAD(12)
    sum_font = F_BODY(10)
    head_lh, sum_lh, gap = 14, 12, 5
    sect_font = F_SANSB(11)
    col_xs = [MARGIN + i * (COL_W + GUTTER) for i in range(COLS)]
    for i in range(1, COLS):
        x = col_xs[i] - GUTTER // 2
        draw.line([(x, col_y0), (x, col_y1)], fill=(200, 200, 200), width=1)

    def place_section_header(col, y, title):
        draw.rectangle([col_xs[col], y, col_xs[col] + COL_W, y + 18], fill=INK)
        draw.text((col_xs[col] + 5, y + 3), title, font=sect_font, fill=PAPER)
        return y + 18 + 4

    def block_height(head_lines, sum_lines):
        return len(head_lines) * head_lh + len(sum_lines) * sum_lh + gap

    # (section title, max stories) per column.
    PLAN = [
        [("WORLD", 10)],
        [("POLITICS", 10)],
        [("MARKETS", 7), ("CLIMATE", 4)],
        [("TECH & SCIENCE", 4), ("SPORT", 4), ("CULTURE", 3)],
    ]
    bank = dict(SECTIONS)
    for col, slots in enumerate(PLAN):
        y = col_y0
        x = col_xs[col]
        for title, limit in slots:
            y = place_section_header(col, y, title)
            placed = 0
            for head, summ in bank[title]:
                if placed >= limit:
                    break
                h_lines = trim_to_lines(draw, head, head_font, COL_W, 2)
                s_lines = trim_to_lines(draw, summ, sum_font, COL_W, 2)
                bh = block_height(h_lines, s_lines)
                if y + bh > col_y1:
                    continue  # a shorter later story may still fit
                hy = y
                for ln in h_lines:
                    draw.text((x, hy), ln, font=head_font, fill=INK)
                    hy += head_lh
                sy = hy + 1
                for ln in s_lines:
                    draw.text((x, sy), ln, font=sum_font, fill=INK)
                    sy += sum_lh
                y = sy + gap
                total += 1
                placed += 1

    # ---- In brief ------------------------------------------------------
    brief_y0 = 850
    draw.rectangle([MARGIN, brief_y0, SHEET_W - MARGIN, brief_y0 + 18],
                   fill=ACCENT)
    draw.text((MARGIN + 5, brief_y0 + 3), "IN BRIEF",
              font=sect_font, fill=PAPER)
    brief_font = F_SANS(10)
    b_cols = 3
    b_w = (SHEET_W - 2 * MARGIN - (b_cols - 1) * 10) // b_cols
    b_xs = [MARGIN + i * (b_w + 10) for i in range(b_cols)]
    row_y = brief_y0 + 24
    row_h = 13
    max_rows = (980 - row_y) // row_h
    brief_count = 0
    for idx, item in enumerate(BRIEFS):
        r = idx // b_cols
        c = idx % b_cols
        if r >= max_rows:
            break
        text = "\u2022  " + item
        while (draw.textlength(text, font=brief_font) > b_w
               and " " in text.strip()):
            text = text.rsplit(" ", 1)[0] + " \u2026"
        draw.text((b_xs[c], row_y + r * row_h), text,
                  font=brief_font, fill=INK)
        brief_count += 1
    total += brief_count

    # ---- Footer --------------------------------------------------------
    rule(draw, MARGIN, SHEET_W - MARGIN, 986, 1)
    foot_font = F_SANSB(11)
    foot = ("FRIDAY 4 DECEMBER 2026   \u2022   %d STORIES   \u2022   "
            "THE WORLD TODAY" % total)
    tw = draw.textlength(foot, font=foot_font)
    draw.text(((SHEET_W - tw) / 2, 992), foot, font=foot_font, fill=INK)

    return canvas, total


def main():
    image, total = paint()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    image.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print("stories=%d size=%d width=%d height=%d" %
          (total, size, image.width, image.height))


if __name__ == "__main__":
    main()
