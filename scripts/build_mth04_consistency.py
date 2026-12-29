import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth04-pirates-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

STYLE = (
    "Ultra-realistic 35mm Kodak live-action cinema production reference sheet, "
    "natural film grain, authentic skin and fabric textures, neutral studio lighting, "
    "strictly NO anime, NO cartoon, NO illustration, NO CGI look, NO text labels or watermarks in the art area"
)
MARGIN = (
    "CRITICAL LAYOUT: Left 84% of the 16:9 canvas holds the clean multi-panel reference sheet; "
    "Right 16% of the entire 16:9 canvas is a COMPLETELY EMPTY pure solid white (#FFFFFF) blank margin for watermark isolation (ZERO art, ZERO borders, ZERO text in the right 16%)."
)

CHARACTERS = [
    {
        "id": "c01_jack",
        "name": "Jack (잭)",
        "role": "8세 주인공 · 안경 · 비옷/맨발 2단 복장",
        "height_cm": 128,
        "wardrobe_note": "Ch.1 우비+장화 → Ch.2~8 맨발+캐주얼 셔츠+롤업 청바지+갈색 가죽 백팩 → Ch.8~10 젖은 장화",
        "image": "assets/characters/c01_jack.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Character turnaround reference sheet of Jack, an 8-year-old American boy with messy dark-brown hair, "
            "curious hazel eyes behind round tortoiseshell glasses, wearing a light-blue cotton collared shirt, rolled-up dark-blue jeans, "
            "brown leather backpack (barefoot island look on left 3 panels: front, 3/4 side, profile; AND wearing bright yellow hooded rain slicker "
            "over jeans with yellow rain boots on bottom-right inset + close-up face portrait). Pure neutral light-grey studio backdrop."
        ),
    },
    {
        "id": "c02_annie",
        "name": "Annie (애니)",
        "role": "7세 여동생 · 양갈래 · 장화 유지",
        "height_cm": 120,
        "wardrobe_note": "Ch.1 노란 우비+장화 → Ch.2~10 우비 벗고 캐주얼 티셔츠+청바지+노란 장화 끝까지 유지",
        "image": "assets/characters/c02_annie.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Character turnaround reference sheet of Annie, a 7-year-old American girl with bright blonde hair tied in twin pigtails, "
            "cheerful fearless expression, wearing a casual striped teal-and-white t-shirt, dark-blue jeans, and bright yellow rubber rain boots "
            "(island look in front, 3/4 view, side profile; plus inset wearing bright yellow rain slicker over her outfit + close-up face portrait). "
            "Pure neutral light-grey studio backdrop."
        ),
    },
    {
        "id": "c03_polly",
        "name": "Polly the Parrot (앵무새 폴리)",
        "role": "수수께끼의 열대 앵무새 (모건의 변신)",
        "height_cm": 38,
        "wardrobe_note": "선명한 에메랄드 초록·진홍·황금빛 깃털, 지혜로운 눈빛",
        "image": "assets/characters/c03_polly.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Multi-angle live-action animal reference sheet of Polly, a vivid tropical parrot with lustrous emerald-green wings, "
            "crimson-red crest and chest feathers, golden-yellow tail accents, curved ivory-black beak, and extraordinarily intelligent bright dark eyes: "
            "perched front view, side profile, wings spread in mid-flight, and close-up head detail. Pure neutral studio backdrop."
        ),
    },
    {
        "id": "c04_capn_bones",
        "name": "Cap'n Bones (본즈 선장)",
        "role": "18세기 카리브해 해적 선장 · 검은 안대",
        "height_cm": 184,
        "wardrobe_note": "검은 안대, 헝클어진 수염, 검은 이빨 미소, 삼각모, 낡은 해군 코트, 커틀러스·권총",
        "image": "assets/characters/c04_capn_bones.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical 18th-century live-action cinema character turnaround sheet of Cap'n Bones, a tall menacing Caribbean pirate captain "
            "in his late 40s, weathered sun-scarred face, black leather eye patch over left eye, tangled dark beard, grim menacing grin, "
            "weathered black tricorn hat, tattered dark-navy wool captain's coat over salt-stained linen shirt, wide leather baldric and belt with curved steel cutlass and flintlock pistol, tall worn leather sea boots. "
            "Front, 3/4 view, side profile, and intense close-up face portrait. Neutral studio backdrop."
        ),
    },
    {
        "id": "c05_pinky",
        "name": "Pinky (핑키)",
        "role": "해적 부하 1 · 마르고 신경질적",
        "height_cm": 170,
        "wardrobe_note": "빛바랜 붉은 두건, 줄무늬 린넨 셔츠, 기운 바지, 삽/커틀러스",
        "image": "assets/characters/c05_pinky.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical 18th-century live-action cinema character turnaround sheet of Pinky, a wiry scrawny nervous Caribbean pirate deckhand "
            "in his 30s with gaunt sunburned face, scraggly stubble, faded crimson headscarf bandana tied around head, salt-stained faded striped linen shirt, "
            "patched canvas breeches, rope belt with dagger, worn leather boots. Front, 3/4 view, side profile, and close-up portrait. Neutral studio backdrop."
        ),
    },
    {
        "id": "c06_stinky",
        "name": "Stinky (스팅키)",
        "role": "해적 부하 2 · 건장하고 거친 갑판원",
        "height_cm": 176,
        "wardrobe_note": "낡은 양모 조끼, 찢어진 베이지 셔츠, 덥수룩한 수염, 가죽 벨트·장화",
        "image": "assets/characters/c06_stinky.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical 18th-century live-action cinema character turnaround sheet of Stinky, a burly stocky grimy 18th-century Caribbean pirate deckhand "
            "in his 40s with heavy bushy dark beard, knit wool sailor cap, ragged dark-brown wool vest over torn sweat-stained beige linen shirt, "
            "wide brass-buckled leather belt, rough patched trousers, heavy mud-caked sea boots. Front, 3/4 view, side profile, and close-up portrait. Neutral studio backdrop."
        ),
    },
    {
        "id": "c07_morgan",
        "name": "Morgan le Fay (모건 르 페이)",
        "role": "아서왕 시대의 신비로운 마법사·사서",
        "height_cm": 168,
        "wardrobe_note": "은백색 긴 머리, 숨겨진 주머니가 있는 짙은 에메랄드·자줏빛 벨벳 망토",
        "image": "assets/characters/c07_morgan.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Live-action cinema character turnaround sheet of Morgan le Fay, a dignified serene medieval Arthurian enchantress and librarian "
            "in her late 30s with long flowing silver-white hair, luminous gentle eyes, wearing an authentic deep-emerald and midnight-violet velvet hooded cloak "
            "with subtle gold embroidery and hidden pocket over a dark linen gown. Front, 3/4 view, side profile, and serene close-up portrait. Neutral studio backdrop."
        ),
    },
]

LINEUPS = [
    {
        "id": "lineup_mth04_cast",
        "name": "MTH 04 전 등장인물 상대 신장 비교 라인업 (cm)",
        "image": "assets/lineups/lineup_mth04_cast.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Full-body side-by-side live-action cast height comparison lineup standing straight on a neutral light-grey studio floor "
            "from tallest on left to shortest on right: "
            "(1) Cap'n Bones (184cm tall pirate captain with black eye patch, tricorn hat, dark coat), "
            "(2) Stinky (176cm stocky bearded pirate in wool vest), "
            "(3) Pinky (170cm wiry pirate in red bandana), "
            "(4) Morgan le Fay (168cm silver-haired enchantress in emerald-violet velvet cloak), "
            "(5) Jack (128cm 8-year-old boy with round glasses, light-blue shirt, jeans, barefoot, brown backpack), "
            "(6) Annie (120cm 7-year-old girl with blonde pigtails, striped t-shirt, jeans, yellow rain boots), "
            "(7) Polly the vivid green-and-red parrot perched on a low wooden stand beside Annie (38cm). Accurate real-world human scale proportions."
        ),
    }
]

BACKGROUNDS = [
    {
        "id": "bg01_frog_creek_rain",
        "name": "프로그 크릭 빗속 참나무 숲 & 나무집 외관",
        "role": "Ch.1 · Ch.9~10 (비 오는 숲 → 햇살 젖은 숲)",
        "image": "assets/backgrounds/bg01_frog_creek_rain.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel architectural & environment reference sheet (2x2 grid on left 84%): "
            "Top-Left: Cozy Pennsylvania suburban kids' bedroom window streaked with heavy rain looking out toward dark oak woods; "
            "Top-Right: Wind-swept rainy Frog Creek oak woodland path with swaying branches and puddles; "
            "Bottom-Left: Tallest ancient oak tree in rain with the rustic wooden Magic Tree House perched high in branches and rope ladder hanging straight down from the underside floor opening; "
            "Bottom-Right: Same Frog Creek oak woods sparkling in warm post-rain afternoon sunshine with wet glistening leaves. EMPTY environments, NO people."
        ),
    },
    {
        "id": "bg02_caribbean_beach_palm",
        "name": "카리브해 푸른 해변 & 야자수 나무집",
        "role": "Ch.2 · Ch.3 · Ch.4 · Ch.8 (열대 해변 · 야자수)",
        "image": "assets/backgrounds/bg02_caribbean_beach_palm.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel environment reference sheet (2x2 grid on left 84%) of a 1700s Caribbean tropical island beach: "
            "Top-Left: Bright blinding turquoise Caribbean sea, gentle white surf lapping onto hot pale golden sand under vivid noon sunlight; "
            "Top-Right: Tall curving coconut palm tree at the beach edge with the rustic wooden Magic Tree House nestled high in the palm fronds and rope ladder hanging strictly from its underside floor opening; "
            "Bottom-Left: Wide cove panorama showing sandy shoreline, dark sea rocks in the distance, and dense tropical greenery; "
            "Bottom-Right: Close coastal view of wet sand, seashells, and sparkling turquoise shallows. EMPTY environments, NO people."
        ),
    },
    {
        "id": "bg03_pirate_rowboat_cove",
        "name": "해적 나룻배 & 검은 해적기 범선 원경",
        "role": "Ch.3 · Ch.5 · Ch.7 (만 해적선 · 나룻배)",
        "image": "assets/backgrounds/bg03_pirate_rowboat_cove.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical maritime reference sheet (2x2 grid on left 84%) of 18th-century Caribbean pirate vessels: "
            "Top-Left: Weathered wooden pirate galleon anchored offshore in turquoise cove flying a tattered black Jolly Roger skull-and-crossbones flag from its mainmast; "
            "Top-Right: Rough-hewn wooden pirate rowboat with heavy wooden oars resting on foaming turquoise surf; "
            "Bottom-Left: Gathering dark grey storm clouds rolling over the distant pirate galleon as whitecap waves rise; "
            "Bottom-Right: Low waterline view of dark choppy Caribbean waves slapping against weathered tarred oak ship hull timbers. EMPTY of people."
        ),
    },
    {
        "id": "bg04_pirate_ship_deck",
        "name": "18세기 해적 범선 갑판 (폭풍 전야)",
        "role": "Ch.6 · Ch.7 (갑판 · 돛대 · 폭풍)",
        "image": "assets/backgrounds/bg04_pirate_ship_deck.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical 18th-century wooden pirate galleon deck reference sheet (2x2 grid on left 84%): "
            "Top-Left: Wide deck view of salt-bleached oak planks, towering wooden masts, billowing patched canvas sails, and tangled hemp rigging; "
            "Top-Right: Heavy timber ship railing overlooking dark churning whitecap sea under ominous steel-grey gale clouds; "
            "Bottom-Left: Steep wooden companionway stairs and heavy brass-bound oak cabin door beneath the quarterdeck; "
            "Bottom-Right: Close-up of snapped hemp ropes, weathered wooden wheel, and iron belaying pins drenched by sea spray. EMPTY of people."
        ),
    },
    {
        "id": "bg05_captains_cabin",
        "name": "본즈 선장의 선실 내부",
        "role": "Ch.6 · Ch.7 (선장실 · 보물지도 · 등불)",
        "image": "assets/backgrounds/bg05_captains_cabin.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical 18th-century pirate Captain's Cabin interior reference sheet (2x2 grid on left 84%): "
            "Top-Left: Dim timber-walled stern cabin with heavy oak table, unrolled aged parchment treasure map, brass compass, and swinging warm oil lantern; "
            "Top-Right: Mullioned stern cabin windows looking out over dark storm-tossed ocean waves; "
            "Bottom-Left: Cluttered corner stacked with iron-bound wooden sea chests, dusty bottles, rolled charts, and coils of rope; "
            "Bottom-Right: Heavy bolted oak cabin door with iron latch and flickering amber candlelight shadows. EMPTY of people."
        ),
    },
    {
        "id": "bg06_whales_eye_rock",
        "name": "고래의 눈(Whale's Eye) 검은 바위 & 폭풍 해변",
        "role": "Ch.6 · Ch.7 · Ch.8 (보물 발굴지 · 폭풍우)",
        "image": "assets/backgrounds/bg06_whales_eye_rock.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel cinematic island treasure site reference sheet (2x2 grid on left 84%): "
            "Top-Left: Massive dark black volcanic rock shaped unmistakably like a breaching whale's head with a round eye-like hollow jutting from the Caribbean sandy beach; "
            "Top-Right: Howling tropical gale bending palm trees almost sideways as sheets of torrential rain lash the dark wet sand; "
            "Bottom-Left: Deep dug pit in rain-soaked sand beneath the black whale-shaped rock revealing the corner of an ancient iron-bound wooden treasure chest gleaming with gold coins; "
            "Bottom-Right: Dramatic storm-lit shoreline with crashing frothy waves and dark thunderclouds overhead. EMPTY of people."
        ),
    },
    {
        "id": "bg07_treehouse_interior_m",
        "name": "마법의 나무집 내부 (바닥 해치 사다리 · 빛나는 M · 메달리온)",
        "role": "Ch.1 · Ch.2 · Ch.8~10 (공간 설계도 고정)",
        "image": "assets/backgrounds/bg07_treehouse_interior_m.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel Spatial Blueprint interior reference sheet (2x2 grid on left 84%) of the rustic wooden Magic Tree House: "
            "Top-Left: Wide interior showing rough plank walls, ONE open square wooden window on the side wall, and ONE square wooden FLOOR OPENING (trapdoor hatch) in the floorboards where the rope ladder connects EXCLUSIVELY (NEVER on the window); "
            "Top-Right: Close-up of the wooden floorboards with the carved letter 'M' glowing softly beside a gold 'M' medallion and a blue leather bookmark; "
            "Bottom-Left: Rainy cool afternoon light inside the tree house with neatly stacked old hardcover books along the wall; "
            "Bottom-Right: Warm golden post-rain sunlight streaming through the open side window across the wooden floor. EMPTY of people."
        ),
    },
]


def main():
    with open(os.path.join(DATA_DIR, "characters.json"), "w", encoding="utf-8") as f:
        json.dump({"book": "MTH #4: Pirates Past Noon", "characters": CHARACTERS, "lineups": LINEUPS}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "backgrounds.json"), "w", encoding="utf-8") as f:
        json.dump({"book": "MTH #4: Pirates Past Noon", "backgrounds": BACKGROUNDS}, f, ensure_ascii=False, indent=2)

    bundle = {
        "title": "MTH #4: Pirates Past Noon — Independent Character & Background Consistency Bible",
        "subtitle": "완전 독립 신규 제작 15종 (캐릭터 7종 · 상대 신장 라인업 1종 · 핵심 배경 7종) · v2.0 35mm 실사 영화 고정",
        "characters": CHARACTERS,
        "lineups": LINEUPS,
        "backgrounds": BACKGROUNDS,
    }
    with open(os.path.join(DATA_DIR, "consistency_bundle.js"), "w", encoding="utf-8") as f:
        f.write("window.CONSISTENCY_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n")

    # Stage 15 prompts for Flow 10-account runner
    all_sheets = []
    for c in CHARACTERS:
        all_sheets.append({"sheet_id": c["id"], "out_rel": c["image"], "prompt": c["prompt"]})
    for l in LINEUPS:
        all_sheets.append({"sheet_id": l["id"], "out_rel": l["image"], "prompt": l["prompt"]})
    for b in BACKGROUNDS:
        all_sheets.append({"sheet_id": b["id"], "out_rel": b["image"], "prompt": b["prompt"]})

    os.makedirs(ASIDE_SESSION, exist_ok=True)
    staged = os.path.join(ASIDE_SESSION, "mth04_consistency_sheets.json")
    with open(staged, "w", encoding="utf-8") as f:
        json.dump({"sheets": all_sheets}, f, ensure_ascii=False, indent=2)
    print(f"Built MTH 04 consistency master: {len(all_sheets)} sheets staged to {staged}")


if __name__ == "__main__":
    main()
