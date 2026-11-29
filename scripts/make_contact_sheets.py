"""Buat contact sheet dari hasil generate Google Banana agar mudah direview."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1] / "reference" / "Result Google Banana"
OUT = Path(__file__).resolve().parents[1] / "reference"

FOLDERS = ["Car", "Shot Composition", "Venue"]
THUMB = (360, 240)
COLS = 4
PAD = 8
LABEL_H = 30

try:
    font = ImageFont.truetype("arial.ttf", 13)
except OSError:
    font = ImageFont.load_default()


def make_sheet(folder: str):
    src = ROOT / folder
    files = sorted([p for p in src.rglob("*") if p.suffix.lower() in {".jpg", ".jpeg", ".png"}])
    if not files:
        return
    rows = (len(files) + COLS - 1) // COLS
    w = COLS * (THUMB[0] + PAD) + PAD
    h = rows * (THUMB[1] + LABEL_H + PAD) + PAD
    sheet = Image.new("RGB", (w, h), (25, 25, 28))
    draw = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        x = PAD + (i % COLS) * (THUMB[0] + PAD)
        y = PAD + (i // COLS) * (THUMB[1] + LABEL_H + PAD)
        with Image.open(f) as im:
            im = im.convert("RGB")
            im.thumbnail(THUMB)
            canvas = Image.new("RGB", THUMB, (10, 10, 12))
            canvas.paste(im, ((THUMB[0] - im.width) // 2, (THUMB[1] - im.height) // 2))
            sheet.paste(canvas, (x, y))
        label = f.stem[:42]
        draw.text((x + 2, y + THUMB[1] + 4), label, fill=(230, 230, 235), font=font)
    out = OUT / f"contact_{folder.replace(' ', '_').lower()}.jpg"
    sheet.save(out, quality=88)
    print(f"{folder}: {len(files)} images -> {out}")


for folder in FOLDERS:
    make_sheet(folder)
