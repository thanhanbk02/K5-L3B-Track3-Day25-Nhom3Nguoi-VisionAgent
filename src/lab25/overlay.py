"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = box
    px1 = max(0, min(img_w, int(round(x1 * img_w / 1000.0))))
    py1 = max(0, min(img_h, int(round(y1 * img_h / 1000.0))))
    px2 = max(0, min(img_w, int(round(x2 * img_w / 1000.0))))
    py2 = max(0, min(img_h, int(round(y2 * img_h / 1000.0))))
    if px1 > px2:
        px1, px2 = px2, px1
    if py1 > py2:
        py1, py2 = py2, py1
    return [px1, py1, px2, py2]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as im0:
        im = ImageOps.exif_transpose(im0).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    lw = max(3, min(w, h) // 150)
    try:
        font = ImageFont.load_default(size=max(14, min(w, h) // 35))
    except TypeError:
        font = ImageFont.load_default()

    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if box is None or len(box) != 4:
            continue
        px1, py1, px2, py2 = norm1000_to_pixels(box, w, h)
        rx1 = max(0, min(w - 1, px1))
        ry1 = max(0, min(h - 1, py1))
        rx2 = max(rx1, min(w - 1, px2))
        ry2 = max(ry1, min(h - 1, py2))
        draw.rectangle([rx1, ry1, rx2, ry2], outline=color, width=lw)

        tb = draw.textbbox((0, 0), label, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pad = 3
        lx = rx1
        ly = ry1 - th - 2 * pad if ry1 >= th + 2 * pad else ry1
        draw.rectangle([lx, ly, min(w - 1, lx + tw + 2 * pad), min(h - 1, ly + th + 2 * pad)], fill=color)
        draw.text((lx + pad, ly + pad), label, fill=(255, 255, 255), font=font)

    if caption:
        tb = draw.textbbox((0, 0), caption, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pad = 4
        draw.rectangle([0, 0, min(w - 1, tw + 2 * pad), min(h - 1, th + 2 * pad)], fill=(0, 0, 0))
        draw.text((pad, pad), caption, fill=(255, 255, 255), font=font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, format="PNG")
    return out
