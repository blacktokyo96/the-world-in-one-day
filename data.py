"""The edition's data: every claim below is sourced in
campaigns/news-image-20261203-RESEARCH.md.
"""

DATE = "Thursday 3 December 2026"
DATELINE = "3 DECEMBER 2026"

MASTHEAD_L = "THE WORLD IN ONE DAY"
MASTHEAD_R = "32 STORIES \u00b7 12 REGIONS \u00b7 SOURCED ON EVERY STORY \u00b7 TIMES UTC"

DECK = ("25 killed in Ukraine \u00b7 Kim leaves China by train \u00b7 224 feared dead "
        "off Mauritania \u00b7 November past 2\u00b0C \u00b7 Clipper passes Earth tonight")

NUMBERS = [
    ("25", "KILLED ACROSS UKRAINE, WEDNESDAY AND THURSDAY"),
    ("2.05\u00b0C", "NOVEMBER ABOVE THE 1850-1900 AVERAGE"),
    ("224", "FEARED DEAD OFF MAURITANIA, 171 ALIVE"),
    ("20,000+", "GAZA TENTS FLOODED BY THE WINTER STORM"),
    ("3,915", "NEPAL'S MISSING NOW DECLARED DEAD"),
    ("$95.53", "BRENT, UP A THIRD DAY ON HORMUZ RISK"),
]

# number, kicker, headline, deck, source, tag, illustration
CARDS = [
    (1, "EUROPE \u00b7 WAR",
     "Ukraine counts 25 dead after a day of strikes",
     "Ten killed in Kyiv, six at a Kharkiv bus stop, and four more in a daytime "
     "strike on an Obolon mall.",
     "BBC \u00b7 REUTERS", "CONFIRMED", "war"),
    (2, "WORLD \u00b7 CLIMATE",
     "November is the first month above 2\u00b0C",
     "Copernicus puts November 2.05\u00b0C over 1850-1900, past the 1.78\u00b0C record, "
     "with a 2.24\u00b0C day on 23 November.",
     "AFP \u00b7 COPERNICUS", "OFFICIAL", "chart"),
    (3, "EAST ASIA \u00b7 DIPLOMACY",
     "Kim ends his China visit and heads home",
     "His first state visit in 44 years and seventh China trip, after two days of "
     "talks with Xi and a tour of Tianjin.",
     "YONHAP \u00b7 NIS", "REPORTED", "train"),
    (4, "AFRICA \u00b7 MIGRATION",
     "Up to 224 feared dead off Mauritania",
     "A boat that left Senegal on 19 November with about 395 aboard ran aground; "
     "171 survived.",
     "BBC \u00b7 IOM", "REPORTED", "boat"),
    (5, "MIDDLE EAST \u00b7 SECURITY",
     "Houthi missile debris hits a Riyadh tower",
     "Air defences intercepted the cruise missile at 01:59; debris injured two "
     "Saudis and two Egyptians.",
     "SPA \u00b7 ARAB NEWS", "CONFIRMED", "tower"),
    (6, "UNITED STATES \u00b7 TECH",
     "Nvidia's Huang faces 12 hours of questions",
     "Senators asked how AI chips reached China; he said he never told Washington "
     "of his sister's work there.",
     "CBS \u00b7 AL JAZEERA", "REPORTED", "senate"),
    (7, "MIDDLE EAST \u00b7 ENERGY",
     "Iran vows to break the US naval blockade",
     "Its navy chief promised a crushing response, and the foreign ministry cited "
     "Article 51 of the UN Charter.",
     "GUARDIAN \u00b7 TOI", "CLAIM", "tanker"),
    (8, "VATICAN \u00b7 WEST BANK",
     "Pope condemns the West Bank church attacks",
     "Leo called the arson at Taybeh 'racist and anti-Christian' after Israeli "
     "settlers burned the church.",
     "AP \u00b7 TEMPO", "CONFIRMED", "church"),
    (9, "AMERICAS \u00b7 SECURITY",
     "Salvadoran troops move on Haiti's gangs",
     "Haiti deployed them in Carrefour, near Port-au-Prince, to retake ground the "
     "gangs hold.",
     "FRANCE 24", "REPORTED", "helmet"),
    (10, "SPACE \u00b7 SCIENCE",
     "Europa Clipper skims past Earth tonight",
     "It passed about 3,200 km over the Atlantic with all nine instruments on, "
     "bound for Jupiter in 2030.",
     "NASA \u00b7 AFP", "SCHEDULED", "planet"),
    (11, "AFRICA \u00b7 HUNGER",
     "The UN warns famine risk is rising",
     "19 million people in Sudan face acute hunger, and Guterres sought another "
     "$2.8 billion.",
     "UN \u00b7 AL JAZEERA", "OFFICIAL", "hunger"),
    (12, "ASIA \u00b7 SECURITY",
     "Japan rejects China's East China Sea claims",
     "Beijing flew what it called combat-readiness patrols near the Senkakus; "
     "Tokyo did not comment.",
     "SCMP \u00b7 REUTERS", "REPORTED", "jets"),
]

# number, region, one-line brief, source
BRIEFS = [
    (13, "NORTH AMERICA", "Senate passes the Epstein files bill", "NBC"),
    (14, "EUROPE", "Russia says it downed 918 Ukrainian drones", "REUTERS"),
    (15, "EAST ASIA", "Kim Keon Hee's 5-year term upheld", "YONHAP"),
    (16, "SOUTH ASIA", "Nepal declares 3,915 missing dead", "DPA"),
    (17, "MIDDLE EAST", "Storm floods 20,000+ tents in Gaza", "REUTERS"),
    (18, "SOUTH ASIA", "India votes to enlarge parliament", "AP"),
    (19, "SOUTH ASIA", "Sri Lanka's flood toll passes 355", "ADA DERANA"),
    (20, "NORTH AMERICA", "US jobless claims fall to 181,000", "LABOR DEPT"),
    (21, "GLOBAL", "El Ni\u00f1o strongest since 1950", "WMO"),
    (22, "LATIN AMERICA", "Baja floods: 257 rescued, 231 out", "EURONEWS"),
    (23, "OCEANIA", "M5.3 quake shakes Mackay", "ABC"),
    (24, "SOUTHEAST ASIA", "Cambodia seizes 3 North Korea ships", "NK NEWS"),
    (25, "MARKETS", "Dow +321; Nasdaq -0.4%; Nvidia -3%", "INVESTOPEDIA"),
    (26, "GLOBAL", "Nusseibeh puts Sudan first in UN bid", "AL JAZEERA"),
    (27, "SOUTH ASIA", "ADB lends $350m for 1,540 schools", "ADB"),
    (28, "AFRICA", "Tigray '97 killed' claim unverified", "FACT-CHECK"),
    (29, "EUROPE", "Salvini: 'Islamic hatred' top problem", "AL JAZEERA"),
    (30, "SOUTHEAST ASIA", "Muhyiddin cleared of sedition", "STRAITS TIMES"),
    (31, "NORTH AMERICA", "Fort Hood gunman execution cleared", "FRANCE 24"),
    (32, "MIDDLE EAST", "Syria navy chief killed in exercise", "GULF NEWS"),
]

# time, label, two lines
TIMELINE = [
    ("OVERNIGHT", "RUSSIA SAYS", "918 UKRAINIAN DRONES DOWNED"),
    ("01:59", "RIYADH", "DEBRIS HITS AN OFFICE TOWER"),
    ("MORNING", "SEOUL", "KIM KEON HEE TERM UPHELD"),
    ("DAYTIME", "KYIV", "OBOLON MALL STRIKE KILLS 4"),
    ("AFTERNOON", "PORT-AU-PRINCE", "SALVADORAN TROOPS DEPLOY"),
    ("20:14", "ATLANTIC", "EUROPA CLIPPER PASSES EARTH"),
]

EXCLUDED_HEAD = "NOT 3 DECEMBER, LEFT OUT"
EXCLUDED = ("Buffett (95) and Michael Caine (89) died 1 Dec \u00b7 Estonia shut its Narva "
            "crossing 1 Dec \u00b7 Kim reached Beijing 1 Dec \u00b7 the US House passed the "
            "Epstein bill 2 Dec \u00b7 the UN's Lebanon war-crimes report came out 1 Dec "
            "\u00b7 China's space-weapon test was fired in October")

NOTE = ("Every story happened or was first reported on Thursday 3 December 2026, in some "
        "time zone. Scenes are drawn, not photographs.")

LEGEND = ("CONFIRMED two or more outlets \u00b7 REPORTED one outlet \u00b7 OFFICIAL an "
          "agency's own release \u00b7 CLAIM one side's account \u00b7 SCHEDULED due that day")
