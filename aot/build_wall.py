"""Bangun tembok hidup README: aot/wall-pillar.svg dan aot/wall-base.svg.

Di README, banner.webp jadi puncak tembok. Di bawahnya satu baris pilar dan
jendela berisi GIF/video resmi yang di-hotlink, lalu wall-base.svg sebagai dasar
tembok dengan plakat untuk tiap jendela. Lebar di README harus sama dengan
PILLAR_PCT dan WINDOW_PCT di sini, jadi ubah keduanya bersamaan:

    python3 aot/build_wall.py
    python3 aot/build_wall.py --assets /path/ke/public/assets

Tanpa --assets, font diunduh dari https://dwijatmiko.my.id/assets/.
Butuh Pillow >= 10 untuk mengukur teks (WOFF2 dibaca langsung oleh FreeType).
"""

import argparse
import base64
import io
import urllib.request
from pathlib import Path

from PIL import ImageFont

ASSET_URL = "https://dwijatmiko.my.id/assets/"
HERE = Path(__file__).parent
FONT_FILE = "fonts/aot/Cinzel-Variable.woff2"

# Palet sama dengan build_banner.py supaya tembok menyambung dengan banner.
DEEP = "#10120f"
IVORY = "#f2ebd9"
COPPER = "#d5966d"
COPPER_LIGHT = "#ecba92"
DARK_RED = "#8d3c36"
STONE_DARK = "#211c16"
STONE_JOINT = "#0e0c09"
STONE_LEDGE = "#2f2820"

# Persen lebar kolom README. Total 4 pilar + 3 jendela sengaja di bawah 100%:
# pembulatan subpiksel di atas 100% membuat jendela terakhir turun baris.
PILLAR_PCT = 2.4
WINDOW_PCT = 30.04
WINDOW_RATIO = 16 / 9  # semua GIF jendela 480x270
WINDOW_HEIGHT_PCT = WINDOW_PCT / WINDOW_RATIO

PANELS = (
    ("video", "WATCH VIDEO"),
    ("plain", "SCALING THE WALL"),
    ("plain", "TITANS AT THE WALL"),
)

# wall-base.svg digambar dalam satuan 1200 = lebar penuh, jadi 1% = 12 satuan.
BASE_W, BASE_H = 1200, 90
UNIT = BASE_W / 100
PLAQUE_W, PLAQUE_H, PLAQUE_Y = 330, 38, 34
ICON_R = 11
# Ruang teks di dalam plakat: plakat video dikurangi ikon putar di kirinya.
TEXT_ROOM = {"video": PLAQUE_W - 76, "plain": PLAQUE_W - 64}
FONT_MAX, FONT_MIN, TRACKING_EM = 22.0, 12.0, 0.12

PILLAR_W = 24
PILLAR_H = round(PILLAR_W * WINDOW_HEIGHT_PCT / PILLAR_PCT, 3)


def read_asset(root, rel):
    if root:
        return (Path(root) / rel).read_bytes()
    with urllib.request.urlopen(ASSET_URL + rel, timeout=30) as resp:
        return resp.read()


def window_centers():
    total = 4 * PILLAR_PCT + 3 * WINDOW_PCT
    start = (100 - total) / 2  # baris di-center, sisa lebar terbagi dua sisi
    step = PILLAR_PCT + WINDOW_PCT
    return [(start + PILLAR_PCT + WINDOW_PCT / 2 + i * step) * UNIT for i in range(3)]


def text_width(font_bytes, text, size):
    # Diukur 10x lebih besar karena satuan SVG di sini kecil.
    font = ImageFont.truetype(io.BytesIO(font_bytes), round(size * 10))
    font.set_variation_by_name("Bold")
    glyphs = sum(font.getlength(ch) for ch in text) / 10
    return glyphs + size * TRACKING_EM * (len(text) - 1)


def common_font_size(font_bytes):
    """Satu ukuran untuk semua plakat: yang terbesar yang masih muat di semuanya."""
    size = FONT_MAX
    while size > FONT_MIN and any(
        text_width(font_bytes, text, size) > TEXT_ROOM[kind] for kind, text in PANELS
    ):
        size -= 0.5
    return size


def text_el(font_bytes, text, x, size, fill):
    # textLength = lebar terukur Cinzel, supaya font cadangan tetap selebar aslinya.
    width = text_width(font_bytes, text, size)
    return (
        f'<text x="{x:.2f}" y="{PLAQUE_Y + size * 0.36:.2f}" text-anchor="middle" '
        f'font-size="{size}" letter-spacing="{size * TRACKING_EM:.2f}" fill="{fill}" '
        f'textLength="{width:.2f}" lengthAdjust="spacingAndGlyphs">{text}</text>'
    )


def plaque(font_bytes, kind, text, cx, size):
    x0, y0 = cx - PLAQUE_W / 2, PLAQUE_Y - PLAQUE_H / 2
    if kind == "video":
        # Merah seperti tombol pemutar supaya jelas panel ini klip, bukan GIF biasa.
        icon_x = x0 + 26
        return f"""  <g>
    <rect x="{x0:.2f}" y="{y0}" width="{PLAQUE_W}" height="{PLAQUE_H}" rx="4" fill="url(#video)" stroke="{COPPER_LIGHT}" stroke-opacity=".7" stroke-width="1.2" />
    <circle class="ring" cx="{icon_x:.2f}" cy="{PLAQUE_Y}" r="{ICON_R}" fill="none" stroke="{IVORY}" stroke-width="1.6" />
    <circle cx="{icon_x:.2f}" cy="{PLAQUE_Y}" r="{ICON_R}" fill="{IVORY}" />
    <path class="play" d="M{icon_x - 3.5:.2f} {PLAQUE_Y - 6}L{icon_x + 6.5:.2f} {PLAQUE_Y}L{icon_x - 3.5:.2f} {PLAQUE_Y + 6}Z" fill="{DARK_RED}" />
    {text_el(font_bytes, text, cx + 19, size, IVORY)}
  </g>"""
    return f"""  <g>
    <rect x="{x0:.2f}" y="{y0}" width="{PLAQUE_W}" height="{PLAQUE_H}" rx="4" fill="{DEEP}" fill-opacity=".92" stroke="{COPPER}" stroke-width="1.2" />
    <rect x="{x0 + 12:.2f}" y="{PLAQUE_Y - 2.5}" width="5" height="5" fill="{COPPER}" transform="rotate(45 {x0 + 14.5:.2f} {PLAQUE_Y})" />
    <rect x="{x0 + PLAQUE_W - 17:.2f}" y="{PLAQUE_Y - 2.5}" width="5" height="5" fill="{COPPER}" transform="rotate(45 {x0 + PLAQUE_W - 14.5:.2f} {PLAQUE_Y})" />
    {text_el(font_bytes, text, cx, size, COPPER_LIGHT)}
  </g>"""


def build_base(font_bytes):
    font_b64 = base64.b64encode(font_bytes).decode()
    size = common_font_size(font_bytes)
    plaques = "\n".join(
        plaque(font_bytes, kind, text, cx, size)
        for (kind, text), cx in zip(PANELS, window_centers())
    )
    # Sudut bingkai meniru frame() di build_banner.py (inset 14, lengan 34 per 1280).
    inset, arm = 14 / 1280 * BASE_W, 34 / 1280 * BASE_W
    fy = BASE_H - inset
    corners = "\n".join(
        f'    <path d="M{x + dx:.2f} {fy:.2f}H{x:.2f}V{fy - arm:.2f}" />\n'
        f'    <rect x="{x - 3:.2f}" y="{fy - 3:.2f}" width="6" height="6" fill="{COPPER}" stroke="{DEEP}" />'
        for x, dx in ((inset, arm), (BASE_W - inset, -arm))
    )
    embers = "\n".join(
        f'    <circle class="ember" cx="{cx}" cy="{BASE_H - 4}" r="{r}" style="animation-delay:{d}s" />'
        for cx, r, d in (
            (90, 1.8, 0),
            (380, 1.4, 1.6),
            (520, 2, 2.9),
            (690, 1.5, 0.8),
            (830, 1.8, 3.6),
            (1110, 1.4, 2.2),
        )
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BASE_W} {BASE_H}" width="{BASE_W}" height="{BASE_H}" role="img" aria-labelledby="title">
  <!-- Dibuat oleh aot/build_wall.py; ubah skripnya, bukan berkas ini. -->
  <title id="title">Wall panels: {" · ".join(text.title() for _, text in PANELS)}</title>
  <defs>
    <pattern id="stone" width="128" height="26" patternUnits="userSpaceOnUse">
      <rect width="128" height="26" fill="{STONE_DARK}" />
      <path d="M0 0H128M0 13H128M40 0V13M104 0V13M8 13V26M72 13V26" stroke="{STONE_JOINT}" stroke-width="1.6" />
      <path d="M0 1.5H128M0 14.5H128" stroke="{COPPER_LIGHT}" stroke-opacity=".05" />
    </pattern>
    <linearGradient id="video" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#a5463f" />
      <stop offset="1" stop-color="#5b2622" />
    </linearGradient>
    <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{DEEP}" stop-opacity="0" />
      <stop offset="1" stop-color="{DEEP}" stop-opacity=".7" />
    </linearGradient>
  </defs>
  <style>
    @font-face{{font-family:"Cinzel";src:url(data:font/woff2;base64,{font_b64}) format("woff2");font-weight:400 900}}
    text{{font-family:Cinzel,"Trajan Pro",Georgia,serif;font-weight:700}}
    .play{{transform-box:fill-box;transform-origin:center;animation:play 1.6s ease-in-out infinite}}
    .ring{{transform-box:fill-box;transform-origin:center;animation:ring 1.6s ease-out infinite}}
    .ember{{animation:ember 5s linear infinite;opacity:0}}
    @keyframes play{{50%{{transform:scale(1.15)}}}}
    @keyframes ring{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(1.9)}}}}
    @keyframes ember{{0%{{opacity:0;transform:translateY(0)}}15%{{opacity:1}}100%{{opacity:0;transform:translateY(-80px)}}}}
    @media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
  </style>

  <rect width="{BASE_W}" height="{BASE_H}" fill="url(#stone)" />
  <rect width="{BASE_W}" height="{BASE_H}" fill="url(#shade)" />
  <!-- Ambang jendela -->
  <rect width="{BASE_W}" height="6" fill="{STONE_LEDGE}" />
  <rect width="{BASE_W}" height="1" fill="{COPPER_LIGHT}" fill-opacity=".12" />
  <rect y="6" width="{BASE_W}" height="3" fill="#000" opacity=".4" />

{plaques}

  <g fill="none" stroke="{COPPER}" stroke-width="1.4">
    <path d="M{inset:.2f} {fy:.2f}H{BASE_W - inset:.2f}" stroke-opacity=".35" stroke-width=".8" />
{corners}
  </g>
  <g fill="{COPPER_LIGHT}">
{embers}
  </g>
</svg>
"""


def build_pillar():
    course = PILLAR_H / 6
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PILLAR_W} {PILLAR_H}" width="{PILLAR_W}" height="{PILLAR_H}" role="presentation">
  <!-- Dibuat oleh aot/build_wall.py. Rasio dikunci ke jendela {WINDOW_PCT}% (16:9) dan pilar {PILLAR_PCT}% di README supaya tingginya sama. -->
  <defs>
    <pattern id="stone" width="{PILLAR_W}" height="{course * 2:.3f}" patternUnits="userSpaceOnUse">
      <rect width="{PILLAR_W}" height="{course * 2:.3f}" fill="{STONE_DARK}" />
      <path d="M0 0H{PILLAR_W}M0 {course:.3f}H{PILLAR_W}M12 0V{course:.3f}" stroke="{STONE_JOINT}" stroke-width="1.4" />
      <path d="M0 1.2H{PILLAR_W}M0 {course + 1.2:.3f}H{PILLAR_W}" stroke="{COPPER_LIGHT}" stroke-opacity=".05" />
    </pattern>
    <linearGradient id="reveal" x1="0" x2="1">
      <stop offset="0" stop-color="#000" stop-opacity=".6" />
      <stop offset=".25" stop-color="#000" stop-opacity="0" />
      <stop offset=".75" stop-color="#000" stop-opacity="0" />
      <stop offset="1" stop-color="#000" stop-opacity=".6" />
    </linearGradient>
    <radialGradient id="glow" cx=".5" cy=".5" r=".5">
      <stop offset="0" stop-color="{COPPER_LIGHT}" stop-opacity=".5" />
      <stop offset="1" stop-color="{COPPER}" stop-opacity="0" />
    </radialGradient>
  </defs>
  <style>
    .flame{{transform-box:fill-box;transform-origin:50% 100%;animation:flicker .9s ease-in-out infinite alternate}}
    .halo{{animation:halo 1.8s ease-in-out infinite alternate}}
    @keyframes flicker{{50%{{transform:scale(.85,1.12) skewX(-6deg)}}100%{{transform:scale(1.08,.92) skewX(5deg)}}}}
    @keyframes halo{{to{{opacity:.45}}}}
    @media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
  </style>
  <rect width="{PILLAR_W}" height="{PILLAR_H}" fill="url(#stone)" />
  <rect width="{PILLAR_W}" height="{PILLAR_H}" fill="url(#reveal)" />
  <circle class="halo" cx="12" cy="34" r="14" fill="url(#glow)" />
  <path d="M9 44H15L13.5 56H10.5Z" fill="{STONE_JOINT}" />
  <rect x="8" y="42" width="8" height="3" rx="1" fill="{STONE_LEDGE}" />
  <path class="flame" d="M12 26C15.5 31 16 35 15 38C14.4 40.5 13.3 42 12 42C10.7 42 9.6 40.5 9 38C8 35 8.5 31 12 26Z" fill="{COPPER}" />
  <path class="flame" d="M12 32C13.6 35 13.8 37.5 13.2 39.4C12.9 40.6 12.5 41.2 12 41.2C11.5 41.2 11.1 40.6 10.8 39.4C10.2 37.5 10.4 35 12 32Z" fill="{IVORY}" />
</svg>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--assets", help="folder public/assets portofolio (default: unduh dari situs)"
    )
    args = parser.parse_args()

    font_bytes = read_asset(args.assets, FONT_FILE)
    for name, svg in (
        ("wall-pillar.svg", build_pillar()),
        ("wall-base.svg", build_base(font_bytes)),
    ):
        path = HERE / name
        path.write_text(svg, encoding="utf-8")
        print(f"{path} {path.stat().st_size // 1024} KB")
    print(
        f'README: pilar width="{PILLAR_PCT}%", jendela width="{WINDOW_PCT}%" '
        f"(tinggi {WINDOW_HEIGHT_PCT:.4f}% lebar kolom)"
    )


if __name__ == "__main__":
    main()
