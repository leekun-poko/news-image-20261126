# Story data for the 26 November 2026 world-news image.
# Every item below was reported on Thursday 26 November 2026 (in some time
# zone) by the source named on its card. Numbers are as those reports gave
# them. Compiled from Reuters, AP, BBC, Euronews, Japan Times and NDTV
# coverage of that day.

# region key -> (label, colour)
REGIONS = {
    "AM": ("AMERICAS", (38, 92, 158)),
    "EU": ("EUROPE", (122, 62, 157)),
    "ME": ("MIDDLE EAST", (196, 110, 24)),
    "AF": ("AFRICA", (34, 132, 76)),
    "AP": ("ASIA-PACIFIC", (178, 44, 54)),
    "SP": ("SPORT", (24, 138, 148)),
}

# (number, region, scene, headline, body, source)
TOP3 = [
    (1, "AM", "tariff",
     "US unveils tariffs of up to 40% on 14 economies",
     "After an eight-month probe into excess capacity, Washington set new "
     "tariffs on China, the EU, Japan, India and 10 others. Trading "
     "partners protested and hit back the same day.",
     "Reuters / AP"),
    (2, "AM", "storm",
     "Thanksgiving storm postpones Macy's parade a first in 100 years",
     "Rain, wind and flooding battered both coasts: 900,000+ homes lost "
     "power, 2,200+ flights delayed and 400 cancelled.",
     "AP"),
    (3, "ME", "refinery_attack",
     "Houthis strike Saudi ports and the Ras Tanura refinery",
     "A projectile hit Jizan port; drones near Jeddah and missiles over "
     "Riyadh were intercepted. Oil rose on supply fears.",
     "Reuters / ANI"),
]

MID = [
    (4, "AP", "satellite",
     "SpaceX cleared to launch 1 million satellites",
     "A million satellites for orbital data centres by 2040; scientists warn of crowded orbits.",
     "Reuters"),
    (5, "EU", "parliament",
     "EU summit ends with no deal on budget or Ukraine loan",
     "Split over the 1.78tn euro budget and a 45bn euro Kyiv loan; talks resume in December.",
     "AP / BBC"),
    (6, "EU", "bank",
     "Hernandez de Cos chosen as next ECB president",
     "Spain's ex-central-bank chief succeeds Lagarde; two board nominees named the same day.",
     "AP / Reuters"),
    (7, "AM", "chart_up",
     "Trump calls pre-election GDP figures 'fake', demands probe",
     "Growth was revised up to 4.3%, yet he accused his own Commerce Dept of rigging the numbers.",
     "Reuters / AP"),
    (8, "AP", "missile",
     "Kim urges wider use of tactical nuclear weapons",
     "Pyongyang's buildup is 'irreversible': tactical weapons for varied missions and domains.",
     "Japan Times"),
    (9, "AF", "tanker_fire",
     "Cairo tanker fire kills 31, injures 21",
     "A fuel tanker overturned on the Ring Road in Giza; the driver was detained.",
     "Reuters / AP"),
    (10, "AP", "depot_blast",
     "Blast at Bangkok oil depot injures at least 9",
     "Explosion and fire at a major oil facility; four critical, residents evacuated.",
     "AP"),
    (11, "AP", "mine",
     "Flooded Indonesian gold mine: 16 dead, 10 missing",
     "Rescuers battled darkness and floodwater in an illegal mine; search goes on.",
     "AP"),
    (12, "AM", "gavel",
     "Judge blocks FCC early review of eight ABC stations",
     "Early licence review halted; ABC calls it retaliation for disliked coverage.",
     "AP"),
    (13, "AM", "ballot",
     "Second judge blocks new birthright-citizenship order",
     "Enforcement barred against a certified class - a second legal obstacle in one day.",
     "Japan Times"),
    (14, "EU", "cinema",
     "Depardieu ordered to stand trial in France",
     "To stand trial for rape and sexual assault, in a major #MeToo-era case.",
     "AP"),
    (15, "AP", "tower_fire",
     "Hong Kong marks a year since the fire that killed 168",
     "Flowers at Wang Fuk Court, a year after the blaze; officials warn against 'disorder'.",
     "BBC / AP"),
]

LIST = [
    (16, "EU", "Zelensky questions 'strange' Trump-Putin friendship", "BBC interview: Kyiv says US not pushing Russia hard enough.", "BBC"),
    (17, "EU", "Russian refinery burns after drone attack in Krasnodar", "Slavyansk ECO unit badly damaged in the 26 Nov strike.", "Reuters"),
    (18, "ME", "Two Italian technicians killed by Iranian drone in Kuwait", "Rheinmetall staff died in Thursday's attack, Rome said.", "Reuters"),
    (19, "AM", "Army detonates 5 tons of lead azide in Iowa; EPA tests due", "68 ageing barrels destroyed; no airborne lead found at first.", "Reuters / AP"),
    (20, "AF", "Guinea-Bissau delays elections by about two years", "Military rulers push the vote to Nov 2028, a year after the coup.", "Reuters"),
    (21, "AP", "Bangladesh garment protests spread; brands shift $254m of orders", "Wage hike missed demands; losses top $400m, orders move to India.", "Reuters"),
    (22, "EU", "UK net migration falls to 77,000, lowest since 1997 bar Covid", "New figures show the sharpest drop in decades.", "NDTV / ONS"),
    (23, "AF", "Congo Ebola cases pass 12,000, the worst outbreak on record", "Violence in Ituri forces some response teams to evacuate.", "AP"),
    (24, "AM", "Musk pledges two SpaceX shares to every US child", "The gift promise was valued at about $18bn.", "Reuters"),
    (25, "AM", "Black Friday carts mix gifts with necessities as AI steers clicks", "Higher costs change how America shops the sales.", "AP"),
    (26, "EU", "Man guilty of attempted murders of 14 on London-bound train", "Ten of the victims were attacked on the train itself.", "AP"),
    (27, "AP", "China's third Type 095 submarine readied at Huludao", "Satellite imagery shows the undersea balance shifting.", "Janes via Daily Mirror"),
    (28, "ME", "Israeli strike kills Hamas security official and family in Gaza", "The strike hit Gaza City on Thursday.", "NDTV"),
    (29, "AP", "Myanmar rejects 'inappropriate' parts of genocide ruling", "Its leader said the country will not comply with those parts.", "Japan Times"),
    (30, "EU", "Farmers drive tractors into Brussels over farm-subsidy cuts", "About 200 union representatives marched during the summit.", "Euronews"),
    (31, "AP", "North Korea gives Swiss diplomat 48 hours to leave", "Move follows Swiss sanctions over a Wonsan children's camp.", "AP"),
    (32, "SP", "Bears stun Lions 39-35 with a touchdown 3 seconds from time", "Williams to Odunze wins Thanksgiving; Gibbs ran for 205 yards.", "AP / CBS"),
]

NUMBERS = [
    ("40%", "top new US tariff rate"),
    ("900,000", "US homes without power"),
    ("168", "Hong Kong fire victims"),
    ("31", "killed in Cairo tanker fire"),
    ("12,021", "Congo Ebola cases"),
    ("1,000,000", "SpaceX satellites approved"),
    ("EUR 45bn", "Ukraine loan still blocked"),
]

TIMELINE = [
    ("01 UTC", "Iowa blast tests pending"),
    ("06 UTC", "Bangkok depot explosion"),
    ("11 UTC", "Cairo tanker fire toll rises"),
    ("16 UTC", "Trump demands GDP probe"),
    ("17 UTC", "Depardieu trial ordered"),
    ("18 UTC", "Parade postponed, NY"),
    ("20 UTC", "Train-attack verdict, UK"),
    ("23 UTC", "EU summit ends, no deal"),
]

EXCLUDED = [
    "Spain's election preview - the vote itself is Sunday 29 Nov, not 26 Nov.",
    "New Zealand's deadlocked election result - first reported 27 Nov.",
    "Altria / Imperial Brands bid talk - shares moved on the 27 Nov report.",
    "COP31 collapse - the talks failed over the preceding weekend, before 26 Nov.",
]

# map pins: story number -> (x, y) in a 1000x340 equirectangular sketch
PINS = {
    1: (252, 128), 2: (268, 104), 3: (565, 150), 4: (238, 168), 5: (478, 82),
    6: (462, 108), 7: (246, 140), 8: (825, 115), 9: (545, 165), 10: (765, 185),
    11: (795, 205), 12: (258, 118), 13: (240, 118), 14: (468, 92), 15: (815, 155),
    16: (528, 84), 17: (566, 92), 18: (575, 145), 19: (196, 112), 20: (440, 190),
    21: (735, 165), 22: (452, 74), 23: (530, 215), 24: (206, 148), 25: (222, 132),
    26: (458, 84), 27: (810, 120), 28: (555, 155), 29: (750, 170), 30: (486, 98),
    31: (828, 118), 32: (224, 100),
}
