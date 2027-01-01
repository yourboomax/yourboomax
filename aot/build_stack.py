"""Bangun SVG tech stack beranimasi di aot/stack-*.svg.

Ikon diambil sekali lalu disimpan di repo, jadi README tidak bergantung ke
layanan luar saat dibuka. Jalankan ulang setelah mengubah STACK:

    python3 aot/build_stack.py

Sumber ikon:
- skillicons.dev (MIT) untuk ID di kolom pertama
- "si:<slug>" = Simple Icons (CC0)
- URL = logo resmi dari repo project atau Wikimedia Commons
- "own:<nama>" = ikon generik buatan sendiri untuk teknologi tanpa logo
"""

import base64
import re
import urllib.request
from html import escape
from pathlib import Path

WIKI = "https://commons.wikimedia.org/wiki/Special:FilePath/"
RAW = "https://raw.githubusercontent.com/"

# kategori: (ID skillicons, [(nama, sumber)])
STACK = {
    "languages": ("php,py,js,ts,kotlin,rust,cpp,html,css,bash,powershell", [("SQL", "own:sql")]),
    "frameworks": (
        "laravel,alpinejs,react,nextjs,vue,nodejs,express,nestjs,prisma,tailwind,bootstrap,sass,jquery,vite,threejs",
        [
            ("CodeIgniter", "si:codeigniter"),
            ("Livewire", "si:livewire"),
            ("Inertia.js", "si:inertia"),
            ("Framer Motion", "si:framer"),
            ("Filament", "si:filament"),
            ("Laravel Reverb", RAW + "laravel/reverb/main/art/logo.svg"),
            ("Laravel Sanctum", RAW + "laravel/sanctum/4.x/art/logo.svg"),
            ("Leaflet", "si:leaflet"),
            ("Chart.js", "si:chartdotjs"),
            ("PWA", "si:pwa"),
        ],
    ),
    "database": ("mysql,postgres,sqlite,redis", [("MariaDB", "si:mariadb")]),
    "security": (
        "kali",
        [
            ("Burp Suite", "si:burpsuite"),
            ("Nmap", WIKI + "Antu_nmap_icon.svg"),
            ("OWASP ZAP", "si:zap"),
            ("Metasploit", "si:metasploit"),
            ("Wireshark", "si:wireshark"),
            ("sqlmap", WIKI + "Sqlmap_logo.png"),
            ("Hashcat", "si:hashcat"),
        ],
    ),
    "devops": (
        "linux,arch,nginx,docker,githubactions,git,cloudflare,pnpm,androidstudio",
        [
            ("Apache", "si:apache"),
            ("Docker Compose", RAW + "docker/compose/main/logo.png"),
            ("MinIO", "si:minio"),
        ],
    ),
    "testing": (
        "jest,selenium",
        [
            ("PHPUnit", RAW + "sebastianbergmann/phpunit/main/.github/img/phpunit.svg"),
            ("Pest", RAW + "pestphp/art/master/logo.svg"),
            ("ESLint", "si:eslint"),
            ("Prettier", "si:prettier"),
            ("Puppeteer", "si:puppeteer"),
            ("Swagger", "si:swagger"),
            ("JWT", "si:jsonwebtokens"),
            ("Gemini API", "si:googlegemini"),
            ("QRIS", WIKI + "QRIS_Logo.svg"),
            ("Binance Pay", "si:binance"),
            ("Web Push", "own:bell"),
            ("GTFS", WIKI + "GTFS_logo_from_gtfs.org.png"),
        ],
    ),
}

# Nama tampilan untuk alt text
NAMES = {
    "php": "PHP", "py": "Python", "js": "JavaScript", "ts": "TypeScript", "kotlin": "Kotlin",
    "rust": "Rust", "cpp": "C++", "html": "HTML5", "css": "CSS3", "bash": "Bash", "powershell": "PowerShell",
    "laravel": "Laravel", "alpinejs": "Alpine.js",
    "react": "React", "nextjs": "Next.js", "vue": "Vue.js", "nodejs": "Node.js", "express": "Express.js",
    "nestjs": "NestJS", "prisma": "Prisma", "tailwind": "Tailwind CSS", "bootstrap": "Bootstrap",
    "sass": "Sass", "jquery": "jQuery", "vite": "Vite", "threejs": "Three.js", "mysql": "MySQL",
    "postgres": "PostgreSQL", "sqlite": "SQLite", "redis": "Redis", "kali": "Kali Linux",
    "linux": "Linux", "arch": "Arch Linux", "nginx": "Nginx", "docker": "Docker",
    "githubactions": "GitHub Actions", "git": "Git", "cloudflare": "Cloudflare", "pnpm": "pnpm",
    "androidstudio": "Android", "jest": "Jest", "selenium": "Selenium",
}  # fmt: skip

OWN = {
    "sql": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="1.6">'
    '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/></svg>',
    "bell": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#fbbf24" stroke-width="1.6" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M6 9a6 6 0 0 1 12 0c0 6 2.5 7 2.5 8h-17C3.500 16 6 15 6 9z"/>'
    '<path d="M10 20.500a2 2 0 0 0 4 0M19 3.500c1.300 1 2.200 2.500 2.500 4.200M5 3.500C3.700 4.500 2.800 6 2.500 7.700"/></svg>',
}

WIDTH, ICON, GAP, PAD = 860, 52, 14, 6
TILE = "#242938"  # sama dengan latar skillicons supaya semua tile seragam
CSS = """
.pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.3,1.6,.5,1) both}
.bob{animation:bob 3.2s ease-in-out infinite}
.shine{animation:shine 4s ease-in-out infinite}
@keyframes pop{from{opacity:0;transform:scale(.2)}}
@keyframes bob{50%{transform:translateY(-5px)}}
@keyframes shine{0%,60%{transform:translateX(-200px)}100%{transform:translateX(1100px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "stack-builder"})
    return urllib.request.urlopen(req, timeout=30).read()


def skillicons(ids: str) -> list[str]:
    body = get(f"https://skillicons.dev/icons?i={ids}&perline=50").decode()
    icons = re.findall(
        r'<g transform="translate\(\d+, \d+\)">(.*?)</g>\s*(?=<g transform="translate|</svg>)',
        body,
        re.DOTALL,
    )
    assert len(icons) == len(ids.split(",")), f"ikon kurang untuk {ids}"
    return [i.strip() for i in icons]


def is_dark(hex_color: str) -> bool:
    r, g, b = (int(hex_color[i : i + 2], 16) for i in (1, 3, 5))
    return 0.299 * r + 0.587 * g + 0.114 * b < 90


def extra(source: str) -> str:
    """Tile gelap berisi logo. Logo ditanam sebagai data URI supaya class/id
    bawaan file aslinya tidak bentrok dengan ikon lain di dokumen yang sama."""
    mime = "image/svg+xml"
    if source.startswith("own:"):
        data = OWN[source[4:]].encode()
    elif source.startswith("si:"):
        svg = get(f"https://cdn.simpleicons.org/{source[3:]}").decode()
        color = re.search(r'fill="(#[0-9A-Fa-f]{6})"', svg).group(1)
        if is_dark(color):  # warna brand gelap hilang di atas tile gelap
            svg = svg.replace(color, "#ffffff", 1)
        data = svg.encode()
    else:
        data = get(source)
        if source.endswith(".png"):
            mime = "image/png"
        elif "/laravel/" in source:
            # Logo resmi Reverb/Sanctum = kotak ikon 64x64 + wordmark; ambil kotaknya saja
            svg = re.sub(
                r'width="\d+" height="64" viewBox="[^"]*"',
                'width="64" height="64" viewBox="0 0 64 64"',
                data.decode(),
                count=1,
            )
            data = svg.encode()
    uri = f"data:{mime};base64,{base64.b64encode(data).decode()}"
    # wordmark lebar butuh area lebih lebar supaya tetap terbaca
    box = (
        (16, 224)
        if source.endswith(
            ("phpunit.svg", "art/master/logo.svg", "QRIS_Logo.svg", ".png")
        )
        else (42, 172)
    )
    return (
        f'<rect width="256" height="256" rx="60" fill="{TILE}"/>'
        f'<image href="{uri}" x="{box[0]}" y="{box[0]}" width="{box[1]}" height="{box[1]}"/>'
    )


def build(icons: list[str], title: str) -> str:
    cells, x, y = [], 0, PAD
    for i, svg in enumerate(icons):
        if x + ICON > WIDTH:
            x, y = 0, y + ICON + GAP
        cells.append(
            f'<g class="pop" style="animation-delay:{i * 0.08:.2f}s">'
            f'<g class="bob" style="animation-delay:{i * 0.21 % 3.2:.2f}s">'
            f'<svg x="{x}" y="{y}" width="{ICON}" height="{ICON}" viewBox="0 0 256 256">{svg}</svg></g></g>'
        )
        x += ICON + GAP
    height = y + ICON + PAD + 8
    body = "\n".join(cells)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -4 {WIDTH} {height}" width="{WIDTH}" height="{height}" role="img" aria-label="{escape(title)}">
<style>{CSS}</style>
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
{body}
<rect class="shine" x="0" y="-4" width="160" height="{height}" fill="url(#g)" pointer-events="none"/>
</svg>
"""


if __name__ == "__main__":
    out = Path(__file__).parent
    for name, (ids, extras) in STACK.items():
        icons = skillicons(ids) + [extra(src) for _, src in extras]
        names = [NAMES[i] for i in ids.split(",")] + [label for label, _ in extras]
        (out / f"stack-{name}.svg").write_text(build(icons, ", ".join(names)))
        print(f"stack-{name}.svg: {len(icons)} ikon")
