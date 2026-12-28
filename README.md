<p align="center">
  <img src="docs/assets/logo.svg" width="155" alt="Profil GitHub · Panduan">
</p>

# Profil GitHub · Panduan

Panduan singkat untuk menelusuri proyek, pengalaman dan kartu statistik pada profil ini.

![Markdown](https://img.shields.io/badge/Markdown-215a78) ![SVG](https://img.shields.io/badge/SVG-663b90) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-106251)

**[PRD dan status fitur](docs/PRD.md) · [Diagram sistem](docs/DIAGRAM.md) · [Dokumentasi](#dokumentasi)**

## Ringkasan PRD

Pengunjung dapat melihat bidang kerja, membandingkan peran dalam proyek, lalu membaca portofolio lengkap. Profil asli dan kredit visual dipertahankan di bawah.

- **Karya:** Tampilkan daftar proyek dan peran.
- **Teknologi:** Kelompokkan keahlian dalam panel visual.
- **Statistik:** Sertakan kartu aktivitas dan bahasa yang diperbarui terjadwal.

## Arsitektur

```mermaid
flowchart LR
    N0[Aset dan kartu] --> N1[README] --> N2[Profil GitHub]
```

[Lihat arsitektur, alur pengguna dan Struktur data](docs/DIAGRAM.md).

## Dokumentasi

- [Kebutuhan produk](docs/PRD.md) · [Diagram dan alur](docs/DIAGRAM.md)
- [Kartu statistik](profile/stats.svg) · [Bahasa](profile/top-langs.svg) · [Aset](aot/)

## Menjalankan secara lokal

Periksa pratinjau Markdown pada clone lokal dan buka tautan yang dirujuk. Tidak ada proses server yang diperlukan untuk membaca `README.md`.

Kartu tersedia sebagai SVG di repositori. Tidak perlu memicu workflow untuk memeriksa tampilan.

## Struktur folder

| Lokasi | Isi |
| --- | --- |
| `aot/` | Banner, pemisah dan panel teknologi |
| `profile/` | Kartu statistik |
| `.github/workflows/` | Jadwal pembaruan kartu |

## Pengujian

Periksa kredit, teks alternatif, tautan dan keterbacaan di layar kecil. Media eksternal dapat berubah tanpa perubahan pada repo.

---

<!--
  Tembok hidup: banner.webp (beranimasi, dibuat aot/build_banner.py) = puncak tembok,
  baris tengah = badan tembok berjendela, wall-base.svg = dasar tembok.
  - Jendela diisi GIF resmi Funimation tanpa watermark, di-hotlink dari GIPHY (bukan disalin ke repo).
  - Lebar 2.4% (pilar) dan 30.04% (jendela 16:9) harus sama dengan PILLAR_PCT/WINDOW_PCT di aot/build_wall.py supaya tingginya sama.
  - align="top" menghapus celah baseline di bawah tiap baris gambar sehingga tembok menyambung.
  - Baris tengah harus satu baris tanpa spasi: spasi antar-tag jadi celah dan bisa membuat jendela turun baris.
-->
<p align="center">
  <img src="./aot/banner.webp" alt="Dwi Jatmiko: Lecturer, Software Engineer, Cybersecurity, Penetration Tester" width="100%" align="top" /><br/>
  <img src="./aot/wall-pillar.svg" alt="" width="2.4%" align="top" /><a href="https://giphy.com/gifs/funimation-attack-on-titan-shingeki-no-kyojin-l0Iyoy5VglR6QKJiw"><img src="https://media.giphy.com/media/l0Iyoy5VglR6QKJiw/giphy.gif" alt="Eren slashes at the Colossal Titan through its steam" width="30.04%" align="top" /></a><img src="./aot/wall-pillar.svg" alt="" width="2.4%" align="top" /><a href="https://giphy.com/gifs/funimation-attack-on-titan-shingeki-no-kyojin-l0IybALhvyJCHQ6qc"><img src="https://media.giphy.com/media/l0IybALhvyJCHQ6qc/giphy.gif" alt="Scouts anchor their ODM gear into the wall and run up it" width="30.04%" align="top" /></a><img src="./aot/wall-pillar.svg" alt="" width="2.4%" align="top" /><a href="https://giphy.com/gifs/funimation-attack-on-titan-shingeki-no-kyojin-3ohze0lD0Cqrto1dxS"><img src="https://media.giphy.com/media/3ohze0lD0Cqrto1dxS/giphy.gif" alt="Titans march across the plains toward the wall" width="30.04%" align="top" /></a><img src="./aot/wall-pillar.svg" alt="" width="2.4%" align="top" /><br/>
  <img src="./aot/wall-base.svg" alt="Wall panels: the Colossal Titan, scaling the wall, titans at the wall" width="100%" align="top" /><br/>
  <sub>GIFs by <a href="https://giphy.com/funimation">Funimation</a> via GIPHY</sub>
</p>

<!-- Kartu statistik Claude Code: SVG di gist ditimpa collector terjadwal. URL raw sengaja tanpa SHA commit supaya selalu versi terbaru; GitHub memuatnya langsung (tanpa camo) dan gist mengirim Cache-Control max-age=300, jadi paling lama basi 5 menit. -->
<p align="center">
  <a href="https://gist.github.com/yourboomax/a410dd12d331a31c660f752ee29f8e89"><img src="https://gist.githubusercontent.com/yourboomax/a410dd12d331a31c660f752ee29f8e89/raw/claude-stats.svg" alt="Claude Code stats" width="840" /></a>
</p>

<h1 align="center">Hi, I'm Dwi Jatmiko ⚔️</h1>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Bebas+Neue&size=30&duration=2800&pause=900&color=F59E0B&center=true&vCenter=true&width=720&lines=Lecturer+at+Universitas+Nurdin+Hamzah;Building+secure+full-stack+apps;Breaking+them+responsibly;Founder+of+Omnisaku+and+Dwigital;Beyond+the+walls" alt="Lecturer at Universitas Nurdin Hamzah · Building secure full-stack apps · Breaking them responsibly · Founder of Omnisaku and Dwigital" />
</p>

<!-- GIF resmi Funimation di GIPHY, di-hotlink (bukan disalin ke repo) supaya tetap di bawah lisensi embed GIPHY. Hanya yang tanpa watermark. -->
<p align="center">
  <a href="https://giphy.com/gifs/funimation-falling-attack-on-titan-3oKIPBztGGP7CELsNG"><img src="https://media.giphy.com/media/3oKIPBztGGP7CELsNG/200.gif" alt="Mikasa runs down the wall with ODM gear" height="120" /></a>
  <a href="https://giphy.com/gifs/funimation-attack-on-titan-shingeki-no-kyojin-3o7buiXTKpaF9KS92g"><img src="https://media.giphy.com/media/3o7buiXTKpaF9KS92g/200.gif" alt="Attack on Titan ODM gear" height="120" /></a>
  <a href="https://giphy.com/gifs/funimation-attack-on-titan-shingeki-no-kyojin-3o7bu6m6ZHinKHonQs"><img src="https://media.giphy.com/media/3o7bu6m6ZHinKHonQs/200.gif" alt="Attack on Titan titans" height="120" /></a>
  <br/><sub>GIFs by <a href="https://giphy.com/funimation">Funimation</a> via GIPHY</sub>
</p>

<p align="center">
  <strong>Lecturer · Software Engineer · Cybersecurity · Penetration Tester</strong><br/>
  Jambi, Indonesia · Open to Work · Hybrid / Remote
</p>

<p align="center">
  <a href="https://dwijatmiko.my.id"><img src="https://img.shields.io/badge/Portfolio-dwijatmiko.my.id-0A66C2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <a href="https://linkedin.com/in/dwijatmiko31"><img src="https://img.shields.io/badge/LinkedIn-dwijatmiko31-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:dwijatmiko090@gmail.com"><img src="https://img.shields.io/badge/Email-dwijatmiko090@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

<p align="center">
  <a href="https://instagram.com/realmichiko_"><img src="https://img.shields.io/badge/Instagram-realmichiko__-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" /></a>
  <a href="https://wa.me/6282276246922"><img src="https://img.shields.io/badge/WhatsApp-Chat-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp" /></a>
  <a href="https://github.com/ciptareka-id"><img src="https://img.shields.io/badge/Org-@ciptareka--id-181717?style=for-the-badge&logo=github&logoColor=white" alt="ciptareka-id" /></a>
  <a href="https://github.com/omnisaku"><img src="https://img.shields.io/badge/Org-@omnisaku-181717?style=for-the-badge&logo=github&logoColor=white" alt="omnisaku" /></a>
</p>

<img src="./aot/divider.svg" alt="" width="100%" />

I'm a lecturer at Universitas Nurdin Hamzah, a software engineer, and an information systems researcher. I build secure full-stack web applications, run cybersecurity assessments, and publish research indexed in **SINTA 2**. Some days it's the developer hat, some days the security hat. What matters is that the result is clean, usable, and responsible.

Graduated with a **Master's in Information Systems (M.Kom)** from Universitas Dinamika Bangsa in 2026 (GPA 3.89), after earning a **Bachelor's in Information Systems (S.Kom)** from Universitas Nurdin Hamzah. Day to day I'm mostly in PHP/Laravel, running assessments with security tooling, and shipping digital products end to end.

<p align="center">
  <img src="https://img.shields.io/badge/Experience-8%2B_roles-b91c1c?style=for-the-badge&labelColor=14070d" alt="8+ roles" />
  <img src="https://img.shields.io/badge/Projects-48-f59e0b?style=for-the-badge&labelColor=14070d" alt="48 projects" />
  <img src="https://img.shields.io/badge/Tech_Stack-99%2B-2563eb?style=for-the-badge&labelColor=14070d" alt="99+ tech stack" />
  <img src="https://img.shields.io/badge/Certifications-11-15803d?style=for-the-badge&labelColor=14070d" alt="11 certifications" />
</p>

### ⚔️ What I do · <sub><i>Scout duties</i></sub>

- **Web & app development**: websites, web apps, and information systems built to a sensible security standard
- **Penetration testing**: application and IT infrastructure security testing, finding the gaps before someone else does
- **Security assessment**: vulnerability analysis, code security audits, and remediation recommendations
- **Side ventures**: building and running digital products end to end: [Omnisaku](https://omnisaku.com) (with [Sakuplay](https://sakuplay.id) for games), [Dwigital](https://dwigital.id), [Warung Dwi](https://warungdwi.com) and [WujudKode](https://wujudkode.id) (IT services studio)
- **Civic tech**: founding and building public-service systems with university teams for the Jambi Smart City Application Challenge 2026

<img src="./aot/divider.svg" alt="" width="100%" />

### 🏰 Projects · <sub><i>Expeditions beyond the walls</i></sub>

| Project                            | Role                                         | Summary                                                                                                                                                                                                    | Link                                                                                                            |
| ---------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Portofolio Dwi Jatmiko**         | Personal work · Developer                    | Combined a filterable project catalog, managed content, and GitHub stats with downloadable PNG cards for Stories and feed posts (Laravel 12, React 19, Canvas).                                            | [dwijatmiko.my.id](https://dwijatmiko.my.id)                                                                    |
| **NURZA**                          | -                                            | AI assistant for university inquiries via web chat and WhatsApp, with handoff to staff.                                                                                                                    | -                                                                                                               |
| **Arunika**                        | -                                            | Company profile website in Indonesian and English with service descriptions, a product portfolio, and FAQs.                                                                                                | -                                                                                                               |
| **Prototipe Katalog Game**         | UI prototype · Developer                     | Catalog search, simulated orders, local invoices, and transaction lookup in the browser (React, Vite, localStorage). No backend or real payments.                                                          | -                                                                                                               |
| **Declofe Digistore**              | Digital store module · Developer             | Contributed to the member-wallet module of a digital-store web app (Laravel 12, Blade): QRIS top-ups, balance payments, transaction history, refunds for failed orders, and concurrency testing.           | -                                                                                                               |
| **OpenTopup**                      | Open-source creator & developer              | Top-up store with ID checks, checkout, automatic invoice updates, and replaceable payment and supplier integrations (Laravel 12, Inertia 3, React 19, Tailwind CSS 4).                                     | [GitHub](https://github.com/yourboomax/opentopup)                                                               |
| **Artisec**                        | Open-source creator & developer              | Static Laravel checker that traces input flows without running the app; reports locations and remediation suggestions and supports SARIF in CI (PHP, AST, GitHub Actions).                                 | [GitHub](https://github.com/yourboomax/artisec)                                                                 |
| **Rivion**                         | Commerce · Full-stack developer              | Storefront, game ID checks, package selection, direct purchases, order status updates, and a workflow for reviewing package prices (Laravel 12, React 19).                                                 | [rivion.id](https://rivion.id)                                                                                  |
| **SakuStok**                       | Own venture · Founder & full-stack developer | Catalog sync, paginated prices, purchases by service, and a reseller panel for deposits, transaction history, and reports (Laravel 12, Blade, Alpine.js, Tailwind CSS).                                    | -                                                                                                               |
| **Statistik agen coding**          | Personal work · Developer                    | Shows token usage per agent on the website and an automatically updated Claude Code SVG card on this profile.                                                                                              | [Portfolio](https://dwijatmiko.my.id/#claude-code) · [PR #16](https://github.com/yourboomax/yourboomax/pull/16) |
| **Orca, pesan validasi plugin**    | Open-source contribution · PR author         | Proposed clearer error messages when Tree or Table components reject data, with tests (TypeScript, React).                                                                                                 | [Open PR](https://github.com/stablyai/orca/pull/67375)                                                          |
| **BookCycle**                      | Community application · Developer            | Second-hand book marketplace for buying, exchanging, and donating books, with photo uploads, catalog curation, a shopping cart, and team notifications (Laravel, React).                                   | -                                                                                                               |
| **Profil perusahaan**              | Team contribution · Developer                | Built a responsive interface, connected content to a database, and prepared a rollback plan (Laravel, React).                                                                                              | -                                                                                                               |
| **WujudKode**                      | Own venture · Owner & developer              | Service catalog, consultation form, and a client portal for tracking project milestones, posting comments, and downloading files (Laravel 13, Livewire 4).                                                 | [wujudkode.id](https://wujudkode.id)                                                                            |
| **Aplikasi Web Rekap Penjualan**   | Business application · Developer             | Sales recording per category, report printing, and Excel export (Laravel 11, Blade, Laravel Excel).                                                                                                        | -                                                                                                               |
| **Faktur dan pengiriman digital**  | Commerce module · Developer                  | Per-store invoice numbering, order lookup, and product delivery after payment confirmation (PHP, MySQL).                                                                                                   | -                                                                                                               |
| **MOKOTOPUP**                      | Client · Full-stack developer                | Pre-purchase checks for account names, regions, and Double Diamond bonuses, plus an MLBB calculator and transaction tracking (Laravel 12, Inertia, React 19).                                              | [mokotopup.com](https://mokotopup.com) · [Region check](https://mokotopup.com/cek-region)                       |
| **Omnisaku**                       | Own venture · Founder & full-stack developer | Digital catalog, automated processing, reseller API with webhooks, AI token usage checker, and refund estimator (Laravel 12, React, REST API).                                                             | [omnisaku.com](https://omnisaku.com) · [API docs](https://omnisaku.com/dokumentasi-api)                         |
| **Sakuplay**                       | Own venture · Founder & full-stack developer | Game top-ups, invoice checks, and boosting progress. Calculators estimate wins needed for a target win rate and diamonds needed for Magic Wheel (Laravel 12, Inertia, React 19).                           | [sakuplay.id](https://sakuplay.id) · [Calculator](https://sakuplay.id/kalkulator)                               |
| **Warung Dwi**                     | Own venture · Owner & developer              | Premium accounts, games, social media services, mobile credit, and PPOB with automated payments and transaction lookup (Laravel 13, PHP). The Kotlin Android app uses WebView history for back navigation. | [warungdwi.com](https://warungdwi.com) · [About](https://warungdwi.com/tentang)                                 |
| **Dwigital**                       | Own venture · Founder & developer            | Catalog of premium accounts, games, and bills, reseller pricing, an API, and store rentals with custom domains (Laravel 12).                                                                               | [dwigital.id](https://dwigital.id) · [Pricing](https://dwigital.id/harga)                                       |
| **SMP IT Al-Muthmainnah**          | Client · Developer                           | Student admissions, teacher and parent portals, report cards, tuition payments, and attendance (Laravel 13, Alpine.js).                                                                                    | [smpitalmuthmainnah.my.id](https://smpitalmuthmainnah.my.id)                                                    |
| **SIPERBUKA**                      | Client · Developer                           | Catalog, book loans and returns, reports, and a digital reading room (Laravel 13, Alpine.js).                                                                                                              | [siperbuka.my.id](https://siperbuka.my.id)                                                                      |
| **Beladas Bersamo**                | Client · Developer                           | Dance catalog, performance bookings, attendance, and member panel (Laravel 13, Blade).                                                                                                                     | [beladasbersamo.my.id](https://beladasbersamo.my.id)                                                            |
| **Vydi Studio**                    | Client · Developer                           | Design and photo-editing services catalog, WhatsApp ordering, and order tracking (Laravel, Blade).                                                                                                         | [vydistudio.com](https://vydistudio.com)                                                                        |
| **RANTARA**                        | Team prototype · Founder & developer         | Digital waste bank with pickup schedules, weighing evidence, and point records (Laravel, React, PWA).                                                                                                      | -                                                                                                               |
| **Jambi Bus Kito**                 | Team prototype · Founder & developer         | Bus positions, arrival estimates, reminders, and voice guidance (Laravel 13, Leaflet, Web Push).                                                                                                           | -                                                                                                               |
| **ToeflLab**                       | Personal work · Owner & developer            | TOEFL practice with timed sessions, explanations, and score estimates (Laravel 13).                                                                                                                        | -                                                                                                               |
| **E-Presensi Kemenhaj**            | Institutional service · Developer            | Attendance records, leave and overtime requests, and supervisor approvals (Node.js, Express, MariaDB).                                                                                                     | -                                                                                                               |
| **QISTH**                          | Client · Developer                           | Fuzzy FUCOM weighting, PPIU ranking with Fuzzy TOPSIS, and a public ranking page (Laravel 12).                                                                                                             | [qisth.my.id](https://qisth.my.id)                                                                              |
| **SIMARSIP**                       | Institutional service · Developer            | Correspondence, archives, and disposition management (Laravel 13).                                                                                                                                         | -                                                                                                               |
| **RuangKerja**                     | Institutional service · Developer            | File sharing and task tracking with owners and due dates (Node.js, JavaScript).                                                                                                                            | -                                                                                                               |
| **Chie Topup**                     | Commerce · Developer                         | Added game ID checks, grouped social media services by platform, and built mobile filters for a two-theme top-up store (Laravel 13, Inertia, React, TypeScript).                                           | -                                                                                                               |
| **Breachly**                       | Personal work · Founder & developer          | Security education platform with challenges and isolated labs (Laravel 13, Livewire).                                                                                                                      | [breachly.my.id](https://breachly.my.id)                                                                        |
| **LapakKit**                       | Personal work · Founder & developer          | Digital store rental with multiple themes and layouts (Laravel 12).                                                                                                                                        | -                                                                                                               |
| **Eberkah**                        | Personal work · Founder & developer          | Student management, reports, and document exports (Laravel 11).                                                                                                                                            | -                                                                                                               |
| **Seleksi asisten laboratorium**   | Research · Researcher & developer            | Ranking with Fuzzy BWM and Fuzzy TOPSIS and Monte Carlo simulation (Laravel, MySQL).                                                                                                                       | -                                                                                                               |
| **PTSP Kemenhaj Jambi**            | Institutional service · Developer            | Service submissions, document verification, and digital letter issuance (NestJS, React, TypeScript).                                                                                                       | -                                                                                                               |
| **Hospital Information System**    | Programmer                                   | Development of a hospital information system.                                                                                                                                                              | -                                                                                                               |
| **PTA Jambi**                      | Security assessment · Security assessor      | Website assessment and remediation recommendations.                                                                                                                                                        | -                                                                                                               |
| **Profil Desa Muara Niro**         | Public service · Developer                   | News, infographics, and online letter requests (PHP, MySQL).                                                                                                                                               | -                                                                                                               |
| **Sistem akademik PKP Al-Hidayah** | Education · Developer                        | Schedules, attendance, grades, and report cards (PHP, MySQL).                                                                                                                                              | -                                                                                                               |
| **SPK Pemilihan Satpam Terbaik**   | Decision support · Developer                 | Weighted ranking with AHP (PHP, MySQL).                                                                                                                                                                    | -                                                                                                               |
| **AutomataLab**                    | Education · Creator                          | Interactive material and pattern testing for regex, NFA, and DFA (Laravel 13, Livewire).                                                                                                                   | -                                                                                                               |
| **CTF UNH 2026**                   | Education · Creator                          | Tiered beginner challenges and a team scoreboard (PHP, MySQL).                                                                                                                                             | -                                                                                                               |
| **Dwigital Temp Mail**             | Personal work · Creator                      | Temporary inbox with automatic updates (PHP, MySQL).                                                                                                                                                       | -                                                                                                               |
| **AegisForge**                     | Personal work · Creator                      | Evidence-based security assessment reporting (Python).                                                                                                                                                     | -                                                                                                               |
| **Flornixx**                       | Education · Creator                          | Network privacy education tool for a seminar (Python).                                                                                                                                                     | -                                                                                                               |

Some client work stays private for confidentiality reasons.

<details>
<summary><b>Omnisaku: full feature list</b></summary>

- **Buyers**: premium accounts, game top-ups, mobile credit, bills, electricity tokens and social media services in one catalog. Automatic nickname check, Buy Again from history, mandatory read-first popup before payment, daily flash sales, vouchers, instant search, live order feed, invoice lookup, refund estimator, leaderboard, verified reviews, per-order help desk with private attachments.
- **AI Token Checker and AI products**: free page showing quota, used and remaining tokens, expiry, request count and input/output tokens. Keys are never stored, logged or put in the URL, with a rate limit per IP. Saku-chan mascot reacts to quota state. Illustrated VS Code Custom Endpoint setup guide. Standalone Next.js version with gauges and docs. Multi-model Claude API Key catalog.
- **Saku AI assistant**: answers buyers 24/7 in natural Indonesian, recommends products with real catalog links, checks order status by Ref ID plus matching WhatsApp number, never sends personal data to the AI, falls back to a backup model when busy.
- **Payments**: QRIS with transparent fees, virtual accounts, e-wallets, wallet balance or wallet plus QRIS, Binance Pay with live USDT rate, QRIS or bank transfer deposits, refunds to bank or straight to partner balance including API orders.
- **Members, resellers and API**: WhatsApp and email verification with international numbers, approved reseller program with capital-back guarantee, reseller storefront with own prices and receipts, multi-level affiliate commissions, partner API with signed webhooks, IP whitelist and sandbox keys, OpenAPI docs and CSV price lists.
- **Website rental**: white-label store from Rp25.000 per month, renewed from balance. Renter panel for products, margins, look, domain and orders. CMS for logo, hero, brand colors, announcements and FAQ. Custom domains after DNS verification. Catalog via Development key, orders via Production key. Demo store and demo panel.
- **Operations**: live admin notifications plus WhatsApp, email and Discord alerts, Excel product management that applies only changed cells, best-seller report with CSV, live server health charts, rotating Digiflazz and VIP price sync with anti-loss price hints, CI deploy with tests, rollback and daily database backups.
- **Look, content and security**: digital shrine homepage with torii gate and ema cards, React Cyberpunk theme, scheduled seasonal themes, blog with per-article FAQ, product CTAs and performance reports, rich-result schema, sitemap index, llms.txt, per-product share images, site-cloning tool blocker, anti-fraud, admin 2FA, buyer location by country and city without storing IPs.

</details>

<details>
<summary><b>Dwigital: full feature list</b></summary>

- **Buyers**: premium accounts, game top-ups, social media services and bill payments in one store. Instant search, Promo page with daily flash sales, read-first popup on every checkout, invoice lookup without login, refund estimator, price list per category with product codes, buyer and visitor origin map by country and region, leaderboard and verified reviews.
- **AI Token Checker and AI products**: total quota, used, remaining, expiry, request count and input/output tokens with a safe or low status. Keys are not stored, never in the URL, five checks per minute. Illustrated VS Code Custom Endpoint guide. Claude API Key in Classic, Sprint and Unlimited variants. AI chat assistant that also checks order status with WhatsApp verification.
- **Payments**: automatic QRIS, virtual accounts and e-wallets with payment reminders, partial wallet payment topped up by QRIS, Binance USDT with one TxID per order, bank transfer bills confirmed by admin, branded printable invoices including Claude subscriptions.
- **Partners, resellers and API**: WhatsApp login, QRIS or transfer deposits, tiered pricing and tiered deposit bonuses, paid reseller program with capital-back days, multi-level affiliate payouts, reseller API with IP whitelist, signed webhooks, sandbox and OpenAPI, short product codes accepted next to variant IDs.
- **Supplier and catalog**: game, bill and social catalog synced every minute, bulk import of digital products from suppliers, supplier as backup stock when own stock runs out, store prices never overwritten by sync, duplicate merge, auto-hide for broken packages, Excel export and import.
- **Admin and account monitoring**: daily dashboard with revenue, profit, supplier balance and scheduler status, Notification Center with live popups, Claude account monitoring with private or shared slots, renewals and per-user logout, held Claude packages billed by QRIS or transfer, best sellers, product analytics, UTM sources, profit and tax reports, anti-loss price hints.
- **Website rental and services**: monthly store rental for partners on the Dwigital catalog with own products, markup, look and domain, rental margins recorded as commission, demo store and panel, website and app development packages.
- **Look and security**: Standard and Anime Mecha storefront themes, site copier bots blocked, anti-fraud, admin 2FA with owner, admin and marketing roles, encrypted account passwords, sanitized blog content, sitemap, price schema, automatic WebP and daily database backups.

</details>

<img src="./aot/divider.svg" alt="" width="100%" />

### 🛡️ Organizations · <sub><i>Regiments</i></sub>

| Org                                                  | What it is                                     | Repositories                                                                                                                                                                |
| ---------------------------------------------------- | ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [**@omnisaku**](https://github.com/omnisaku)         | Japanese-themed digital commerce venture       | `omnisaku` (storefront, member and reseller system, admin panel, public API, website rental, `token-checker` Next.js app), `sakuplay` (game top-up and rank boosting store) |
| [**@ciptareka-id**](https://github.com/ciptareka-id) | Product studio for client and in-house systems | `toko-dwigital` (Dwigital commerce platform), `eberkah` (boarding school management), `Toko-Digital`                                                                        |

<img src="./aot/divider.svg" alt="" width="100%" />

### 🗡️ Tech Stack · <sub><i>Gear loadout</i></sub>

**Languages**

<p>
  <img src="./aot/stack-languages.svg" alt="PHP, Python, JavaScript, TypeScript, Kotlin, HTML5, CSS3, Bash, SQL" />
</p>

**Frameworks & Libraries**

<p>
  <img src="./aot/stack-frameworks.svg" alt="Laravel, Alpine.js, React, Next.js, Vue.js, Node.js, Express.js, NestJS, Prisma, Tailwind CSS, Bootstrap, Sass, jQuery, Vite, Three.js, CodeIgniter, Livewire, Inertia.js, Framer Motion, Filament, Laravel Reverb, Laravel Sanctum, Leaflet, Chart.js, PWA" />
</p>

**Database**

<p>
  <img src="./aot/stack-database.svg" alt="MySQL, PostgreSQL, SQLite, Redis, MariaDB" />
</p>

**Security & Penetration Testing**

<p>
  <img src="./aot/stack-security.svg" alt="Kali Linux, Burp Suite, Nmap, OWASP ZAP, Metasploit, Wireshark, sqlmap, Hashcat" />
</p>

**DevOps & Infrastructure**

<p>
  <img src="./aot/stack-devops.svg" alt="Linux, Arch Linux, Nginx, Docker, GitHub Actions, Git, Cloudflare, pnpm, Android, Apache, Docker Compose, MinIO" />
</p>

**Testing & Quality / Integrations**

<p>
  <img src="./aot/stack-testing.svg" alt="Jest, Selenium, PHPUnit, Pest, ESLint, Prettier, Puppeteer, Swagger, JWT, Gemini API, QRIS, Binance Pay, Web Push, GTFS" />
</p>

The full, always up to date **99-item stack**, grouped exactly as above, lives on my portfolio: **[dwijatmiko.my.id](https://dwijatmiko.my.id/#skills)**

<img src="./aot/divider.svg" alt="" width="100%" />

### 📊 GitHub Stats · <sub><i>Scouting report</i></sub>

<p align="center">
  <img src="./profile/stats.svg" alt="GitHub Stats" height="165" />
  <img src="./profile/top-langs.svg" alt="Top Languages" height="165" />
</p>

<sup>Generated by a scheduled GitHub Action (`.github/workflows/grs.yml`) instead of the public `github-readme-stats.vercel.app` demo, which is frequently rate-limited/paused.</sup>

<img src="./aot/divider.svg" alt="" width="100%" />

### 🎖️ Experience · <sub><i>Service record</i></sub>

- **Lecturer**: Universitas Nurdin Hamzah, Jambi _(Sep 2026 - Present, part-time, hybrid)_
- **Information Technology Specialist**: Kementerian Haji dan Umrah Provinsi Jambi _(Aug 2026 - Dec 2026, seasonal, hybrid)_
- **Founder & Full-stack Developer**: Omnisaku _(Jan 2026 - Present, Jambi / Remote)_
- **Owner & Developer**: WujudKode _(Jan 2026 - Present, Jambi / Remote)_
- **Owner**: Warung Dwi _(Jan 2026 - Present, Jambi / Remote)_
- **Founder & Lead Developer**: RANTARA (1st place) and Jambi Bus Kito (2nd place), Jambi Smart City Application Challenge _(2026)_
- **Founder & Developer**: Dwigital _(Apr 2025 - Present, Jambi)_
- **Cyber Security Analyst**: Ciptareka, software house _(Apr 2025 - Present, Jambi)_
- **Security Assessor**: PTA Jambi _(Oct 2025, freelance)_
- **Programmer**: Rumah Sakit Baiturrahim, Jambi _(Jan 2024 - Jun 2024, on-site)_

### 🏆 Competitions · <sub><i>Battle honors</i></sub>

Lecturer by day, competitor by hobby. I join hackathons and IT business competitions, solo or with a team, and I am open to mentoring student teams.

- 🥇 **1st place**: RANTARA, Jambi Smart City Application Challenge _(2026)_
- 🥈 **2nd place**: Jambi Bus Kito, Jambi Smart City Application Challenge _(2026)_

### 🎓 Education & Research · <sub><i>Training corps</i></sub>

- 🎓 **Master's in Information Systems (M.Kom)**: Universitas Dinamika Bangsa _(Oct 2024 - Nov 2026)_, GPA 3.89
- 🎓 **Bachelor's in Information Systems (S.Kom)**: Universitas Nurdin Hamzah _(Aug 2020 - Dec 2024)_, GPA 3.85
- 🏅 Cambridge Assessment Scholarship: University of Cambridge _(2018)_
- 📄 Publication indexed **SINTA 2**: _"Laboratory Assistant Selection Using Fuzzy BWM and Fuzzy TOPSIS with Sensitivity Analysis and Monte Carlo Simulation"_, Jurnal Teknik Informatika (JUTIF), Vol. 7 No. 4, Aug 2026

### 📜 Certifications · <sub><i>Insignia</i></sub> <sup>(11 total, highlights below)</sup>

- BNSP · LSP Teknologi Digital: **Junior Web Developer** Competency Certificate _(2025)_
- UNAMA Language Center: **TOEFL Certificate of Achievement**, score 600 _(2026)_
- Cambridge Assessment English: **ESOL International**, score 100 _(2018)_
- Universitas Dinamika Bangsa: **M.Kom**, Information Systems _(2026)_
- Universitas Nurdin Hamzah: **S.Kom**, Information Systems _(2024)_

Full list of 11 certifications: **[dwijatmiko.my.id/#certifications](https://dwijatmiko.my.id/#certifications)**

<img src="./aot/divider.svg" alt="" width="100%" />

### 🕊️ A bit of context · <sub><i>Back inside the walls</i></sub>

- 📍 Based in **Jambi, Indonesia** · open to remote / freelance work
- 🏢 GitHub organizations: [@omnisaku](https://github.com/omnisaku) · [@ciptareka-id](https://github.com/ciptareka-id)
- ✉️ **dwijatmiko090@gmail.com** · 📱 [+62 822-7624-6922](https://wa.me/6282276246922)

For the full profile, services, and visual portfolio: **[dwijatmiko.my.id](https://dwijatmiko.my.id)**
Feel free to reach out to say hi, collaborate, or request a security assessment. 🤝

<p align="center">
  <img src="./aot/footer.svg" alt="Beyond the walls. Thanks for scouting my profile." width="100%" />
</p>
