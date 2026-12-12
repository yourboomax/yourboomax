"""Bangun banner README di aot/banner.webp.

Latar, font, dan palet diambil dari situs dwijatmiko.my.id supaya banner
senada dengan portofolio. Jalankan ulang setelah mengubah teks atau tata letak:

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
import random
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ASSET_URL = "https://dwijatmiko.my.id/assets/"
OUT = Path(__file__).with_name("banner.webp")

# Desain dalam satuan 1280 x 400, dirender 2x supaya tajam di layar retina.
BASE_W, BASE_H = 1280, 400
SCALE = 2
W, H = BASE_W * SCALE, BASE_H * SCALE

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


def embers(canvas, seed=31):
    rng = random.Random(seed)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    core = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g, c = ImageDraw.Draw(glow), ImageDraw.Draw(core)
    for _ in range(85):
        # Lebih rapat di kanan dan bawah, seperti bara yang naik dari kota.
        x = u(BASE_W * (1 - rng.random() ** 1.6))
        y = u(BASE_H * (1 - rng.random() ** 1.3))
        r = u(rng.uniform(0.9, 2.6))
        color = rng.choice((COPPER, COPPER_LIGHT, (255, 196, 120)))
        alpha = rng.randint(110, 240)
        g.ellipse(
            (x - r * 4, y - r * 4, x + r * 4, y + r * 4), fill=color + (alpha // 3,)
        )
        c.ellipse((x - r, y - r, x + r, y + r), fill=color + (alpha,))
    canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(u(5))))
    canvas.alpha_composite(core.filter(ImageFilter.GaussianBlur(u(0.4))))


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


def build(assets):
    canvas = background(assets)
    embers(canvas)
    frame(canvas)

    display = assets.font("fonts/aot/GermaniaOne-Regular.woff2", 112)
    heading = assets.font("fonts/aot/Cinzel-Variable.woff2", 15, "Bold")
    roles = assets.font("fonts/aot/Cinzel-Variable.woff2", 20, "Bold")
    body = assets.font("fonts/aot/Barlow-SemiBold.woff2", 13)

    left = u(72)
    draw = ImageDraw.Draw(canvas)

    mark = blades_mark(40)
    canvas.alpha_composite(mark, (left - u(4), u(70)))
    draw_tracked(draw, left + u(46), u(96), KICKER, heading, COPPER, u(15 * 0.32))

    name_block(canvas, display, left - u(3), u(214))

    draw = ImageDraw.Draw(canvas)
    for i, line in enumerate(ROLES):
        draw_tracked(
            draw, left, u(262 + i * 33), line, roles, IVORY + (235,), u(20 * 0.15)
        )

    y = u(330)
    draw.line((left, y, left + u(54), y), fill=COPPER, width=u(1.5))
    draw.regular_polygon((left + u(62), y, u(3.5)), 4, fill=COPPER)
    draw_tracked(
        draw, left + u(76), y + u(4.5), FOOTER, body, IVORY + (150,), u(13 * 0.28)
    )

    return canvas.convert("RGB")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--assets", help="folder public/assets portofolio (default: unduh dari situs)"
    )
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()

    image = build(Assets(args.assets))
    image.save(args.out, "WEBP", quality=84, method=6)
    print(
        f"{args.out} {image.size[0]}x{image.size[1]} {args.out.stat().st_size // 1024} KB"
    )


if __name__ == "__main__":
    main()
