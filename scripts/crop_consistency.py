import json
import os
import numpy as np
from PIL import Image, ImageDraw

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth04-pirates-cinema-v2'
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'
RAW_DIR = os.path.join(ASIDE_SESSION, 'mth04_consistency_out')
QA_DIR = os.path.join(PROJ, 'qa')
os.makedirs(QA_DIR, exist_ok=True)


def trim_right_margin(im):
    arr = np.array(im)
    h, w, _ = arr.shape
    gray = arr.mean(axis=2)
    non_white = gray < 240
    col_ratio = non_white.mean(axis=0)
    right = int(w * 0.90)
    while right > int(w * 0.72) and col_ratio[right] < 0.08:
        right -= 1
    for x in range(int(w * 0.74), right):
        if col_ratio[x : x + 16].max() < 0.02:
            right = x - 1
            break
    left = 0
    while left < right - 100 and col_ratio[left] < 0.05:
        left += 1
    row_ratio = non_white[:, left : right + 1].mean(axis=1)
    top = 0
    while top < h - 100 and row_ratio[top] < 0.05:
        top += 1
    bottom = h - 1
    while bottom > top + 100 and row_ratio[bottom] < 0.05:
        bottom -= 1
    return im.crop((left + 2, top + 2, max(left + 20, right - 2), max(top + 20, bottom - 2)))


def main():
    with open(os.path.join(ASIDE_SESSION, 'mth04_consistency_sheets.json'), 'r', encoding='utf-8') as f:
        sheets = json.load(f)['sheets']

    ready = []
    for sh in sheets:
        raw = None
        for ext in ('.webp', '.png', '.jpg'):
            p = os.path.join(RAW_DIR, sh['sheet_id'] + ext)
            if os.path.exists(p) and os.path.getsize(p) >= 102400:
                raw = p
                break
        if not raw:
            continue
        out_path = os.path.join(PROJ, sh['out_rel'].replace('/', os.sep))
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        im = Image.open(raw).convert('RGB')
        cropped = trim_right_margin(im)
        cropped.save(out_path, 'JPEG', quality=90, optimize=True)
        ready.append((sh['sheet_id'], out_path))

    # Build 15-sheet visual QA contact sheet (5 cols x 3 rows)
    cols, rows, tw, th = 5, 3, 300, 200
    canvas = Image.new('RGB', (cols * tw, rows * (th + 24)), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    for i, (sid, out_p) in enumerate(ready[:15]):
        r, c = divmod(i, cols)
        x, y = c * tw, r * (th + 24)
        im = Image.open(out_p).convert('RGB')
        im.thumbnail((tw - 8, th - 8), Image.Resampling.LANCZOS)
        ox = x + (tw - im.width) // 2
        oy = y + (th - im.height) // 2
        canvas.paste(im, (ox, oy))
        draw.text((x + 6, y + th + 4), sid, fill=(235, 235, 235))
    qa_path = os.path.join(QA_DIR, 'mth04_consistency_qa_15.jpg')
    canvas.save(qa_path, 'JPEG', quality=90)
    print(f"Cropped MTH 04 consistency sheets: {len(ready)}/{len(sheets)} | QA sheet: {qa_path}")


if __name__ == '__main__':
    main()
