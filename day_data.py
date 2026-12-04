"""Data for the 3 December 2026 world-news image.

Every story below was reported on Thursday 3 December 2026 (in some
time zone) by the source named in its ``src`` field.  Wording follows
the primary reports as closely as a one-line summary allows; where
sources disagreed on a toll during the day, the most careful form
("at least ...") is used.  Stories that turned out to belong to
1-2 December are not in this list at all: they are named in the
EXCLUDED box on the picture itself, with the reason.

Each pictured story also carries a ``badge`` - an honesty label for
how well it is sourced: CONFIRMED means two or more independent
outlets report it, OFFICIAL means the source is the body itself
(its own data or statement), REPORTED means a single outlet's
report.  The pictured cards also carry a short ``tag`` shown on the
scene, and the top three carry a one-line ``why``.
"""

# region code -> (label, colour)
REGIONS = {
    "EU": ("EUROPE", (38, 110, 190)),
    "NA": ("N. AMERICA", (196, 60, 60)),
    "LA": ("LATIN AMERICA", (230, 150, 40)),
    "ME": ("MIDDLE EAST", (150, 90, 200)),
    "AF": ("AFRICA", (60, 160, 90)),
    "AP": ("ASIA-PACIFIC", (40, 170, 190)),
    "GL": ("GLOBAL", (220, 200, 70)),
}

# The seven numbers that frame the day, shown under the header.
NUMBER_STRIP = [
    ("419-4", "US House vote for the\nEpstein files bill"),
    ("$2.8bn", "UN appeal to stop famine\nin the Horn of Africa"),
    ("+3.6C", "Pacific sea-surface anomaly\nfor Dec-Feb (WMO)"),
    ("5,366", "Nepal flood death toll\nafter recount"),
    ("~300", "people aboard the boat\nlost off Mauritania"),
    ("41", "elephants found dead\nin Botswana"),
    ("704k", "Ford vehicles recalled\nover CO leak risk"),
]

# Top three stories: big scene cards.
TOP = [
    {
        "n": 1, "region": "EU", "scene": "kyiv",
        "head": "RUSSIA STRIKES KYIV SHOPPING CENTRE",
        "body": "A Russian strike hit the roof of a shopping centre in "
                "Kyiv's Obolon district. Mayor Klitschko confirmed at "
                "least 4 killed; a Kharkiv strike injured 9.",
        "src": "BBC / Reuters",
        "tag": "AT LEAST 4 KILLED", "badge": "CONFIRMED",
        "why": "A daytime hit on a shopping district brings the war "
               "into daily life.",
        "map": (545, 235),
    },
    {
        "n": 2, "region": "ME", "scene": "tanker",
        "head": "TANKER HITS MINE IN STRAIT OF HORMUZ",
        "body": "Iran's IRGC navy said an oil tanker exploded and caught "
                "fire after hitting a sea mine while leaving Hormuz by "
                "a southern route.",
        "src": "Reuters",
        "tag": "SEA MINE", "badge": "REPORTED",
        "why": "A fifth of world oil passes Hormuz; one mine moves "
               "fuel prices.",
        "map": (610, 300),
    },
    {
        "n": 3, "region": "NA", "scene": "chip",
        "head": "NVIDIA TESTIMONY CLASH IN WASHINGTON",
        "body": "Lawmakers say Nvidia's top lawyer contradicted CEO "
                "Jensen Huang over China chip sales and an alleged spy "
                "who asked Huang for a job.",
        "src": "Reuters / AP / BBC",
        "tag": "CHINA CHIPS", "badge": "CONFIRMED",
        "why": "China chip access is the hinge of the AI race; "
               "testimony sets it.",
        "map": (185, 260),
    },
]

# Next ten stories: smaller scene cards, numbered 4-13.
MID = [
    {
        "n": 4, "region": "ME", "scene": "ballot",
        "head": "EISENKOT BACK ON TRACK IN ISRAEL",
        "body": "Six of Bennett's MPs broke away to negotiate with "
                "PM-elect Eisenkot on a government without "
                "Netanyahu.",
        "src": "Reuters / AP",
        "tag": "6 MPS BREAK AWAY", "badge": "CONFIRMED",
    },
    {
        "n": 5, "region": "GL", "scene": "thermo",
        "head": "STRONGEST EL NINO SINCE THE 1950s",
        "body": "WMO confirmed the strongest El Nino on record; "
                "49m more people may face acute food insecurity "
                "by end-2027.",
        "src": "WMO / Reuters",
        "tag": "RECORD EL NINO", "badge": "OFFICIAL",
    },
    {
        "n": 6, "region": "AP", "scene": "flood",
        "head": "NEPAL CONFIRMS 4,000 MORE DEAD",
        "body": "Nearly 4,000 listed missing after August's floods "
                "are now confirmed dead, lifting Nepal's toll "
                "to 5,366.",
        "src": "BBC",
        "tag": "TOLL NOW 5,366", "badge": "REPORTED",
    },
    {
        "n": 7, "region": "EU", "scene": "shield",
        "head": "DENMARK-FRANCE NUCLEAR PACT",
        "body": "PM Frederiksen meets Macron today to sign a "
                "declaration of intent on nuclear deterrence "
                "cooperation.",
        "src": "Reuters",
        "tag": "DETERRENCE PACT", "badge": "REPORTED",
    },
    {
        "n": 8, "region": "NA", "scene": "folder",
        "head": "EPSTEIN FILES BILL CLEARS CONGRESS",
        "body": "The Senate passed the Epstein Files Transparency "
                "Act II unanimously, a day after the House backed "
                "it 419-4.",
        "src": "Reuters",
        "tag": "HOUSE VOTE 419-4", "badge": "REPORTED",
    },
    {
        "n": 9, "region": "EU", "scene": "medal",
        "head": "NORWAY OUSTS NOBEL PEACE CHAIR",
        "body": "Labour removed Jorgen Watne Frydnes as Nobel Peace Prize "
                "committee head - a first in the prize's 125 years.",
        "src": "BBC",
        "tag": "FIRST IN 125 YEARS", "badge": "REPORTED",
    },
    {
        "n": 10, "region": "NA", "scene": "gavel",
        "head": "TOP COURT DIVIDED ON RIFLE BANS",
        "body": "US Supreme Court justices signalled scepticism and "
                "division over state bans on powerful semi-automatic "
                "rifles.",
        "src": "Reuters / BBC",
        "tag": "RIFLE BANS", "badge": "CONFIRMED",
    },
    {
        "n": 11, "region": "AP", "scene": "jet",
        "head": "JAPAN ALERT AFTER CHINA PATROLS",
        "body": "Tokyo stays alert after China's readiness patrols; "
                "Japan scrambled jets at an H-6 bomber and two Y-9s.",
        "src": "Reuters",
        "tag": "JETS SCRAMBLED", "badge": "REPORTED",
    },
    {
        "n": 12, "region": "AP", "scene": "flags",
        "head": "XI TELLS KIM: 'STEADFAST SUPPORT'",
        "body": "Xi and Kim agreed to deepen cooperation as Kim "
                "made his first state visit to China in over "
                "a decade.",
        "src": "AP",
        "tag": "STATE VISIT", "badge": "REPORTED",
    },
    {
        "n": 13, "region": "AP", "scene": "parliament",
        "head": "INDIA CLEARS PARLIAMENT EXPANSION",
        "body": "MPs cleared delimitation bills to expand parliament, "
                "a reform called one of India's biggest in decades.",
        "src": "BBC",
        "tag": "SEATS EXPAND", "badge": "REPORTED",
    },
]

# Remaining stories: numbered text list. (number, region, headline, detail, source)
LIST = [
    (14, "AP", "Malaysia ex-PM Muhyiddin acquitted of sedition",
     "charge dropped after royal pardon; full acquittal granted", "Reuters"),
    (15, "AF", "UN chief seeks $2.8bn to avert Horn famine",
     "Sudan, S. Sudan, Somalia flagged; 19m in Sudan acutely insecure", "AP"),
    (16, "AF", "Hundreds feared dead in boat off Mauritania",
     "boat left Bargny, Senegal with ~300 people bound for Europe", "BBC"),
    (17, "AF", "Botswana probes 41 dead elephants",
     "animals found in Central Kalahari; water pump failure investigated", "BBC"),
    (18, "EU", "Russia strikes 2 cargo ships off Odesa",
     "Moscow says the Black Sea vessels carried weapons for Ukraine", "Reuters"),
    (19, "NA", "Kuwait drone evaded US defences - Army review",
     "Iran drone killed 6 US troops on 1 Mar; 'every effort' made", "AP"),
    (20, "ME", "Nvidia chips trained satellite AI vs US bases",
     "Iran-owned Chinese satellite AI targeted US bases, docs show", "CNBC"),
    (21, "NA", "US cuts UBL UAE branches' dollar access",
     "helped Iran evade sanctions with $100ms in transfers", "Reuters"),
    (22, "EU", "Poland urges NATO missile-shootdown plan",
     "Warsaw wants Russian missiles and drones stopped before Europe", "AP"),
    (23, "EU", "Vatican panel faults Church on abuse survivors",
     "victims feel manipulated, 'much remains to be done'", "Reuters"),
    (24, "GL", "Tech giants urge post-quantum encryption now",
     "NSA warned AI discoveries could threaten today's encryption", "BBC"),
    (25, "AF", "UAE withdraws from Sudan 'Quad' peace group",
     "Emirates leaves the bloc over how to end Sudan's war", "Reports"),
    (26, "LA", "Paraguay ex-first lady charged with laundering",
     "charge follows the Ueno bank collapse", "AFP / BBC"),
    (27, "LA", "Cubans scavenge a sunken cargo ship",
     "people brave the sea for goods amid deep shortages", "BBC"),
    (28, "LA", "Chile frees French athletes in geoglyph case",
     "judge freed pair held after posing at an off-bounds geoglyph", "BBC"),
    (29, "AF", "122 bodies found in Cape Town funeral probe",
     "South Africa police investigate suspected funeral parlour fraud", "BBC"),
    (30, "EU", "Serbia's NIS seeks US sanctions waiver",
     "Russian-owned oil firm wants cover past the 11 Dec expiry", "Reuters"),
    (31, "NA", "US 'not inviting' IMF, World Bank to G20",
     "not invited to Trump's 14-15 Dec Miami summit - Bloomberg", "Reuters"),
    (32, "EU", "Ford to end Cologne car making in Jun 2028",
     "German plant decision lands as a wider industrial warning", "Reports"),
    (33, "EU", "Britain bans smart glasses from Parliament",
     "camera wearables barred at Westminster from 7 Dec", "Reuters"),
    (34, "NA", "Fort Hood execution set for 5 Dec",
     "appeals court let the Army proceed against Nidal Hasan", "Reuters / WSJ"),
    (35, "AF", "Uganda music legend Chameleone dies at 47",
     "tributes for singer Jose Chameleone, a national star", "BBC"),
    (36, "AP", "Chinese cuisine wins UNESCO heritage status",
     "China's cuisine joins the UN cultural heritage list", "BBC"),
]

# Reported-at times (UTC) for a few stories, from the reports themselves.
TIMELINE = [
    ("06:36", "Muhyiddin acquitted (14)"),
    ("08:42", "Kyiv shopping centre (1)"),
    ("08:50", "NIS waiver bid (30)"),
    ("09:49", "Record El Nino (5)"),
    ("10:37", "Nobel chair ousted (9)"),
    ("11:04", "Rifle-ban case (10)"),
]

# Checked and deliberately left out: not 3 December news.
EXCLUDED = [
    "Buffett death - announced 2 Dec",
    "Spain PM Sanchez steps down - earlier this week",
    "West Bank church attacks - 1 Dec",
    "Epstein $35m settlement - approved 2 Dec",
    "Syria US-aid eligibility - decided 20 Nov",
]

# Map pins for stories 14-36 (stories 1-3 carry their own pins in TOP).
PINS = {
    4: (625, 315), 5: (500, 430), 6: (690, 320), 7: (520, 225),
    8: (200, 270), 9: (525, 200), 10: (190, 280), 11: (810, 290),
    12: (790, 275), 13: (685, 330), 14: (745, 385), 15: (600, 395),
    16: (470, 360), 17: (565, 445), 18: (560, 250), 19: (615, 310),
    20: (620, 295), 21: (630, 305), 22: (545, 230), 23: (535, 270),
    24: (300, 250), 25: (580, 380), 26: (330, 470), 27: (240, 330),
    28: (310, 500), 29: (560, 480), 30: (540, 240), 31: (205, 290),
    32: (530, 220), 33: (515, 215), 34: (180, 285), 35: (585, 410),
    36: (770, 300),
}
