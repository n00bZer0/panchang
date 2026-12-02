# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("static", exist_ok=True)

def generate_icon(size, filename):
    # Create high-res circular saffron/maroon icon with Om
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Gradient background
    r_center = size // 2
    for r in range(r_center, 0, -1):
        ratio = r / r_center
        # From #D97706 to #7A0C0C
        red = int(217 * ratio + 122 * (1 - ratio))
        green = int(119 * ratio + 12 * (1 - ratio))
        blue = int(6 * ratio + 12 * (1 - ratio))
        draw.ellipse([r_center - r, r_center - r, r_center + r, r_center + r], fill=(red, green, blue, 255))

    # Golden border ring
    border_w = max(2, size // 32)
    draw.ellipse([border_w, border_w, size - border_w, size - border_w], outline=(255, 215, 0, 240), width=border_w)

    # Try to load Arial or default font to draw OM or symbol
    try:
        font_size = int(size * 0.48)
        font = ImageFont.truetype("seguiemj.ttf", font_size)
        text = "🕉️"
        bbox = draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        x = (size - w) // 2
        y = (size - h) // 2 - int(size * 0.04)
        draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))
    except Exception:
        # Fallback drawing
        draw.text((size // 4, size // 3), "OM", fill=(255, 255, 255, 255))

    img.save(filename, "PNG")
    print(f"Generated icon: {filename} ({size}x{size})")

generate_icon(192, "static/icon-192.png")
generate_icon(512, "static/icon-512.png")
