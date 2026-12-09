"""Bangun SVG tech stack beranimasi di aot/stack-*.svg.

Ikon diambil sekali dari skillicons.dev (MIT) lalu disimpan di repo, jadi README
tidak bergantung ke layanan luar saat dibuka. Item tanpa ikon di skillicons
dijadikan pill berwarna. Jalankan ulang setelah mengubah STACK:

    python3 aot/build_stack.py
"""

import re
import urllib.request
from html import escape
from pathlib import Path

# (judul file, ikon skillicons, [(label, warna latar, warna teks)])
STACK = {
    "languages": (
        "php,py,js,ts,kotlin,html,css,bash",
        [("SQL", "#336791", "#fff")],
    ),
    "frameworks": (
        "laravel,alpinejs,react,nextjs,vue,nodejs,express,nestjs,prisma,tailwind,bootstrap,sass,jquery,vite,threejs",
        [
            ("CodeIgniter", "#EF4223", "#fff"),
            ("Livewire", "#4E56A6", "#fff"),
            ("Inertia.js", "#9553E9", "#fff"),
            ("Framer Motion", "#0055FF", "#fff"),
            ("Filament", "#FDAE4B", "#111"),
            ("Laravel Reverb", "#FF2D20", "#fff"),
            ("Laravel Sanctum", "#FF2D20", "#fff"),
            ("Leaflet", "#199900", "#fff"),
            ("Chart.js", "#FF6384", "#fff"),
            ("PWA", "#5A0FC8", "#fff"),
        ],
    ),
    "database": ("mysql,postgres,sqlite,redis", [("MariaDB", "#003545", "#fff")]),
    "security": (
        "kali",
        [
            ("Burp Suite", "#FF6633", "#fff"),
            ("Nmap", "#0E83CD", "#fff"),
            ("OWASP ZAP", "#00549E", "#fff"),
            ("Metasploit", "#2596CD", "#fff"),
            ("Wireshark", "#1679A7", "#fff"),
            ("sqlmap", "#CE2029", "#fff"),
            ("Hashcat", "#2E2E2E", "#fff"),
        ],
    ),
    "devops": (
        "linux,arch,nginx,docker,githubactions,git,cloudflare,pnpm,androidstudio",
        [
            ("Apache", "#D22128", "#fff"),
            ("Docker Compose", "#2496ED", "#fff"),
            ("MinIO", "#C72E49", "#fff"),
        ],
    ),
    "testing": (
        "jest,selenium",
        [
            ("PHPUnit", "#6BA5C9", "#111"),
            ("Pest", "#A855F7", "#fff"),
            ("ESLint", "#4B32C3", "#fff"),
            ("Prettier", "#F7B93E", "#111"),
            ("Puppeteer", "#40B5A4", "#fff"),
            ("Swagger", "#85EA2D", "#111"),
            ("JWT", "#000000", "#fff"),
            ("Gemini API", "#8E75B2", "#fff"),
            ("QRIS", "#E4002B", "#fff"),
            ("Binance Pay", "#F0B90B", "#111"),
            ("Web Push", "#4285F4", "#fff"),
            ("GTFS", "#0F9D58", "#fff"),
        ],
    ),
}

# Nama tampilan untuk alt text; ID skillicons yang sudah jelas tidak perlu dipetakan
NAMES = {
    "php": "PHP",
    "py": "Python",
    "js": "JavaScript",
    "ts": "TypeScript",
    "kotlin": "Kotlin",
    "html": "HTML5",
    "css": "CSS3",
    "bash": "Bash",
    "laravel": "Laravel",
    "alpinejs": "Alpine.js",
    "react": "React",
    "nextjs": "Next.js",
    "vue": "Vue.js",
    "nodejs": "Node.js",
    "express": "Express.js",
    "nestjs": "NestJS",
    "prisma": "Prisma",
    "tailwind": "Tailwind CSS",
    "bootstrap": "Bootstrap",
    "sass": "Sass",
    "jquery": "jQuery",
    "vite": "Vite",
    "threejs": "Three.js",
    "mysql": "MySQL",
    "postgres": "PostgreSQL",
    "sqlite": "SQLite",
    "redis": "Redis",
    "kali": "Kali Linux",
    "linux": "Linux",
    "arch": "Arch Linux",
    "nginx": "Nginx",
    "docker": "Docker",
    "githubactions": "GitHub Actions",
    "git": "Git",
    "cloudflare": "Cloudflare",
    "pnpm": "pnpm",
    "androidstudio": "Android",
    "jest": "Jest",
    "selenium": "Selenium",
}

WIDTH, ICON, GAP, PILL_H, PAD = 860, 52, 14, 30, 6
CSS = """
.pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.3,1.6,.5,1) both}
.bob{animation:bob 3.2s ease-in-out infinite}
.shine{animation:shine 4s ease-in-out infinite}
@keyframes pop{from{opacity:0;transform:scale(.2)}}
@keyframes bob{50%{transform:translateY(-5px)}}
@keyframes shine{0%,60%{transform:translateX(-200px)}100%{transform:translateX(1100px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def fetch_icons(ids: str) -> list[str]:
    url = f"https://skillicons.dev/icons?i={ids}&perline=50"
    req = urllib.request.Request(url, headers={"User-Agent": "stack-builder"})
    body = urllib.request.urlopen(req, timeout=30).read().decode()
    icons = re.findall(
        r'<g transform="translate\(\d+, \d+\)">(.*?)</g>\s*(?=<g transform="translate|</svg>)',
        body,
        re.DOTALL,
    )
    assert len(icons) == len(ids.split(",")), f"ikon kurang untuk {ids}"
    return [i.strip() for i in icons]


def pill_width(label: str) -> int:
    return round(len(label) * 7.1 + 26)


def build(icons: list[str], pills: list[tuple[str, str, str]], title: str) -> str:
    items, x, y, n = [], 0, PAD, 0

    def place(w, h):
        nonlocal x, y
        if x and x + w > WIDTH:
            x, y = 0, y + h + GAP
        pos = (x, y)
        x += w + GAP
        return pos

    for svg in icons:
        px, py = place(ICON, ICON)
        inner = f'<svg x="{px}" y="{py}" width="{ICON}" height="{ICON}" viewBox="0 0 256 256">{svg}</svg>'
        items.append((inner, n))
        n += 1

    if pills:
        x, y = 0, (y + ICON + GAP) if icons else y
    for label, bg, fg in pills:
        w = pill_width(label)
        px, py = place(w, PILL_H)
        inner = (
            f'<rect x="{px}" y="{py}" width="{w}" height="{PILL_H}" rx="8" fill="{bg}" stroke="#f59e0b" stroke-opacity=".35"/>'
            f'<text x="{px + w / 2}" y="{py + 20}" text-anchor="middle" fill="{fg}" textLength="{w - 22}" '
            f'lengthAdjust="spacingAndGlyphs">{escape(label)}</text>'
        )
        items.append((inner, n))
        n += 1

    height = y + (PILL_H if pills else ICON) + PAD + 8
    body = "\n".join(
        f'<g class="pop" style="animation-delay:{i * 0.08:.2f}s"><g class="bob" style="animation-delay:{i * 0.21 % 3.2:.2f}s">{inner}</g></g>'
        for inner, i in items
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -4 {WIDTH} {height}" width="{WIDTH}" height="{height}" role="img" aria-label="{escape(title)}">
<style>{CSS}</style>
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<g font-family="'Segoe UI',Verdana,sans-serif" font-size="13" font-weight="700">
{body}
</g>
<rect class="shine" x="0" y="-4" width="160" height="{height}" fill="url(#g)" pointer-events="none"/>
</svg>
"""


if __name__ == "__main__":
    out = Path(__file__).parent
    for name, (ids, pills) in STACK.items():
        icons = fetch_icons(ids) if ids else []
        names = [NAMES.get(i, i) for i in ids.split(",")]
        title = ", ".join(names + [p[0] for p in pills])
        (out / f"stack-{name}.svg").write_text(build(icons, pills, title))
        print(f"stack-{name}.svg: {len(icons)} ikon, {len(pills)} pill")
