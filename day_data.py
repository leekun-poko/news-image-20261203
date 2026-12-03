"""Data for the 3 December 2026 world-news image.

Every story below was reported on Thursday 3 December 2026 (in some
time zone) by the source named in its ``src`` field.  Wording follows
the primary reports as closely as a one-line summary allows; where
sources disagreed on a toll during the day, the most careful form
("at least ...") is used.  Stories that turned out to belong to
1-2 December are not in this list at all: they are named in the
EXCLUDED box on the picture itself, with the reason.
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
        "map": (545, 235),
    },
    {
        "n": 2, "region": "ME", "scene": "tanker",
        "head": "TANKER HITS MINE IN STRAIT OF HORMUZ",
        "body": "Iran's IRGC navy said an oil tanker exploded and caught "
                "fire after hitting a sea mine while leaving Hormuz by "
                "a southern route.",
        "src": "Reuters",
        "map": (610, 300),
    },
    {
        "n": 3, "region": "NA", "scene": "chip",
        "head": "NVIDIA TESTIMONY CLASH IN WASHINGTON",
        "body": "Lawmakers say Nvidia's top lawyer contradicted CEO "
                "Jensen Huang over China chip sales and an alleged spy "
                "who asked Huang for a job.",
        "src": "Reuters / AP / BBC",
        "map": (185, 260),
    },
]

# Next nine stories: smaller scene cards.
MID = [
    {
        "n": 4, "region": "ME", "scene": "ballot",
        "head": "EISENKOT BACK ON TRACK IN ISRAEL",
        "body": "Six of Bennett's faction broke with him and will negotiate "
                "directly with PM-elect Eisenkot, reviving a government "
                "without Netanyahu.",
        "src": "Reuters / AP",
    },
    {
        "n": 5, "region": "GL", "scene": "thermo",
        "head": "STRONGEST EL NINO SINCE THE 1950s",
        "body": "WMO confirmed this El Nino is the strongest on record. It "
                "may push 49m more people into acute food insecurity "
                "by end-2027.",
        "src": "WMO / Reuters",
    },
    {
        "n": 6, "region": "AP", "scene": "flood",
        "head": "NEPAL CONFIRMS 4,000 MORE DEAD",
        "body": "Nearly 4,000 people listed missing after August's floods "
                "are now confirmed dead, lifting Nepal's toll to 5,366.",
        "src": "BBC",
    },
    {
        "n": 7, "region": "EU", "scene": "shield",
        "head": "DENMARK-FRANCE NUCLEAR PACT",
        "body": "PM Frederiksen meets President Macron today to sign a "
                "declaration of intent to cooperate on nuclear deterrence.",
        "src": "Reuters",
    },
    {
        "n": 8, "region": "NA", "scene": "folder",
        "head": "EPSTEIN FILES BILL CLEARS CONGRESS",
        "body": "The Senate passed the Epstein Files Transparency Act II "
                "unanimously, a day after the House backed it 419-4.",
        "src": "Reuters",
    },
    {
        "n": 9, "region": "EU", "scene": "medal",
        "head": "NORWAY OUSTS NOBEL PEACE CHAIR",
        "body": "Labour removed Jorgen Watne Frydnes as Nobel Peace Prize "
                "committee head - a first in the prize's 125 years.",
        "src": "BBC",
    },
    {
        "n": 10, "region": "NA", "scene": "gavel",
        "head": "TOP COURT DIVIDED ON RIFLE BANS",
        "body": "US Supreme Court justices signalled scepticism - and "
                "division - over state bans on powerful semi-automatic rifles.",
        "src": "Reuters / BBC",
    },
    {
        "n": 11, "region": "AP", "scene": "jet",
        "head": "JAPAN ALERT AFTER CHINA PATROLS",
        "body": "Tokyo stays alert after China cited 'provocations' for "
                "combat-readiness air patrols; Japan scrambled jets at an "
                "H-6 bomber and two Y-9s.",
        "src": "Reuters",
    },
    {
        "n": 12, "region": "AP", "scene": "flags",
        "head": "XI TELLS KIM: 'STEADFAST SUPPORT'",
        "body": "Xi and Kim agreed to deepen cooperation as the North Korean "
                "leader made his first state visit to China in over a decade.",
        "src": "AP",
    },
]

# Remaining stories: numbered text list. (number, region, headline, detail, source)
LIST = [
    (13, "AP", "India clears bills to expand parliament",
     "delimitation reform called one of India's biggest in decades", "BBC"),
    (14, "AP", "Malaysia ex-PM Muhyiddin acquitted of sedition",
     "charge withdrawn after a royal pardon; court granted full acquittal", "Reuters"),
    (15, "AF", "UN chief seeks $2.8bn to avert Horn famine",
     "Sudan, South Sudan, Somalia flagged; 19m in Sudan acutely insecure", "AP"),
    (16, "AF", "Hundreds feared dead in boat off Mauritania",
     "boat left Bargny, Senegal with ~300 people bound for Europe", "BBC"),
    (17, "AF", "Botswana probes 41 dead elephants",
     "animals found in Central Kalahari; water pump failure investigated", "BBC"),
    (18, "EU", "Russia strikes 2 cargo ships off Odesa",
     "Moscow says the Black Sea vessels carried weapons for Ukraine", "Reuters"),
    (19, "NA", "Kuwait drone evaded US defences - Army review",
     "Iranian drone killed 6 US soldiers on 1 Mar; 'every effort' made", "AP"),
    (20, "ME", "Nvidia chips trained satellite AI vs US bases",
     "Iranian-owned Chinese satellite's AI targeted US bases, docs show", "CNBC"),
    (21, "NA", "US cuts UBL UAE branches' dollar access",
     "Treasury: bank helped Iran evade sanctions with $100ms in transfers", "Reuters"),
    (22, "EU", "Poland urges NATO missile-shootdown plan",
     "Warsaw wants Russian missiles and drones stopped before Europe", "AP"),
    (23, "EU", "Vatican panel faults Church on abuse survivors",
     "review: victims feel manipulated; 'much remains to be done'", "Reuters"),
    (24, "GL", "Tech giants urge post-quantum encryption now",
     "NSA warned AI discoveries could threaten today's encryption", "BBC"),
    (25, "AF", "UAE withdraws from Sudan 'Quad' peace group",
     "Emirates leaves the bloc over how to end Sudan's war", "Reports"),
    (26, "LA", "Paraguay ex-first lady charged with laundering",
     "money-laundering charge follows the Ueno bank collapse", "AFP / BBC"),
    (27, "LA", "Cubans scavenge a sunken cargo ship",
     "people brave the sea for goods amid deep shortages", "BBC"),
    (28, "LA", "Chile frees French athletes in geoglyph case",
     "judge freed pair held after posing at an off-bounds geoglyph", "BBC"),
    (29, "AF", "122 bodies found in Cape Town funeral probe",
     "South Africa police investigate suspected funeral parlour fraud", "BBC"),
    (30, "EU", "Serbia's NIS seeks US sanctions waiver",
     "Russian-owned oil firm wants cover past the 11 Dec expiry", "Reuters"),
    (31, "NA", "US 'not inviting' IMF, World Bank to G20",
     "heads left off Trump's 14-15 Dec Miami summit, Bloomberg reports", "Reuters"),
    (32, "EU", "Ford to end Cologne car making in Jun 2028",
     "German plant decision lands as a wider industrial warning", "Reports"),
    (33, "EU", "Britain bans smart glasses from Parliament",
     "camera wearables barred across Westminster estate from 7 Dec", "Reuters"),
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
    "Warren Buffett's death - announced 2 Dec",
    "Spain PM Sanchez steps down - earlier this week",
    "West Bank church attacks - 1 Dec",
    "Epstein estate $35m settlement - approved 2 Dec",
    "Syria US-aid eligibility - decided 20 Nov, published 2 Dec",
]

# Map pins for stories 13-36 (stories 1-3 carry their own pins in TOP).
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
