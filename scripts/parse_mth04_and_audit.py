import json
import os
import re
import urllib.request
from html.parser import HTMLParser

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth04-pirates-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
BASE = "https://kingspledu.github.io/mth04-reading-room"

PARTS = [
    (1, "1. Too Late!", "part-01-01.html", 1, 8),
    (1, "1. Too Late!", "part-01-02.html", 1, 8),
    (2, "2. The Bright Blue Sea", "part-02-01.html", 9, 15),
    (3, "3. Three Men in a Boat", "part-03-01.html", 16, 21),
    (4, "4. Vile Booty", "part-04-01.html", 22, 27),
    (5, "5. The Kid’s Treasure", "part-05-01.html", 28, 34),
    (6, "6. The Whale’s Eye", "part-06-01.html", 35, 41),
    (7, "7. Gale’s a-Blowin’", "part-07-01.html", 42, 47),
    (8, "8. Dig, Dogs, Dig", "part-08-01.html", 48, 56),
    (8, "8. Dig, Dogs, Dig", "part-08-02.html", 48, 56),
    (9, "9. The Mysterious M", "part-09-01.html", 57, 62),
    (10, "10. Treasure Again", "part-10-01.html", 63, 69),
    (10, "10. Treasure Again", "part-10-02.html", 63, 69),
]


class StoryParagraphParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_article = False
        self.in_p = False
        self.skip_depth = 0
        self.buf = []
        self.paragraphs = []

    def handle_starttag(self, tag, attrs):
        attrs_d = dict(attrs)
        cls = attrs_d.get("class", "")
        if tag == "article":
            self.in_article = True
        elif self.in_article:
            if tag in ("nav", "header", "footer", "figure", "figcaption", "aside", "script", "style", "dialog"):
                self.skip_depth += 1
            elif any(k in cls for k in ("reader-links", "end-note", "part-index", "art-note", "eyebrow", "chapter-meta", "nav")):
                self.skip_depth += 1
            elif tag == "p" and self.skip_depth == 0:
                self.in_p = True
                self.buf = []

    def handle_endtag(self, tag):
        if tag == "article":
            self.in_article = False
        elif self.in_article:
            if self.skip_depth > 0 and tag in ("nav", "header", "footer", "figure", "figcaption", "aside", "script", "style", "dialog", "p", "div"):
                self.skip_depth = max(0, self.skip_depth - 1)
            elif tag == "p" and self.in_p:
                txt = re.sub(r"\s+", " ", "".join(self.buf)).strip()
                if txt:
                    self.paragraphs.append(txt)
                self.in_p = False
                self.buf = []

    def handle_data(self, data):
        if self.in_p and self.skip_depth == 0:
            self.buf.append(data)


def is_ui_junk(text):
    if re.search(r"[가-힣]", text):
        return True
    if any(k in text for k in [
        "Magic Tree House #", "CHAPTERS", "ILLUSTRATIONS", "THE READING ROOM",
        "OPEN A BOOK", "THE END", "Chapter 1 ·", "Chapter 2 ·", "Chapter 3 ·",
        "Chapter 4 ·", "Chapter 5 ·", "Chapter 6 ·", "Chapter 7 ·", "Chapter 8 ·",
        "Chapter 9 ·", "Chapter 10 ·", "Part 1 —", "Part 2 —"
    ]):
        return True
    if len(text.strip()) < 2:
        return True
    return False


def split_sentences(paragraph):
    # Clean sentence splitter preserving Mr., Mrs., Cap'n, etc. and closing quotes
    p = paragraph.strip()
    # Protect abbreviations
    p = re.sub(r"\b(Mr|Mrs|Ms|Dr|St)\.", r"\1<DOT>", p)
    parts = re.split(r'(?<=[.!?])(?=[”"\')\]]*\s+[“"A-Z0-9])', p)
    # Also handle closing quote right after punctuation
    out = []
    for chunk in parts:
        chunk = chunk.replace("<DOT>", ".").strip()
        if chunk:
            # Handle cases like '“Hi!” “Bye!”' or '“Wait!” Jack said.'
            sub = re.split(r'(?<=[.!?][”"])\s+(?=[“"A-Z])', chunk)
            for s in sub:
                s = s.strip()
                if s:
                    out.append(s)
    return out


def main():
    chapters_map = {}
    for ch_num, ch_title, fname, p_start, p_end in PARTS:
        url = f"{BASE}/{fname}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace")
        parser = StoryParagraphParser()
        parser.feed(html)
        clean_paras = [p for p in parser.paragraphs if not is_ui_junk(p)]
        if ch_num not in chapters_map:
            chapters_map[ch_num] = {
                "book_page": ch_num,
                "chapter": ch_title,
                "orig_page_start": p_start,
                "orig_page_end": p_end,
                "orig_page_range": f"p.{p_start}–{p_end}",
                "body_paragraphs": [],
            }
        chapters_map[ch_num]["body_paragraphs"].extend(clean_paras)

    pages = []
    toc = []
    all_scenes = []
    idx = 0

    for ch_num in sorted(chapters_map.keys()):
        ch = chapters_map[ch_num]
        sents = []
        for para in ch["body_paragraphs"]:
            sents.extend(split_sentences(para))

        p_start, p_end = ch["orig_page_start"], ch["orig_page_end"]
        n = max(1, len(sents))
        ch_sent_objs = []
        for si, stxt in enumerate(sents):
            idx += 1
            orig_p = p_start + int((si / n) * (p_end - p_start + 1))
            orig_p = min(p_end, max(p_start, orig_p))
            sid = f"s{idx:03d}"
            ch_sent_objs.append({"text": stxt, "orig_page": orig_p})
            all_scenes.append({
                "index": idx,
                "scene_id": sid,
                "book_page": ch_num,
                "chapter": ch["chapter"],
                "orig_page": orig_p,
                "text": stxt,
            })

        toc.append({
            "title": ch["chapter"],
            "chapter": ch["chapter"],
            "page": ch_num,
            "orig_page_range": ch["orig_page_range"],
        })
        pages.append({
            "book_page": ch_num,
            "chapter": ch["chapter"],
            "orig_page_start": p_start,
            "orig_page_end": p_end,
            "orig_page_range": ch["orig_page_range"],
            "headings": [ch["chapter"]],
            "body_paragraphs": ch["body_paragraphs"],
            "sentences": ch_sent_objs,
            "sidebars": [],
            "captions": [],
        })
        print(f"Ch.{ch_num:02d} {ch['chapter']}: {len(ch['body_paragraphs'])} paras, {len(sents)} sentences ({ch['orig_page_range']})")

    bundle = {
        "title": "Pirates Past Noon",
        "subtitle": f"Magic Tree House #4 — Full v2.0 Beat-Pure 16-Shot Cinema Storyboard Edition ({len(all_scenes)} Clean Scenes)",
        "toc": toc,
        "pages": pages,
        "scenes": all_scenes,
    }
    with open(os.path.join(DATA_DIR, "book_text.json"), "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "reader_bundle.js"), "w", encoding="utf-8") as f:
        f.write("window.READER_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n")

    print(f"\nTOTAL CLEAN SCENES: {len(all_scenes)} across {len(pages)} chapters.")

    # === WARDROBE, PROP, CHARACTER & SPATIAL AUDIT ===
    print("\n=== WARDROBE & WEATHER AUDIT ===")
    w_pat = re.compile(r"\b(raincoat|slicker|coat|jacket|hood|boot|boots|shoe|shoes|sneaker|jean|pants|shirt|sweater|sweatshirt|pocket|backpack|pack|glasses|hat|cap|wet|soaked|dry|rain|wind|gale|storm|sun|hot|barefoot|sock)\b", re.I)
    for sc in all_scenes:
        if w_pat.search(sc["text"]):
            print(f"  Ch.{sc['book_page']:02d} #{sc['index']:03d}: {sc['text']}")

    print("\n=== CHARACTERS & KEY PROPS AUDIT ===")
    c_pat = re.compile(r"\b(Polly|parrot|Bones|Pinky|Stinky|pirate|pirates|Morgan|librarian|enchantress|medallion|bookmark|gold|chest|map|shovel|spade|sword|cutlass|pistol|eye patch|patch|beard|tattoo|earring|rowboat|ship|flag|skull|palm|whale|ladder|window|bedroom)\b", re.I)
    counts = {}
    for sc in all_scenes:
        for m in c_pat.findall(sc["text"]):
            k = m.lower()
            counts[k] = counts.get(k, 0) + 1
    for k, v in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
