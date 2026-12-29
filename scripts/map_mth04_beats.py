import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth04-pirates-cinema-v2'
with open(os.path.join(PROJ, 'data', 'book_text.json'), 'r', encoding='utf-8') as f:
    data = json.load(f)

scenes = data['scenes']
cur_ch = None
keys = [
    "bedroom", "window", "downstairs", "raincoat", "boots", "woods", "tree house", "ladder",
    "climbed", "spin", "sunlight", "sand", "waves", "parrot", "Polly", "ship", "rowboat",
    "Bones", "Pinky", "Stinky", "grabbed", "cabin", "map", "whale", "gale", "storm",
    "dig", "shovel", "chest", "gold", "Morgan", "enchantress", "disappeared", "home",
    "medallion", "bookmark", "flag", "deck", "island", "palm", "rock", "ran", "blew"
]

for sc in scenes:
    if sc['book_page'] != cur_ch:
        cur_ch = sc['book_page']
        ch_scenes = [x for x in scenes if x['book_page'] == cur_ch]
        print(f"\n=== CH.{cur_ch:02d}: {sc['chapter']} (idx {ch_scenes[0]['index']}..{ch_scenes[-1]['index']}, {len(ch_scenes)} scenes) ===")
    t = sc['text']
    if sc['index'] in (1, 133, 134, 199, 200, 275, 276, 352, 353, 426, 427, 524, 525, 583, 584, 713, 714, 760, 761, 893) or any(k.lower() in t.lower() for k in keys):
        if len(t) <= 130:
            print(f"  #{sc['index']:03d} ({sc['scene_id']}): {t}")
