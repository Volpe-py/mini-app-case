#!/usr/bin/env python3
"""Render a crisp minimalist geometric Vault/Case icon for Mini App Case across Android mipmaps."""

from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "host-android" / "app" / "src" / "main" / "res"

DENSITIES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}


def render_case_icon(size: int, round_mask: bool = False) -> Image.Image:
    scale = 4
    s = size * scale
    img = Image.new("RGBA", (s, s), (11, 13, 18, 255))
    d = ImageDraw.Draw(img)

    def r(v: float) -> int:
        return int(round(v / 512.0 * s))

    # Minimalist Braun/Nothing 2x2 modular vault grid inside clean rounded case frame
    d.rounded_rectangle([r(64), r(64), r(448), r(448)], radius=r(88), outline=(238, 242, 248, 255), width=max(2, r(18)))
    # 4 modular app cells (top-left highlighted crisp white, others refined architectural outlines)
    d.rounded_rectangle([r(124), r(124), r(238), r(238)], radius=r(28), fill=(242, 245, 250, 255))
    d.rounded_rectangle([r(274), r(124), r(388), r(238)], radius=r(28), outline=(180, 190, 206, 255), width=max(2, r(14)))
    d.rounded_rectangle([r(124), r(274), r(238), r(388)], radius=r(28), outline=(180, 190, 206, 255), width=max(2, r(14)))
    d.rounded_rectangle([r(274), r(274), r(388), r(388)], radius=r(28), fill=(159, 184, 198, 255))

    if round_mask:
        mask = Image.new("L", (s, s), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, s - 1, s - 1), fill=255)
        out = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        out.paste(img, (0, 0), mask)
        img = out

    return img.resize((size, size), Image.Resampling.LANCZOS)


def main() -> None:
    for folder, px in DENSITIES.items():
        d = RES_DIR / folder
        d.mkdir(parents=True, exist_ok=True)
        render_case_icon(px, round_mask=False).save(d / "ic_launcher.png", "PNG")
        render_case_icon(px, round_mask=True).save(d / "ic_launcher_round.png", "PNG")
    print("Generated Mini App Case vault mipmap icons.")


if __name__ == "__main__":
    main()
