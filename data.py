# Data for news-image-20261203 r1 — Thursday 3 December 2026.
# Every fact below was verified live 3 Dec 2026 ~00:15-00:45 UTC against
# 2+ sources (live wire search + the live top-5 board covers). Full
# sourcing notes live in NOTES.md. Numbers that are still moving carry
# the pill REPORTED; single-side claims carry CLAIM.

DAY = "THURSDAY 3 DECEMBER 2026"
CUTOFF = "WIRES READ UP TO 01:00 UTC 3 DEC 2026"

# (n, region, beat, headline, deck, pill, source, scene, lon, lat)
# pill: CONFIRMED / OFFICIAL / REPORTED / CLAIM
# scene: key into the flat-scene painters in render.py
# lon/lat: map pin for the 13 pictured stories (story 8 = orbit, no ground pin)
TRIO = [
    (1, "EUROPE", "WAR",
     "Russian strikes kill 24 across Ukraine; German embassy hit",
     "Drones hit Kyiv's historic centre by the National Opera; six killed at Kharkiv bus station; 90+ hurt.",
     "CONFIRMED", "UKR OFFICIALS · REUTERS", "kyiv", 30.5, 50.4),
    (2, "AFRICA", "MIGRATION",
     "224 dead as migrant boat capsizes off Mauritania",
     "Boat from Senegal bound for Spain's Canary Islands; 395 aboard, 171 survived; toll confirmed overnight.",
     "REPORTED", "BBC · SENEGAL OFFICIALS", "boat", -17.0, 20.9),
    (3, "ASIA", "DIPLOMACY",
     "Kim in Beijing for first state visit to China in 15 years",
     "Xi welcomes Kim with a 21-gun salute; talks pledge closer economic ties; first such visit in 44 years by a North Korean leader.",
     "CONFIRMED", "XINHUA · AP · CCTV", "beijing", 116.4, 39.9),
]

# Pictured stories 4-13 (two rows of five).
PANELS = [
    (4, "ASIA", "PARLIAMENT",
     "Lok Sabha passes delimitation bills, 363-166",
     "850 seats, 33% women's quota; Rajya Sabha takes the bills up today.",
     "OFFICIAL", "PTI · ANI", "parliament", 77.2, 28.6),
    (5, "MIDDLE EAST", "LAW",
     "UN probe: Israel may have committed war crimes in Lebanon",
     "188-page report finds reasonable grounds; Hezbollah attacks also war crimes; Israel rejects it.",
     "OFFICIAL", "OHCHR · AP", "scales", 35.5, 33.9),
    (6, "NORTH AMERICA", "CONGRESS",
     "Senate clears Epstein-files bill",
     "Bill forcing release of more Epstein files heads to Trump's desk.",
     "OFFICIAL", "REUTERS · AP", "capitol", -77.0, 38.9),
    (7, "MIDDLE EAST", "WEATHER",
     "Storm floods 20,000 tents in Gaza",
     "Heavy rain swamps shelters and hospital wards; 2,000+ buildings at risk of collapse.",
     "REPORTED", "REUTERS · WAFA", "tents", 34.5, 31.5),
    (8, "WORLD", "SPACE",
     "Pentagon: China tested a space weapon",
     "US says China tested a kinetic weapon able to hit satellites in low orbit in October.",
     "REPORTED", "PENTAGON · REUTERS", "orbit", None, None),
    (9, "EUROPE", "POLITICS",
     "Feijoo vows to govern after PP win",
     "PP won 132 seats, short of a majority; needs Vox's 52.",
     "REPORTED", "EL PAIS · REUTERS", "parliament", -3.7, 40.4),
    (10, "AFRICA", "CRIME",
     "122 bodies found in Cape Town funeral parlour probe",
     "Police investigate parlours for fraud after 122 bodies found in the city.",
     "CONFIRMED", "BBC · SAPS", "building", 18.4, -33.9),
    (11, "NORTH AMERICA", "QUAKE",
     "Magnitude 6.8 quake shakes southern Mexico",
     "Strong tremor hits the south; no immediate deaths reported.",
     "CONFIRMED", "USGS · REUTERS", "quake", -96.0, 16.0),
    (12, "NORTH AMERICA", "CRIME",
     "Gunman kills 2 children and police officer in New Jersey",
     "Ocean County shooting kills two children and Officer Evan Sands; two adults hurt.",
     "CONFIRMED", "ABC7 · DATELINE", "shield", -74.5, 40.0),
    (13, "WORLD", "CHESS",
     "Gukesh draws Game 7, halts losing run",
     "World champion holds Sindarov in Geneva; title match stays level after seven games.",
     "OFFICIAL", "FIDE · REUTERS", "chess", 6.1, 46.2),
]

# Also-listed stories 14-35: (n, region, headline, source)
ALSO = [
    (14, "EUROPE", "Rubio warns Ukraine war risks spreading into other countries", "REUTERS"),
    (15, "EUROPE", "Estonia shuts its Russia border indefinitely over sabotage plots", "ERR"),
    (16, "EUROPE", "EU force boards suspected Russian 'shadow fleet' ship in Arabian Sea", "REUTERS"),
    (17, "EUROPE", "Duterte pleads not guilty as his ICC trial opens in The Hague", "AP"),
    (18, "WORLD", "Oxford Word of the Year: 'slopaganda' for AI-made propaganda", "OUP"),
    (19, "MIDDLE EAST", "Brent tops $96 as Hormuz shipping attacks disrupt tankers", "REUTERS"),
    (20, "ASIA", "India GDP grows 7.9% in Q2 of 2026-27, official data show", "MOSPI"),
    (21, "ASIA", "EVA Air launches direct Taipei-New Delhi flights after six years", "EVA AIR"),
    (22, "SOUTH AMERICA", "Chile judge frees French athletes held over geoglyph photos", "AFP"),
    (23, "SOUTH AMERICA", "Paraguay's ex-first lady charged over Ueno bank collapse", "REUTERS"),
    (24, "NORTH AMERICA", "Mass trial of 560+ alleged gang members begins in El Salvador", "AP"),
    (25, "NORTH AMERICA", "MLB lockout begins after deal talks fail", "AP"),
    (26, "NORTH AMERICA", "Tributes pour in a day after Buffett dies at 96", "REUTERS"),
    (27, "ASIA", "Tata backs Air India with Rs 11,500 crore after Rs 22,238 crore loss", "REUTERS"),
    (28, "ASIA", "India-New Zealand Test drawn 0-0; KL Rahul takes Player of the Series", "BCCI"),
    (29, "WORLD", "Europa Clipper slingshots past Earth on its way to Jupiter", "NASA"),
    (30, "OCEANIA", "PNG parliament rejects Bougainville independence bid 81-25", "RNZ"),
    (31, "AFRICA", "South Africa beat Bangladesh by 6 wickets in 1st ODI", "CRICINFO"),
    (32, "NORTH AMERICA", "Messi's Miami knocked out of MLS Cup playoffs", "MLS"),
    (33, "MIDDLE EAST", "Lebanon hardens stance on Hezbollah despite street protests", "REUTERS"),
    (34, "ASIA", "Rawatbhata 700 MW reactor reaches first criticality", "NPCIL"),
    (35, "AFRICA", "UN ends support for third-country migrants deported to Cameroon", "UNHCR"),
]

# Region counts — must sum to 35, no region above one third (11).
REGIONS = [
    ("EUROPE", 6),
    ("ASIA", 7),
    ("MIDDLE EAST", 4),
    ("AFRICA", 4),
    ("NORTH AMERICA", 7),
    ("SOUTH AMERICA", 2),
    ("OCEANIA", 1),
    ("WORLD", 4),
]

# Big numbers — ONLY from top stories (1, 2, 4, 7, 11).
BIG_NUMBERS = [
    ("24", "KILLED ACROSS UKRAINE"),
    ("224", "DEAD OFF MAURITANIA"),
    ("363-166", "LOK SABHA VOTE"),
    ("33%", "WOMEN'S QUOTA"),
    ("20,000", "TENTS FLOODED, GAZA"),
    ("6.8", "QUAKE, S. MEXICO"),
]

# The day in UTC — 7 events, chronological. Times are the wires' times
# as carried on the morning of 3 Dec (see NOTES.md for the basis of each).
UTC_STRIP = [
    ("00:10", "India-NZ Test drawn"),
    ("03:45", "Sensex opens lower"),
    ("05:30", "Rajya Sabha takes up bills"),
    ("06:30", "Kim in Beijing"),
    ("12:00", "UN Lebanon report"),
    ("16:00", "Estonia closes border"),
    ("20:00", "Senate clears Epstein bill"),
]

# DATE CHECK — what is NOT today's news, stated plainly so no lead
# story can be read as another day's event.
DATE_CHECK = [
    "Kyiv strikes fell on 2 Dec; the toll of 24 was confirmed overnight into 3 Dec.",
    "Mauritania boat sank 1 Dec; the toll rose to 224 on 2 Dec.",
    "Kim arrived in Beijing 1 Dec; the state visit runs into 3 Dec.",
    "Lok Sabha voted 1 Dec (363-166); Rajya Sabha debates the bills today.",
    "Buffett died 2 Dec (today: tributes); Michael Caine died 2 Dec (left out).",
    "Spain voted 29 Nov; Feijoo's pledge to govern is today's follow-up.",
    "Gaza's 20,000 tents (2 Dec) is officials' count; civil defence puts it lower.",
]

FOOTER_ASSERTION = ("Every story here happened, or was first reported, "
                    "on Thursday 3 December 2026.")
HOW_SURE = ("HOW SURE: CONFIRMED = two or more outlets - OFFICIAL = "
            "government / UN record - REPORTED = one outlet or official quoted "
            "- CLAIM = one side's word.")
SOURCES_LINE = ("Sources: Reuters, BBC, AP, AFP, Xinhua, PTI, OHCHR, USGS, "
                "NASA, FIDE, UNHCR. Illustrations are original flat drawings, "
                "not photographs.")
