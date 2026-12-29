import json
import os
import re
from collections import Counter

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth04-pirates-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

STYLE_BASE = (
    "Ultra-realistic 35mm Kodak live-action cinema film still, natural film grain, "
    "optical lens depth, authentic human skin and fabric textures, dramatic theatrical lighting, "
    "strictly NO anime, NO cartoon, NO illustration, NO CGI look, NO text or subtitles"
)

SHOTS = {
    "A1_worms_eye_extreme_low": {"cat": "A", "desc": "18mm anamorphic worm's-eye extreme low-angle shot from ground/sand/plank level tilting sharply upward, foreground elements framing bottom edge, towering vertical scale"},
    "A2_gods_eye_top_down_90": {"cat": "A", "desc": "28mm 90-degree vertical top-down bird's-eye overhead shot looking straight down, dramatic geometric floor/beach/deck layout and shadows"},
    "A3_crane_diagonal_plunge": {"cat": "A", "desc": "35mm sweeping crane diagonal high-angle plunging shot looking down through foreground foliage, rigging, or wooden rafters into the scene"},
    "A4_deep_focus_3layer_wide": {"cat": "A", "desc": "24mm deep-focus 3-layer cinema wide shot with distinct blurred foreground framing element, sharp midground subject, and atmospheric distant horizon"},
    "B1_diagonal_tracking_sprint": {"cat": "B", "desc": "35mm dynamic diagonal tracking shot with kinetic forward motion, spray/rain/sand kicking up, urgent physical momentum"},
    "B2_dutch_tilt_20_suspense": {"cat": "B", "desc": "35mm intense 20-degree Dutch-tilt canted-angle suspense shot with sharp chiaroscuro shadows and dramatic off-kilter tension"},
    "B3_frame_within_frame_stealth": {"cat": "B", "desc": "50mm stealth frame-within-frame shot peering tightly through foreground wooden window frame, palm fronds, rope rigging, or ship timbers"},
    "B4_foreshortened_impact_24mm": {"cat": "B", "desc": "24mm dramatic wide-angle foreshortened perspective with outstretched hand, prop, shovel, or stepping foot thrusting toward the lens"},
    "C1_first_person_pov": {"cat": "C", "desc": "35mm immersive first-person POV shot from child eye-level looking directly at the subject with subtle foreground shoulder/hand edge"},
    "C2_tight_ots_confrontation": {"cat": "C", "desc": "50mm tight over-the-shoulder shot past foreground character's blurred shoulder onto the facing subject's expressive reaction"},
    "C3_split_diopter_dual_focus": {"cat": "C", "desc": "35mm classic split-diopter dual-focus cinema shot keeping both the sharp close foreground face/prop and the sharp distant threat simultaneously in focus"},
    "C4_reflection_water_glasses": {"cat": "C", "desc": "85mm intimate cinematic shot capturing dramatic light reflections across Jack's round glasses lenses, wet rain puddles, or sea water"},
    "D1_extreme_macro_85mm": {"cat": "D", "desc": "85mm extreme macro close-up with razor-thin bokeh focusing tightly on expressive eyes, trembling hands, gold medallion, treasure map, or key prop"},
    "D2_chiaroscuro_rimlight_silhouette": {"cat": "D", "desc": "50mm dramatic chiaroscuro rim-lit silhouette shot with glowing golden sunlight, storm lightning, or lantern backlight outlining the figures"},
    "D3_ground_level_footstep_rush": {"cat": "D", "desc": "35mm ultra-low ground-skimming 10cm shot tracking bare feet in sand, yellow rain boots splashing puddles, or floorboards"},
    "D4_doorway_hatch_backlight": {"cat": "D", "desc": "35mm dramatic backlit frame through the square wooden floor opening, cabin door, or tree-line archway casting strong theatrical beams"},
}

POOL_DIALOGUE = ["C2_tight_ots_confrontation", "D1_extreme_macro_85mm", "B3_frame_within_frame_stealth", "A4_deep_focus_3layer_wide", "C3_split_diopter_dual_focus", "D2_chiaroscuro_rimlight_silhouette", "B2_dutch_tilt_20_suspense", "A1_worms_eye_extreme_low", "C4_reflection_water_glasses"]
POOL_ACTION = ["B1_diagonal_tracking_sprint", "D3_ground_level_footstep_rush", "A1_worms_eye_extreme_low", "C1_first_person_pov", "B4_foreshortened_impact_24mm", "A2_gods_eye_top_down_90", "D2_chiaroscuro_rimlight_silhouette", "A3_crane_diagonal_plunge", "B2_dutch_tilt_20_suspense"]
POOL_SUSPENSE = ["B2_dutch_tilt_20_suspense", "C1_first_person_pov", "D4_doorway_hatch_backlight", "A3_crane_diagonal_plunge", "B3_frame_within_frame_stealth", "C3_split_diopter_dual_focus", "D1_extreme_macro_85mm", "A1_worms_eye_extreme_low", "D2_chiaroscuro_rimlight_silhouette"]
POOL_PROP = ["D1_extreme_macro_85mm", "C4_reflection_water_glasses", "A2_gods_eye_top_down_90", "B4_foreshortened_impact_24mm", "C1_first_person_pov", "D2_chiaroscuro_rimlight_silhouette", "A4_deep_focus_3layer_wide", "B3_frame_within_frame_stealth"]

# Canonical Wardrobe Tokens (100% synced with MTH 04 Independent Consistency Bible!)
JACK_HOME = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses, light-blue collared shirt, dark-blue jeans, sneakers, brown leather backpack)"
JACK_RAIN = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses, bright yellow hooded rain slicker/raincoat over jeans, yellow rubber rain boots, brown leather backpack)"
JACK_ISLAND = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses, light-blue collared shirt, rolled-up dark-blue jeans, BAREFOOT with NO raincoat and NO boots, brown leather backpack)"
JACK_WET_BOOTS = "Jack (8-year-old boy, rain-drenched messy brown hair, round glasses with raindrops, wet light-blue shirt, drenched dark-blue jeans, yellow rubber rain boots, NO raincoat, wet brown leather backpack)"

ANNIE_HOME = "Annie (7-year-old girl, bright blonde twin pigtails, striped teal-and-white t-shirt, dark-blue jeans, sneakers)"
ANNIE_RAIN = "Annie (7-year-old girl, bright blonde twin pigtails, bright yellow hooded rain slicker/raincoat over striped tee and jeans, bright yellow rubber rain boots)"
ANNIE_ISLAND = "Annie (7-year-old girl, bright blonde twin pigtails, striped teal-and-white t-shirt, dark-blue jeans, STILL WEARING bright yellow rubber rain boots, NO raincoat)"

POLLY = "Polly the Parrot (vivid tropical parrot with lustrous emerald-green wings, crimson-red crest and chest, golden-yellow tail accents, intelligent bright dark eyes)"
BONES = "Cap'n Bones (tall menacing 18th-century pirate captain, black leather eye patch over left eye, tangled dark beard, black tricorn hat, tattered dark-navy captain's coat, wide leather belt with cutlass and flintlock pistols)"
PINKY = "Pinky (wiry scrawny nervous 18th-century pirate deckhand in faded crimson headscarf bandana, stained striped linen shirt, patched breeches)"
STINKY = "Stinky (burly stocky bearded 18th-century pirate deckhand in knit wool sailor cap, ragged brown wool vest over torn beige shirt, heavy sea boots)"
MORGAN = "Morgan le Fay (serene luminous Arthurian enchantress-librarian with long flowing silver-white hair, deep-emerald and midnight-violet velvet hooded cloak with hidden pocket)"

TH_BLUEPRINT = (
    "SPATIAL BLUEPRINT: rustic wooden Magic Tree House interior with rough plank walls, "
    "ONE open square wooden window on the side wall, and ONE square wooden FLOOR OPENING (trapdoor hatch) in the wooden floorboards; "
    "the rope ladder connects EXCLUSIVELY through the square wooden FLOOR OPENING and NEVER hangs from the wall window"
)

# 52 Pure Film Beats covering #001..#893
BEATS = [
    # === CH.01: 1. Too Late! (#001..#133) ===
    {"beat_id": "ch01_b01_bedroom_rain", "range": (1, 16), "camera_side": "INDOOR",
     "static_set": "Cozy Pennsylvania suburban kids' bedroom in afternoon rain, raindrops streaking down glass windowpane, cool grey overcast light indoors",
     "chars": [JACK_HOME, ANNIE_HOME], "absent": ["pirates", "parrot", "Morgan", "tree house"],
     "eyeline": "Jack on left staring out rainy bedroom window, Annie on right urging him excitedly",
     "wardrobe": "Dry indoor clothes (NO raincoats yet)", "mood": "dialogue"},
    {"beat_id": "ch01_b02_bedroom_props", "range": (17, 28), "camera_side": "INDOOR",
     "static_set": "Cozy rainy bedroom desk and open drawer, soft grey window light glinting off a shiny gold 'M' medallion and a blue leather 'M' bookmark as Jack packs them into his brown leather backpack",
     "chars": [JACK_HOME], "absent": ["Annie", "pirates", "parrot", "Morgan", "tree house"],
     "eyeline": "Jack examining the gold medallion and blue leather bookmark closely before placing them in his backpack",
     "wardrobe": "Dry indoor clothes (NO raincoat yet)", "mood": "prop"},
    {"beat_id": "ch01_b03_downstairs_raingear", "range": (29, 34), "camera_side": "INDOOR",
     "static_set": "Suburban house front hallway by the door, grey rainy daylight through front glass as Jack and Annie pull on bright yellow rain slickers and yellow rubber rain boots",
     "chars": [JACK_RAIN, ANNIE_RAIN], "absent": ["pirates", "parrot", "Morgan", "tree house"],
     "eyeline": "Annie on right pulling on yellow rain boots, Jack on left strapping brown backpack over his yellow raincoat",
     "wardrobe": "Bright yellow raincoats + yellow rain boots ON", "mood": "action"},
    {"beat_id": "ch01_b04_rainy_woods_walk", "range": (35, 45), "camera_side": "OUTDOOR",
     "static_set": "Wind-swept rainy Frog Creek Pennsylvania oak woods, heavy rain pelting swaying oak branches and muddy puddles, grey stormy afternoon light, NO tree house visible yet",
     "chars": [JACK_RAIN, ANNIE_RAIN], "absent": ["pirates", "parrot", "Morgan", "tree house"],
     "eyeline": "Jack and Annie leaning forward left-to-right into driving rain and wind along woodland path",
     "wardrobe": "Bright yellow raincoats + yellow rain boots", "mood": "action"},
    {"beat_id": "ch01_b05_spot_climb_oak", "range": (46, 57), "camera_side": "OUTDOOR",
     "static_set": "Tallest ancient oak tree in rainy Frog Creek woods against stormy grey sky, rustic wooden Magic Tree House perched high in upper branches with rope ladder swinging down from its underside floor opening",
     "chars": [JACK_RAIN, ANNIE_RAIN], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Annie climbing up the swaying rope ladder ahead, Jack climbing right behind her looking up",
     "wardrobe": "Bright yellow raincoats + yellow rain boots", "mood": "action"},
    {"beat_id": "ch01_b06_indoor_chilly_books", "range": (58, 115), "camera_side": "INDOOR",
     "static_set": f"Chilly damp interior of the rustic wooden Magic Tree House in Frog Creek rain, grey rainy wind blowing mist through the open side window, stacks of dry hardcover books on floorboards beside the glowing carved letter 'M', gold medallion and blue leather bookmark. {TH_BLUEPRINT}. STRICTLY NO parrot and NO pirates yet",
     "chars": [JACK_RAIN, ANNIE_RAIN], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Jack on left inspecting the books, gold medallion, and open book page; Annie on right pointing excitedly at a picture of a sunny beach",
     "wardrobe": "Bright yellow raincoats + yellow rain boots", "mood": "dialogue"},
    {"beat_id": "ch01_b07_indoor_polly_window", "range": (116, 124), "camera_side": "INDOOR",
     "static_set": f"Rustic wooden Magic Tree House interior in Frog Creek rain, vivid emerald-green and crimson tropical parrot Polly perched on a wet oak branch just outside the open square side window squawking 'Too late!'. {TH_BLUEPRINT}",
     "chars": [JACK_RAIN, ANNIE_RAIN, POLLY], "absent": ["pirates", "Morgan"],
     "eyeline": "Jack and Annie on left staring in amazement toward vivid green-and-red parrot Polly perched at the right window ledge",
     "wardrobe": "Bright yellow raincoats + yellow rain boots", "mood": "suspense"},
    {"beat_id": "ch01_b08_indoor_spin_tropics", "range": (125, 133), "camera_side": "INDOOR",
     "static_set": f"Inside the rustic wooden Magic Tree House spinning violently in a roaring magical wind, swirling green-and-gold blur outside the open side window while books rattle on the floorboards. {TH_BLUEPRINT}",
     "chars": [JACK_RAIN, ANNIE_RAIN, POLLY], "absent": ["pirates", "Morgan"],
     "eyeline": "Jack and Annie bracing tightly inside the spinning wooden room as Polly squawks outside the window",
     "wardrobe": "Bright yellow raincoats + yellow rain boots", "mood": "action"},

    # === CH.02: 2. The Bright Blue Sea (#134..#199) ===
    {"beat_id": "ch02_b01_indoor_sunlight_coats_off", "range": (134, 161), "camera_side": "INDOOR",
     "static_set": f"Blinding hot tropical Caribbean noon sunlight streaming through the open side window into the rustic wooden Magic Tree House perched in a palm tree, turquoise sea and distant sailing ship visible far outside; Jack and Annie taking OFF their yellow raincoats and piling them on the wooden floor. {TH_BLUEPRINT}",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, POLLY], "absent": ["pirates", "Morgan"],
     "eyeline": "Annie on right dropping her yellow raincoat and heading toward the square FLOOR OPENING, Jack on left folding his raincoat and strapping on his backpack",
     "wardrobe": "Raincoats NOW OFF! Jack in light-blue shirt + jeans; Annie in striped tee + jeans + yellow rain boots", "mood": "dialogue"},
    {"beat_id": "ch02_b02_outdoor_beach_waves", "range": (162, 177), "camera_side": "OUTDOOR",
     "static_set": "Blindingly bright turquoise Caribbean sandy beach under hot noon sun, palm tree holding the Magic Tree House behind them with rope ladder hanging from underside floor opening, foaming turquoise surf; Jack drops his yellow boots and socks beside his backpack and runs BAREFOOT into the waves while Annie splashes in her yellow rain boots",
     "chars": [JACK_ISLAND, ANNIE_ISLAND], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Annie splashing ahead in the turquoise surf on right in yellow rain boots, barefoot Jack running joyfully after her from left",
     "wardrobe": "Jack BAREFOOT (light-blue shirt + rolled jeans); Annie STILL WEARING yellow rain boots", "mood": "action"},
    {"beat_id": "ch02_b03_outdoor_black_flag_book", "range": (178, 199), "camera_side": "OUTDOOR",
     "static_set": "Bright sunlit Caribbean sandy beach, distant 18th-century wooden sailing ship anchored closer offshore flying a grim BLACK Jolly Roger skull-and-crossbones flag against the blue sky; NO parrot anywhere, NO pirates on beach yet",
     "chars": [JACK_ISLAND, ANNIE_ISLAND], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Barefoot Jack and booted Annie squinting out toward the distant black-flagged ship on the horizon, then Jack grabbing the hardcover book from his backpack",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "suspense"},

    # === CH.03: 3. Three Men in a Boat (#200..#275) ===
    {"beat_id": "ch03_b01_beach_draw_flag", "range": (200, 221), "camera_side": "OUTDOOR",
     "static_set": "Hot golden Caribbean beach sand beside turquoise waves, distant black-flagged pirate ship far offshore; barefoot Jack sits on the sand with his hardcover book propped up sketching in his spiral notebook while Annie keeps watch",
     "chars": [JACK_ISLAND, ANNIE_ISLAND], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Barefoot Jack on left sketching intently in notebook, Annie on right staring nervously out toward the distant ship",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "prop"},
    {"beat_id": "ch03_b02_beach_rowboat_glasses", "range": (222, 249), "camera_side": "OUTDOOR",
     "static_set": "Sunlit Caribbean beach shoreline with a distant tiny wooden rowboat rowing rapidly across the turquoise surf toward shore; barefoot Jack scrambles in the sand searching for his fallen round glasses while Annie sprints back toward the palm tree house",
     "chars": [JACK_ISLAND, ANNIE_ISLAND], "absent": ["parrot", "Morgan"],
     "eyeline": "Annie running right toward the palm tree house, barefoot Jack frantically groping in bright sand for his glinting round glasses then grabbing boots & socks",
     "wardrobe": "Jack BAREFOOT clutching boots/socks; Annie in yellow rain boots", "mood": "action"},
    {"beat_id": "ch03_b03_beach_book_pirates_land", "range": (250, 275), "camera_side": "OUTDOOR",
     "static_set": "Caribbean sandy beach between the palm tree house (Annie shouting from top of rope ladder) and the foaming surf where a giant wave carries the wooden rowboat right onto shore and three big menacing 18th-century pirates (Cap'n Bones, Pinky, Stinky) splash onto the sand",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Barefoot Jack dashing back for his book on the sand as Cap'n Bones, Pinky, and Stinky charge ashore from the foaming rowboat",
     "wardrobe": "Jack BAREFOOT (dropped boots/socks under palm tree); Annie in yellow rain boots; pirates in authentic 18th-century gear", "mood": "action"},

    # === CH.04: 4. Vile Booty (#276..#352) ===
    {"beat_id": "ch04_b01_beach_captured", "range": (276, 309), "camera_side": "OUTDOOR",
     "static_set": "Sunlit Caribbean sandy beach near the tall palm tree holding the Magic Tree House, Cap'n Bones grabbing barefoot Jack and then seizing Annie as she climbs down the rope ladder to rescue her brother, Pinky and Stinky standing snarling beside their captain",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Towering Cap'n Bones holding struggling Jack and Annie firmly in his grasp while roaring orders to Pinky and Stinky",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots; Cap'n Bones with black eye patch, tricorn hat, cutlass & pistols", "mood": "suspense"},
    {"beat_id": "ch04_b02_beach_search_medallion", "range": (310, 352), "camera_side": "OUTDOOR",
     "static_set": "Hot sunlit Caribbean beach beneath the palm tree house — Pinky and Stinky up in the palm tree house leaning out the wooden window holding up the glittering gold 'M' medallion and tossing it down to Cap'n Bones who catches it, laughs horribly, and waves two flintlock pistols on the sand",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Cap'n Bones on right holding the gleaming gold medallion aloft laughing wildly while barefoot Jack and booted Annie watch in horror on left",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots; glittering gold 'M' medallion", "mood": "action"},

    # === CH.05: 5. The Kid’s Treasure (#353..#426) ===
    {"beat_id": "ch05_b01_beach_treasure_map", "range": (353, 410), "camera_side": "OUTDOOR",
     "static_set": "Caribbean sandy beach under darkening sky as sea breeze picks up, Cap'n Bones shoving a crumpled aged parchment treasure map right into barefoot Jack's face while Pinky and Stinky snicker behind him — Jack reading 'The gold doth lie beneath the whale's eye'",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Cap'n Bones on right thrusting parchment treasure map toward barefoot Jack on left; Annie beside Jack, Pinky & Stinky flanking Bones",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots; crumpled parchment treasure map", "mood": "dialogue"},
    {"beat_id": "ch05_b02_rowboat_to_ship", "range": (411, 421), "camera_side": "OUTDOOR",
     "static_set": "Choppy turquoise Caribbean sea under rising gusty wind and gathering grey clouds, wooden pirate rowboat packed with Cap'n Bones barking orders, Pinky and Stinky pulling heavy wooden oars, and captive barefoot Jack and booted Annie tossed in the bow heading toward the big dark pirate galleon",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Pirates rowing hard right-to-left toward the anchored galleon while waves splash over Jack and Annie",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots, sea spray misting their clothes", "mood": "action"},
    {"beat_id": "ch05_b03_rowboat_polly_flies", "range": (422, 426), "camera_side": "OUTDOOR",
     "static_set": "Choppy wind-whipped Caribbean sea from the pirate rowboat looking back toward the sandy island where vivid emerald-green and crimson parrot Polly swoops out over the waves before turning back to the island",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, POLLY], "absent": ["Morgan"],
     "eyeline": "Jack and Annie looking back from the tossing rowboat toward vivid green-and-red parrot Polly soaring over the whitecap waves",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "suspense"},

    # === CH.06: 6. The Whale’s Eye (#427..#524) ===
    {"beat_id": "ch06_b01_ship_deck_capture", "range": (427, 458), "camera_side": "OUTDOOR",
     "static_set": "Heaving 18th-century wooden pirate galleon deck under dark stormy clouds, towering wooden masts, snapping hemp ropes, and rolling whitecap sea as Cap'n Bones and his pirates haul barefoot Jack and booted Annie aboard and throw them into the captain's cabin",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Cap'n Bones striding across the creaking oak deck pointing harshly toward the heavy oak cabin door",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "action"},
    {"beat_id": "ch06_b02_cabin_read_book", "range": (459, 492), "camera_side": "INDOOR",
     "static_set": "Dim damp timber-walled 18th-century Captain's Cabin inside the rocking pirate ship, shaft of stormy grey light slanting through a small round stern porthole window, cluttered sea chests and heavy oak table — Jack and Annie locked inside reading the open hardcover book. STRICTLY ONLY Jack and Annie inside, NO pirates in frame",
     "chars": [JACK_ISLAND, ANNIE_ISLAND], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Barefoot Jack on left studying the open book and writing notes, booted Annie on right peering intently out the small round porthole window",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "dialogue"},
    {"beat_id": "ch06_b03_cabin_window_whale_island", "range": (493, 524), "camera_side": "WINDOW_POV_OUT",
     "static_set": "Dramatic view from inside the dim Captain's Cabin looking out through the round wooden porthole window across stormy rolling waves toward the island silhouette — unmistakably shaped like a giant breaching WHALE, with the tall palm tree as its spout and a massive black volcanic rock as the WHALE'S EYE",
     "chars": [JACK_ISLAND, ANNIE_ISLAND], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Jack and Annie crowded shoulder-to-shoulder at the round cabin window pointing excitedly out at the whale-shaped island",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "suspense"},

    # === CH.07: 7. Gale’s a-Blowin’ (#525..#583) ===
    {"beat_id": "ch07_b01_cabin_window_deal_bones", "range": (525, 555), "camera_side": "INDOOR",
     "static_set": "Dim timber-walled Captain's Cabin inside the stormy ship, Jack leaning toward the round cabin window shouting for Cap'n Bones — Cap'n Bones sticking his grim eye-patched bearded face through the round window snarling and roaring to Pinky and Stinky to fetch rope and shovels",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES], "absent": ["parrot", "Morgan"],
     "eyeline": "Barefoot Jack and booted Annie on left negotiating boldly with Cap'n Bones's scowling face framed in the round cabin window on right",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots; Cap'n Bones with black eye patch & tricorn hat", "mood": "dialogue"},
    {"beat_id": "ch07_b02_rowboat_gale_return", "range": (556, 564), "camera_side": "OUTDOOR",
     "static_set": "Dark storm-lashed Caribbean sea under churning slate-black gale clouds and towering frothy whitecap waves, wooden pirate rowboat pitching wildly as Pinky and Stinky row desperately with shovels and coiled rope aboard while Cap'n Bones roars toward the island shore",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Pirates battling mountainous waves heading left-to-right back to the island beach",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots, wind whipping hair and shirts", "mood": "action"},
    {"beat_id": "ch07_b03_beach_drag_black_rock", "range": (565, 583), "camera_side": "OUTDOOR",
     "static_set": "Wind-whipped dark sandy Caribbean beach beneath lowering storm clouds, Cap'n Bones dragging barefoot Jack and booted Annie down the beach toward the massive black volcanic rock ('The Whale's Eye') while Pinky and Stinky follow carrying wooden shovels and heavy hemp rope",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Cap'n Bones holding Jack and Annie tightly beside the giant black volcanic rock on right, grinning horribly",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "suspense"},

    # === CH.08: 8. Dig, Dogs, Dig (#584..#713) ===
    {"beat_id": "ch08_b01_beach_dig_sand_gale", "range": (584, 617), "camera_side": "OUTDOOR",
     "static_set": "Howling tropical gale on the Caribbean beach beneath ominous black thunderclouds, whipping sand blowing horizontally as Pinky and Stinky haul the heavy black volcanic rock aside with rope and furiously dig a deep sand pit with shovels while Cap'n Bones holds Jack and Annie and flashes the gold medallion",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY], "absent": ["parrot", "Morgan"],
     "eyeline": "Pinky and Stinky digging furiously in blowing sand on left, Cap'n Bones barking orders holding Jack and Annie on right",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots; shovels, rope, gold medallion", "mood": "action"},
    {"beat_id": "ch08_b02_beach_polly_omen_flee", "range": (618, 647), "camera_side": "OUTDOOR",
     "static_set": "Howling storm-swept Caribbean beach as vivid emerald-green and crimson parrot Polly swoops overhead squawking 'Go back!' — terrified Pinky and Stinky fling down their shovels and sprint for the rowboat, Cap'n Bones drops Jack and Annie and chases after them into the crashing surf until all three pirates vanish into the sea spray",
     "chars": [JACK_ISLAND, ANNIE_ISLAND, BONES, PINKY, STINKY, POLLY], "absent": ["Morgan"],
     "eyeline": "Polly soaring dramatically above in the dark storm wind while terrified pirates bolt left-to-right into the foaming surf",
     "wardrobe": "Jack BAREFOOT; Annie in yellow rain boots", "mood": "action"},
    {"beat_id": "ch08_b03_storm_treasure_chest", "range": (648, 694), "camera_side": "OUTDOOR",
     "static_set": "Torrential Caribbean tropical thunderstorm lashing the beach in sheets of rain — ALL PIRATES ARE COMPLETELY GONE — barefoot soaked Jack kneeling at the rain-filled pit uncovering the glittering gold medallion and the wet iron-bound wooden treasure chest beneath the black rock, Polly perched on the black rock squawking 'Go back!', Annie shouting urgently from the distant palm tree house. STRICTLY NO pirates anywhere",
     "chars": [JACK_ISLAND, POLLY], "absent": ["pirates", "Morgan"],
     "eyeline": "Soaked barefoot Jack brushing wet mud off the revealed wooden treasure chest in torrential rain, then looking up at Polly on the black rock and grabbing the gold medallion",
     "wardrobe": "Jack soaking-wet light-blue shirt + rolled jeans, BAREFOOT, clutching gold medallion", "mood": "suspense"},
    {"beat_id": "ch08_b04_storm_boots_climb_ladder", "range": (695, 702), "camera_side": "OUTDOOR",
     "static_set": "Torrential storm-lashed base of the swaying palm tree on the Caribbean beach, sheets of rain pouring down as soaked Jack quickly pulls his yellow rubber rain boots ON (shoving socks into backpack) and grabs the wildly dancing rope ladder hanging from the underside floor opening of the Magic Tree House to climb upward",
     "chars": [JACK_WET_BOOTS], "absent": ["pirates", "Morgan"],
     "eyeline": "Drenched Jack pulling on yellow rain boots at tree base then climbing straight up the storm-whipped rope ladder",
     "wardrobe": "Jack wet light-blue shirt + drenched jeans + YELLOW RAIN BOOTS BACK ON (NO raincoat)", "mood": "action"},
    {"beat_id": "ch08_b05_indoor_spin_home", "range": (703, 713), "camera_side": "INDOOR",
     "static_set": f"Inside the rustic wooden Magic Tree House shaking and spinning violently in the roaring storm wind — rain-streaked blur outside the open side window — drenched Jack and Annie clutching the Pennsylvania book wishing to go home until everything goes completely still. {TH_BLUEPRINT}",
     "chars": [JACK_WET_BOOTS, ANNIE_ISLAND], "absent": ["pirates", "Morgan"],
     "eyeline": "Soaked Jack and Annie huddled together on the wooden floorboards pointing firmly at the open Pennsylvania book",
     "wardrobe": "Jack wet shirt + jeans + yellow boots (NO raincoat); Annie wet striped tee + jeans + yellow boots", "mood": "action"},

    # === CH.09: 9. The Mysterious M (#714..#760) ===
    {"beat_id": "ch09_b01_indoor_frog_creek_drip", "range": (714, 740), "camera_side": "INDOOR",
     "static_set": f"Quiet peaceful interior of the rustic wooden Magic Tree House back in Frog Creek oak woods, soft gentle rain dripping off green oak leaves outside the open side window, Jack placing the shining gold 'M' medallion beside the blue leather 'M' bookmark on the shimmering carved 'M' on the wooden floorboards. {TH_BLUEPRINT}. STRICTLY NO parrot and NO Morgan yet",
     "chars": [JACK_WET_BOOTS, ANNIE_ISLAND], "absent": ["pirates", "parrot", "Morgan"],
     "eyeline": "Jack on left kneeling to place the gold medallion beside the blue bookmark on the glowing floor 'M', Annie watching wistfully on right",
     "wardrobe": "Jack damp shirt + jeans + yellow rain boots (raincoats folded on floor); Annie damp striped tee + yellow rain boots", "mood": "prop"},
    {"beat_id": "ch09_b02_indoor_polly_transform", "range": (741, 749), "camera_side": "INDOOR",
     "static_set": f"Inside the rustic wooden Magic Tree House in Frog Creek woods as vivid emerald-green and crimson parrot Polly swoops through the open side window, lands on the wooden floorboards, and slowly spreads her glowing emerald wings bathed in shimmering golden-emerald magical light. {TH_BLUEPRINT}",
     "chars": [JACK_WET_BOOTS, ANNIE_ISLAND, POLLY], "absent": ["pirates", "Morgan"],
     "eyeline": "Jack and Annie on left staring wide-eyed as radiant parrot Polly spreads her luminous green wings on the right",
     "wardrobe": "Jack damp shirt + yellow boots; Annie striped tee + yellow boots", "mood": "suspense"},
    {"beat_id": "ch09_b03_indoor_morgan_revealed", "range": (750, 760), "camera_side": "INDOOR",
     "static_set": f"Magical shimmering golden-emerald light settling inside the rustic wooden Magic Tree House as Polly is GONE and in her place stands the serene silver-haired enchantress Morgan le Fay in her flowing deep-emerald and midnight-violet velvet cloak. {TH_BLUEPRINT}",
     "chars": [JACK_WET_BOOTS, ANNIE_ISLAND, MORGAN], "absent": ["pirates", "parrot"],
     "eyeline": "Serene silver-haired Morgan le Fay standing gracefully on right smiling warmly at awestruck Jack and Annie on left",
     "wardrobe": "Morgan in deep-emerald & violet velvet cloak; Jack & Annie in damp island clothes + yellow rain boots", "mood": "suspense"},

    # === CH.10: 10. Treasure Again (#761..#893) ===
    {"beat_id": "ch10_b01_indoor_morgan_story", "range": (761, 835), "camera_side": "INDOOR",
     "static_set": f"Warm clearing afternoon light filtering through wet oak leaves into the rustic wooden Magic Tree House interior, silver-haired Morgan le Fay speaking warmly with Jack and Annie, accepting the gold 'M' medallion and slipping it into the hidden pocket of her emerald-violet velvet cloak. {TH_BLUEPRINT}. STRICTLY ONLY Jack, Annie, and Morgan inside",
     "chars": [JACK_WET_BOOTS, ANNIE_ISLAND, MORGAN], "absent": ["pirates", "parrot"],
     "eyeline": "Morgan le Fay seated/standing gently on right speaking with radiant kindness, Jack and Annie listening rapt on left",
     "wardrobe": "Morgan in emerald-violet velvet cloak; Jack & Annie damp clothes + yellow rain boots", "mood": "dialogue"},
    {"beat_id": "ch10_b02_indoor_raincoats_farewell", "range": (836, 849), "camera_side": "INDOOR",
     "static_set": f"Golden clearing afternoon sunbeams entering the rustic wooden Magic Tree House interior as Jack and Annie put their bright yellow raincoats BACK ON and share a tender farewell with Morgan le Fay who gently touches Annie's forehead. {TH_BLUEPRINT}",
     "chars": [JACK_RAIN, ANNIE_RAIN, MORGAN], "absent": ["pirates", "parrot"],
     "eyeline": "Morgan on right gently touching Annie's forehead in farewell, Jack in yellow raincoat standing beside her on left",
     "wardrobe": "Jack & Annie bright YELLOW RAINCOATS + YELLOW RAIN BOOTS BACK ON", "mood": "dialogue"},
    {"beat_id": "ch10_b03_outdoor_climb_down_vanish", "range": (850, 864), "camera_side": "OUTDOOR",
     "static_set": "Wet glistening Frog Creek oak woods under breaking golden afternoon sunlight — Jack and Annie climbing down the rope ladder for the last time and looking up as silver-haired Morgan waves from the tree house window while the wind rises and the Magic Tree House spins and vanishes completely into empty oak branches",
     "chars": [JACK_RAIN, ANNIE_RAIN, MORGAN], "absent": ["pirates", "parrot"],
     "eyeline": "Jack and Annie in yellow raincoats at the base of the tall oak tilting heads upward watching Morgan wave before the tree house vanishes",
     "wardrobe": "Bright yellow raincoats + yellow rain boots", "mood": "suspense"},
    {"beat_id": "ch10_b04_outdoor_sparkling_woods_home", "range": (865, 893), "camera_side": "OUTDOOR",
     "static_set": "Warm radiant post-rain golden afternoon sunshine streaming through Frog Creek Pennsylvania oak woods — NO tree house anywhere — every wet leaf, puddle, fern, and wildflower sparkling like jewels and gleaming like gold as Jack pulls the surprise gold 'M' medallion from his pocket and walks joyfully home with Annie",
     "chars": [JACK_RAIN, ANNIE_RAIN], "absent": ["pirates", "parrot", "Morgan", "tree house"],
     "eyeline": "Jack and Annie in bright yellow raincoats and boots walking joyfully left-to-right along the sun-drenched sparkling wet woodland path",
     "wardrobe": "Bright yellow raincoats + yellow rain boots; gleaming gold 'M' medallion in Jack's hand", "mood": "action"},
]

SANITIZE_RULES = {
    "pirates": [
        (r"\bpirate book\b", "old illustrated hardcover book"),
        (r"\bpirate flag\b", "black skull banner drawn on paper"),
        (r"\bpirates?\b", "seafaring danger mentioned in words"),
        (r"\bCap['’]n Bones\b", "the feared captain mentioned in words"),
        (r"\bBones\b", "the captain mentioned in words"),
        (r"\bPinky\b", "the crewman mentioned"),
        (r"\bStinky\b", "the crewman mentioned"),
    ],
    "parrot": [
        (r"\bPolly\b", "the missing tropical bird spoken of"),
        (r"\bparrot\b", "tropical bird pictured on the page"),
    ],
    "Morgan": [
        (r"\bMorgan le Fay\b", "the mysterious M-person mentioned"),
        (r"\bMorgan\b", "the mysterious M-person mentioned"),
    ],
    "tree house": [
        (r"\bmagic tree house\b", "the secret place in the woods"),
        (r"\btree house\b", "the secret place in the oak trees"),
    ],
}


def sanitize_action(text, absent_list):
    s = text.strip()
    for entity in absent_list:
        for pat, rep in SANITIZE_RULES.get(entity, []):
            s = re.sub(pat, rep, s, flags=re.IGNORECASE)
    return s


def pick_shot(mood, text, prev_shot, prev_cat, shot_counts):
    t = text.lower()
    if any(k in t for k in ["book", "map", "medallion", "bookmark", "chest", "gold", "letter m", "glasses", "notebook", "picture", "page"]):
        pool = POOL_PROP
    elif mood == "action" or any(k in t for k in ["ran", "run", "climb", "row", "dig", "splash", "spin", "grab", "drag", "blew", "storm", "wave"]):
        pool = POOL_ACTION
    elif mood == "suspense" or any(k in t for k in ["whisper", "froze", "horror", "stared", "gasp", "dark", "whale", "omen", "squawk", "vanish"]):
        pool = POOL_SUSPENSE
    else:
        pool = POOL_DIALOGUE

    candidates = [s for s in pool if s != prev_shot and SHOTS[s]["cat"] != prev_cat]
    if not candidates:
        candidates = [s for s in SHOTS.keys() if s != prev_shot and SHOTS[s]["cat"] != prev_cat]
    candidates.sort(key=lambda s: (shot_counts[s], (pool.index(s) if s in pool else 99)))
    return candidates[0]


def build():
    bundle_path = os.path.join(DATA_DIR, 'reader_bundle.js')
    with open(bundle_path, 'r', encoding='utf-8') as f:
        raw_js = f.read()
    m = re.search(r'window\.READER_DATA\s*=\s*(\{.*\})\s*;?\s*$', raw_js, re.S)
    bundle = json.loads(m.group(1))
    flat_scenes = bundle['scenes']
    total = len(flat_scenes)
    assert total == 893, f"Expected 893 clean scenes, got {total}"

    beat_by_idx = {}
    for b in BEATS:
        lo, hi = b['range']
        for idx in range(lo, hi + 1):
            assert idx not in beat_by_idx, f"Overlap at #{idx}"
            beat_by_idx[idx] = b
    assert len(beat_by_idx) == total, f"Coverage mismatch: {len(beat_by_idx)} vs {total}"

    scenes_out = []
    prev_shot, prev_cat = None, None
    shot_counts = Counter()

    for idx_1, sc in enumerate(flat_scenes, start=1):
        beat = beat_by_idx[idx_1]
        shot_id = pick_shot(beat['mood'], sc['text'], prev_shot, prev_cat, shot_counts)
        shot_info = SHOTS[shot_id]
        shot_counts[shot_id] += 1
        prev_shot, prev_cat = shot_id, shot_info['cat']

        clean_action = sanitize_action(sc['text'], beat['absent'])
        sc['index'] = idx_1
        sc['beat_id'] = beat['beat_id']
        sc['camera_side'] = beat['camera_side']
        sc['camera_angle'] = shot_id
        sc['image'] = f"assets/scenes/{sc['scene_id']}.jpg"

        ch_num = int(sc['book_page'])
        scenes_out.append({
            "index": idx_1,
            "scene_id": sc['scene_id'],
            "chapter_id": f"ch{ch_num:02d}",
            "chapter_title": sc['chapter'],
            "book_page": sc['orig_page'],
            "text": sc['text'],
            "beat_id": beat['beat_id'],
            "camera_side": beat['camera_side'],
            "static_set": beat['static_set'],
            "on_stage_characters": beat['chars'],
            "absent_guard": beat['absent'],
            "wardrobe_and_prop_state": beat['wardrobe'],
            "eyeline_and_direction": beat['eyeline'],
            "camera_angle": shot_id,
            "camera_category": shot_info['cat'],
            "camera_desc": shot_info['desc'],
            "single_beat_action": clean_action,
        })

    # Beat-Pure 3x2 Sheet Packing
    sheets = []
    sheet_num = 0
    for b in BEATS:
        lo, hi = b['range']
        beat_scenes = [scenes_out[i - 1] for i in range(lo, hi + 1)]
        for cs in range(0, len(beat_scenes), 6):
            chunk = beat_scenes[cs : cs + 6]
            sheet_num += 1
            sid = f"sheet_{sheet_num:03d}"
            padded = list(chunk)
            while len(padded) < 6:
                padded.append(chunk[-1])

            panel_lines = []
            for p_i, p_sc in enumerate(padded, start=1):
                row_lbl = "Top" if p_i <= 3 else "Bottom"
                col_lbl = ["Left", "Center", "Right"][(p_i - 1) % 3]
                panel_lines.append(
                    f"Panel {p_i} ({row_lbl}-{col_lbl}): [{p_sc['camera_angle']}] {p_sc['camera_desc']}. "
                    f"Single-beat moment: \"{p_sc['single_beat_action']}\""
                )

            absent_clause = (
                f"STRICTLY ONLY [{', '.join(c.split('(')[0].strip() for c in b['chars']) or 'EMPTY LANDSCAPE'}] — "
                f"ABSOLUTE ZERO [{', '.join(b['absent'])}] ANYWHERE in any panel."
            )
            prompt = (
                "Create a crisp 16:9 horizontal film storyboard contact sheet divided strictly as follows: "
                "LEFT 84% contains a neat 3-column × 2-row grid of 6 equal 1:1 square cinematic panels separated by thin pure-white (#FFFFFF) 6px borders; "
                "RIGHT 16% of the entire 16:9 canvas is a COMPLETELY EMPTY pure solid white (#FFFFFF) blank margin for watermark isolation (NO art, NO text, NO borders in the right 16%).\n"
                f"STYLE: {STYLE_BASE}.\n"
                f"BEAT CONTINUITY ({b['beat_id']} | {b['camera_side']}): {b['static_set']}.\n"
                f"ON-STAGE CHARACTERS & WARDROBE: {('; '.join(b['chars']) if b['chars'] else 'NONE')}. {b['wardrobe']}.\n"
                f"EYELINE & 180-DEGREE RULE: {b['eyeline']}.\n"
                f"ABSENT GUARD: {absent_clause}\n"
                + "\n".join(panel_lines)
            )
            sheets.append({
                "sheet_id": sid,
                "beat_id": b['beat_id'],
                "camera_side": b['camera_side'],
                "chapter_id": chunk[0]['chapter_id'],
                "scene_ids": [x['scene_id'] for x in chunk],
                "scene_indices": [x['index'] for x in chunk],
                "real_panel_count": len(chunk),
                "prompt": prompt,
            })

    # === 7 AUTOMATED PRE-RENDER QA GATES ===
    print("=== RUNNING 7 AUTOMATED PRE-RENDER QA GATES (MTH #4) ===")
    ui_bad = [s['scene_id'] for s in scenes_out if re.search(r"[가-힣]|CHAPTERS|THE READING ROOM", s['text'])]
    assert len(ui_bad) == 0, f"Gate 1 FAILED: {ui_bad}"
    print(f"[PASS] Gate 1 (UI Cleanliness): 0 UI junk across {total} scenes")

    spoiler_bad = [b['beat_id'] for b in BEATS if ("pirates" in b['absent'] and "cap'n bones" in b['static_set'].lower())]
    assert len(spoiler_bad) == 0, f"Gate 2 FAILED: {spoiler_bad}"
    print(f"[PASS] Gate 2 (Static Set Spoiler-Free): 0 spoilers across {len(BEATS)} beats")

    leak_bad = []
    for s in scenes_out:
        al = s['single_beat_action'].lower()
        for ab in s['absent_guard']:
            if ab in ("pirates", "parrot", "Morgan", "tree house"):
                tok = ab.lower().rstrip('s')
                if re.search(rf"\b{re.escape(tok)}s?\b", al):
                    leak_bad.append((s['scene_id'], ab, s['single_beat_action']))
    assert len(leak_bad) == 0, f"Gate 3 FAILED: {leak_bad[:5]}"
    print(f"[PASS] Gate 3 (Absent Character Guard): 0 absent-entity leaks")

    ladder_bad = [sh['sheet_id'] for sh in sheets if "hanging from the window" in sh['prompt'].lower()]
    assert len(ladder_bad) == 0, f"Gate 4 FAILED: {ladder_bad}"
    print(f"[PASS] Gate 4 (Spatial Blueprint): 100% floor-opening ladder compliance")

    dup_shot = sum(1 for i in range(1, total) if scenes_out[i]['camera_angle'] == scenes_out[i - 1]['camera_angle'])
    dup_cat = sum(1 for i in range(1, total) if scenes_out[i]['camera_category'] == scenes_out[i - 1]['camera_category'])
    assert dup_shot == 0 and dup_cat == 0, f"Gate 5 FAILED: dup_shot={dup_shot}, dup_cat={dup_cat}"
    print(f"[PASS] Gate 5 (16-Shot Rhythm): 0 consecutive duplicate shots, 0 consecutive duplicate categories")

    mixed = [sh['sheet_id'] for sh in sheets if len({scenes_out[i - 1]['beat_id'] for i in sh['scene_indices']}) != 1]
    assert len(mixed) == 0, f"Gate 6 FAILED: {mixed}"
    print(f"[PASS] Gate 6 (Beat-Pure 3x2 Packing): {len(sheets)} sheets, 100% single-beat pure")

    assert len(shot_counts) == 16, f"Gate 7 FAILED: {len(shot_counts)}/16 shots"
    cat_counts = Counter(SHOTS[s['camera_angle']]['cat'] for s in scenes_out)
    print(f"[PASS] Gate 7 (16-Shot Balance): all 16/16 shots active | Categories: {dict(sorted(cat_counts.items()))}")

    with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
        json.dump({"version": "v2.0-mth04-beat-pure", "total_scenes": total, "total_beats": len(BEATS), "total_sheets": len(sheets), "scenes": scenes_out}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, 'scene_sheets_3x2.json'), 'w', encoding='utf-8') as f:
        json.dump({"version": "v2.0-mth04-beat-pure", "total_sheets": len(sheets), "total_scenes": total, "sheets": sheets}, f, ensure_ascii=False, indent=2)
    with open(bundle_path, 'w', encoding='utf-8') as f:
        f.write('window.READER_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

    staged = os.path.join(ASIDE_SESSION, 'mth04_scenes_3x2.json')
    with open(staged, 'w', encoding='utf-8') as f:
        json.dump({"sheets": sheets}, f, ensure_ascii=False)
    print(f"\nALL 7 QA GATES PASSED! {total} scenes -> {len(sheets)} Beat-Pure 3x2 sheets staged to {staged}")


if __name__ == '__main__':
    build()
