"""Bangun banner README di aot/banner.webp (WebP beranimasi).

Latar, font, dan palet diambil dari situs dwijatmiko.my.id supaya banner
senada dengan portofolio. Yang bergerak: bara yang melayang naik, asap dari
cerobong kota, dan kilau yang menyapu nama. Semua gerakan berulang bulat dalam
satu loop sehingga sambungan akhir-awal tidak terlihat.
Jalankan ulang setelah mengubah teks atau tata letak:

    python3 aot/build_banner.py
    python3 aot/build_banner.py --assets /path/ke/public/assets

Tanpa --assets, berkas diunduh dari https://dwijatmiko.my.id/assets/.
Butuh Pillow >= 10 (WOFF2 dibaca langsung oleh FreeType).

Isi banner sengaja tanpa karakter: latar kota dan tembok (wall-city.webp)
dipotong di bawah siluet terbang di langitnya, sisanya ornamen yang digambar
di sini. Gambar karakter resmi tetap dipasang lewat hotlink GIPHY di README,
bukan disalin ke repo.
"""

import argparse
import io
import math
import random
import urllib.request
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ASSET_URL = "https://dwijatmiko.my.id/assets/"
OUT = Path(__file__).with_name("banner.webp")

# Desain dalam satuan 1280 x 400. Dirender 1.25x (1600 x 500): kolom README
# sekitar 850 px, jadi masih hampir 2x di layar retina, sementara ukuran berkas
# animasi tetap wajar untuk ~100 frame.
BASE_W, BASE_H = 1280, 400
SCALE = 1.25
W, H = round(BASE_W * SCALE), round(BASE_H * SCALE)

# Loop 8 detik pada 12.5 fps.
LOOP_SECONDS = 8
FRAME_MS = 80
FRAMES = LOOP_SECONDS * 1000 // FRAME_MS

# Palet dari AOT_ASSET_GUIDE.md di repo portofolio.
DEEP = (16, 18, 15)
STONE = (101, 99, 84)
IVORY = (242, 235, 217)
COPPER = (213, 150, 109)
COPPER_LIGHT = (236, 186, 146)
COPPER_DARK = (176, 104, 66)
DARK_RED = (141, 60, 54)

KICKER = "SCOUT REGIMENT · JAMBI"
NAME_FIRST, NAME_LAST = "Dwi", "Jatmiko"
ROLES = ("LECTURER · SOFTWARE ENGINEER", "CYBERSECURITY · PENETRATION TESTER")
FOOTER = "BEYOND THE WALLS · DWIJATMIKO.MY.ID"

# Baris 0..259 wall-city.webp berisi siluet manusia terbang, jadi potongan mulai
# dari 260 agar banner benar-benar tanpa figur.
BG_FILE = "img/aot/wall-city.webp"
BG_CROP = (0, 260, 1672, 783)

# Puncak cerobong yang sudah berasap di wall-city, dalam satuan 1280 x 400.
SMOKE_SOURCES = ((716, 196), (792, 188), (939, 181), (1124, 172))
SMOKE_PUFFS = 7
SMOKE_COLOR = (226, 218, 204)

EMBER_COUNT = 120
EMBER_MARGIN = 12  # bara keluar sedikit di atas lalu muncul lagi dari bawah

# Kabut melintas di atas atap: satu ubin bergeser tepat selebar ubin per loop.
MIST_TILE = 3  # ubin = W / 3, jadi kabut bergerak sekitar 35 px/detik di README
MIST_COLOR = (200, 190, 172)
MIST_ALPHA = 0.32

# Kilau melintas di nama selama 30% awal loop, sisanya nama diam.
SHINE_SPAN = 0.3
SHINE_COLOR = (255, 238, 214)


def u(value):
    return round(value * SCALE)


class Assets:
    def __init__(self, root):
        self.root = Path(root) if root else None
        self.cache = {}

    def read(self, rel):
        if rel not in self.cache:
            if self.root:
                self.cache[rel] = (self.root / rel).read_bytes()
            else:
                with urllib.request.urlopen(ASSET_URL + rel, timeout=30) as resp:
                    self.cache[rel] = resp.read()
        return self.cache[rel]

    def image(self, rel):
        return Image.open(io.BytesIO(self.read(rel)))

    def font(self, rel, size, variation=None):
        font = ImageFont.truetype(io.BytesIO(self.read(rel)), u(size))
        if variation:
            font.set_variation_by_name(variation)
        return font


def smoothstep(edge0, edge1, x):
    t = min(max((x - edge0) / (edge1 - edge0), 0.0), 1.0)
    return t * t * (3 - 2 * t)


def horizontal_mask(alpha_at):
    row = Image.new("L", (W, 1))
    row.putdata([round(255 * alpha_at(x / W)) for x in range(W)])
    return row.resize((W, H))


def vertical_mask(alpha_at):
    col = Image.new("L", (1, H))
    col.putdata([round(255 * alpha_at(y / H)) for y in range(H)])
    return col.resize((W, H))


def background(assets):
    art = assets.image(BG_FILE).convert("RGB").crop(BG_CROP)
    art = art.resize((W, H), Image.LANCZOS)
    art = ImageEnhance.Color(art).enhance(0.82)
    art = ImageEnhance.Brightness(art).enhance(0.95)

    canvas = art.copy()
    shade = Image.new("RGB", (W, H), DEEP)
    # Sama dengan overlay hero situs: pekat di kiri untuk teks, terbuka di kanan.
    canvas.paste(
        shade, mask=horizontal_mask(lambda x: 0.97 - 0.82 * smoothstep(0.30, 0.78, x))
    )
    canvas.paste(shade, mask=vertical_mask(lambda y: 0.75 * smoothstep(0.55, 1.0, y)))
    canvas.paste(
        shade, mask=vertical_mask(lambda y: 0.45 * (1 - smoothstep(0.0, 0.22, y)))
    )

    # Rona merah tua samar di kanan supaya senada dengan aksen situs.
    tint = Image.new("RGB", (W, H), DARK_RED)
    canvas = Image.composite(
        tint, canvas, horizontal_mask(lambda x: 0.16 * smoothstep(0.55, 1.0, x))
    )
    return canvas.convert("RGBA")


def ember_field(seed=31):
    """Parameter tiap bara. Kecepatan naik, ayunan, dan kedip memakai kelipatan
    bulat per loop, jadi frame terakhir menyambung mulus ke frame pertama."""
    rng = random.Random(seed)
    field = []
    for _ in range(EMBER_COUNT):
        field.append(
            {
                # Lebih rapat di kanan dan bawah, seperti bara yang naik dari kota.
                "x": BASE_W * (1 - rng.random() ** 1.6),
                "y": BASE_H * (1 - rng.random() ** 1.3),
                "r": rng.uniform(0.9, 2.6),
                "color": rng.choice((COPPER, COPPER_LIGHT, (255, 196, 120))),
                "alpha": rng.randint(110, 240),
                "laps": rng.choice((1, 1, 1, 2)),
                "sway": rng.uniform(3, 10),
                "sway_k": rng.choice((1, 2)),
                "flicker_k": rng.choice((3, 4, 5, 6)),
                "phase": rng.random(),
            }
        )
    return field


def embers(canvas, field, p):
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    core = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g, c = ImageDraw.Draw(glow), ImageDraw.Draw(core)
    span = BASE_H + 2 * EMBER_MARGIN
    for e in field:
        y = (e["y"] + EMBER_MARGIN - e["laps"] * span * p) % span - EMBER_MARGIN
        x = e["x"] + e["sway"] * math.sin(2 * math.pi * (e["sway_k"] * p + e["phase"]))
        flicker = math.sin(2 * math.pi * (e["flicker_k"] * p + e["phase"]))
        alpha = round(e["alpha"] * (0.7 + 0.3 * flicker))
        x, y, r = u(x), u(y), u(e["r"])
        g.ellipse(
            (x - r * 4, y - r * 4, x + r * 4, y + r * 4),
            fill=e["color"] + (alpha // 3,),
        )
        c.ellipse((x - r, y - r, x + r, y + r), fill=e["color"] + (alpha,))
    canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(u(5))))
    canvas.alpha_composite(core.filter(ImageFilter.GaussianBlur(u(0.4))))


def smoke(canvas, p):
    """Kepulan dari cerobong: tiap kepulan lahir tipis, membesar, lalu pudar
    sebelum lahir lagi, jadi tidak ada lompatan saat loop berulang."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, (sx, sy) in enumerate(SMOKE_SOURCES):
        ages = sorted((p + k / SMOKE_PUFFS + i * 0.13) % 1 for k in range(SMOKE_PUFFS))
        # Yang tua dan besar digambar dulu supaya kepulan muda tetap terlihat.
        for age in reversed(ages):
            x = sx + 34 * age + 4 * math.sin(2 * math.pi * (1.5 * age + i * 0.3))
            y = sy - 95 * age
            r = 3 + 17 * age
            alpha = round(120 * math.sin(math.pi * age) ** 1.2)
            d.ellipse(
                (u(x - r), u(y - r), u(x + r), u(y + r)),
                fill=SMOKE_COLOR + (alpha,),
            )
    canvas.alpha_composite(layer.filter(ImageFilter.GaussianBlur(u(4))))


def mist_tile(seed=7):
    """Tekstur kabut yang bersambung horizontal: derau kasar diulang tiga kali,
    diperhalus, lalu diambil salinan tengahnya supaya tepi kiri-kanan cocok."""
    rng = random.Random(seed)
    tile_w = W // MIST_TILE
    cols, rows = 12, 6
    noise = Image.new("L", (cols, rows))
    noise.putdata([rng.randint(0, 255) for _ in range(cols * rows)])
    wide = Image.new("L", (cols * 3, rows))
    for k in range(3):
        wide.paste(noise, (k * cols, 0))
    # Blur sebelum dipotong, supaya tepi potongan ikut diperhalus oleh tetangganya.
    wide = wide.resize((tile_w * 3, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(u(6)))
    return wide.crop((tile_w, 0, tile_w * 2, H))


def mist_mask():
    """Kabut hanya di pita atap kota dan memudar ke arah teks di kiri."""
    horizontal = horizontal_mask(lambda x: smoothstep(0.3, 0.6, x))
    vertical = vertical_mask(
        lambda y: smoothstep(0.32, 0.5, y) * (1 - smoothstep(0.78, 0.95, y))
    )
    return ImageChops.multiply(horizontal, vertical)


def mist(canvas, tile, region, p):
    tile_w = tile.width
    offset = round(tile_w * p)
    strip = Image.new("L", (W + tile_w, H))
    for k in range(MIST_TILE + 2):
        strip.paste(tile, (k * tile_w - offset, 0))
    density = strip.crop((0, 0, W, H)).point(lambda v: round(v * MIST_ALPHA))
    canvas.paste(MIST_COLOR + (255,), mask=ImageChops.multiply(density, region))


def shine(canvas, mask, p):
    """Pita cahaya miring yang menyapu nama tembaga sekali tiap loop."""
    if p >= SHINE_SPAN:
        return
    left, top, right, bottom = mask.getbbox()
    band = u(46)
    # Mulai dan berakhir 3 lebar pita di luar huruf, saat kilaunya sudah nol.
    cx = left - 3 * band + (right - left + 6 * band) * (p / SHINE_SPAN)
    row = Image.new("L", (W, 1))
    row.putdata([round(215 * math.exp(-(((x - cx) / band) ** 2))) for x in range(W)])
    mid = (top + bottom) / 2
    # Geser tiap baris sebanding jaraknya dari tengah supaya pita miring.
    slant = 0.4
    band_mask = row.resize((W, H)).transform(
        (W, H), Image.AFFINE, (1, slant, -slant * mid, 0, 1, 0)
    )
    canvas.paste(SHINE_COLOR + (255,), mask=ImageChops.multiply(band_mask, mask))


def frame(canvas):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    inset, arm, line = u(14), u(34), max(1, u(0.75))
    d.rectangle(
        (inset, inset, W - inset, H - inset), outline=COPPER + (90,), width=line
    )
    for sx, sy in ((0, 0), (1, 0), (0, 1), (1, 1)):
        x = W - inset if sx else inset
        y = H - inset if sy else inset
        dx = -arm if sx else arm
        dy = -arm if sy else arm
        d.line((x, y, x + dx, y), fill=COPPER + (230,), width=u(1.5))
        d.line((x, y, x, y + dy), fill=COPPER + (230,), width=u(1.5))
        d.regular_polygon((x, y, u(4)), 4, fill=COPPER + (255,), outline=DEEP + (255,))
    canvas.alpha_composite(layer)


def blades_mark(size):
    """Dua bilah pedang manuver 3D bersilang, versi raster dari divider-blades.svg."""
    s = 4  # supersampling supaya tepi miring halus
    box = u(size) * s
    img = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    for angle, body in ((-40, STONE), (40, (62, 66, 59))):
        blade = Image.new("RGBA", (box, box), (0, 0, 0, 0))
        d = ImageDraw.Draw(blade)
        cy, k = box / 2, box / 100
        d.polygon(
            [
                (18 * k, cy - 4 * k),
                (84 * k, cy - 4 * k),
                (96 * k, cy),
                (84 * k, cy + 4 * k),
                (18 * k, cy + 4 * k),
            ],
            fill=body + (255,),
            outline=COPPER + (255,),
            width=round(1.6 * k),
        )
        d.line(
            (22 * k, cy - 1.2 * k, 86 * k, cy - 1.2 * k),
            fill=IVORY + (190,),
            width=round(1.2 * k),
        )
        d.rectangle((12 * k, cy - 9 * k, 17 * k, cy + 9 * k), fill=COPPER + (255,))
        d.rectangle(
            (2 * k, cy - 3.5 * k, 12 * k, cy + 3.5 * k), fill=COPPER_DARK + (255,)
        )
        img.alpha_composite(
            blade.rotate(angle, resample=Image.BICUBIC, center=(box / 2, box / 2))
        )
    d = ImageDraw.Draw(img)
    r = 4 * box / 100
    d.ellipse(
        (box / 2 - r, box / 2 - r, box / 2 + r, box / 2 + r),
        fill=COPPER + (255,),
        outline=DEEP + (255,),
        width=round(box / 100),
    )
    return img.resize((u(size), u(size)), Image.LANCZOS)


def draw_tracked(draw, x, baseline, text, font, fill, tracking):
    """Teks kapital berspasi lebar, setara letter-spacing di CSS situs."""
    for ch in text:
        draw.text((x, baseline), ch, font=font, fill=fill, anchor="ls")
        x += font.getlength(ch) + tracking
    return x


def gradient_fill(size, top, bottom):
    col = Image.new("RGBA", (1, size[1]))
    col.putdata(
        [
            tuple(
                round(a + (b - a) * y / max(1, size[1] - 1))
                for a, b in zip(top, bottom)
            )
            + (255,)
            for y in range(size[1])
        ]
    )
    return col.resize(size)


def name_block(canvas, font, x, baseline):
    mask_ivory = Image.new("L", (W, H), 0)
    mask_copper = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask_ivory).text(
        (x, baseline), NAME_FIRST, font=font, fill=255, anchor="ls"
    )
    x_last = x + font.getlength(NAME_FIRST + " ")
    ImageDraw.Draw(mask_copper).text(
        (x_last, baseline), NAME_LAST, font=font, fill=255, anchor="ls"
    )

    both = Image.new("L", (W, H), 0)
    both.paste(255, mask=mask_ivory)
    both.paste(255, mask=mask_copper)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 175), (0, u(4)), both)
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(u(10))))

    canvas.paste(Image.new("RGBA", (W, H), IVORY + (255,)), mask=mask_ivory)
    # Gradasi tembaga dari puncak huruf ke garis dasar, meniru kilau logam.
    top = baseline + font.getbbox(NAME_LAST, anchor="ls")[1]
    ramp = Image.new("RGBA", (W, H), COPPER_DARK + (255,))
    ramp.paste(gradient_fill((W, baseline - top), COPPER_LIGHT, COPPER_DARK), (0, top))
    canvas.paste(ramp, mask=mask_copper)
    return mask_copper


def build(assets):
    """Hasilkan frame-frame satu loop. Latar dan font disiapkan sekali; tiap frame
    hanya menambah lapisan bergerak lalu menggambar ulang bingkai dan teks."""
    base = background(assets)
    field = ember_field()
    tile, region = mist_tile(), mist_mask()
    mark = blades_mark(40)

    display = assets.font("fonts/aot/GermaniaOne-Regular.woff2", 112)
    heading = assets.font("fonts/aot/Cinzel-Variable.woff2", 15, "Bold")
    roles = assets.font("fonts/aot/Cinzel-Variable.woff2", 20, "Bold")
    body = assets.font("fonts/aot/Barlow-SemiBold.woff2", 13)
    left = u(72)

    frames = []
    for i in range(FRAMES):
        p = i / FRAMES
        canvas = base.copy()
        mist(canvas, tile, region, p)
        smoke(canvas, p)
        embers(canvas, field, p)
        frame(canvas)

        draw = ImageDraw.Draw(canvas)
        canvas.alpha_composite(mark, (left - u(4), u(70)))
        draw_tracked(draw, left + u(46), u(96), KICKER, heading, COPPER, u(15 * 0.32))

        copper = name_block(canvas, display, left - u(3), u(214))
        shine(canvas, copper, p)

        draw = ImageDraw.Draw(canvas)
        for k, line in enumerate(ROLES):
            draw_tracked(
                draw, left, u(262 + k * 33), line, roles, IVORY + (235,), u(20 * 0.15)
            )

        y = u(330)
        draw.line((left, y, left + u(54), y), fill=COPPER, width=u(1.5))
        draw.regular_polygon((left + u(62), y, u(3.5)), 4, fill=COPPER)
        draw_tracked(
            draw, left + u(76), y + u(4.5), FOOTER, body, IVORY + (150,), u(13 * 0.28)
        )
        frames.append(canvas.convert("RGB"))
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--assets", help="folder public/assets portofolio (default: unduh dari situs)"
    )
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--quality", type=int, default=70)
    args = parser.parse_args()

    frames = build(Assets(args.assets))
    frames[0].save(
        args.out,
        "WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_MS,
        loop=0,
        quality=args.quality,
        method=6,
    )
    print(
        f"{args.out} {W}x{H} {len(frames)} frame {args.out.stat().st_size // 1024} KB"
    )


if __name__ == "__main__":
    main()
