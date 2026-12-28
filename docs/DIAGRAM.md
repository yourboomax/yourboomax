# Profil GitHub · Panduan · Diagram sistem

[Beranda](../README.md) · [PRD](./PRD.md)

## Arsitektur sistem

Rujukan implementasi: [Profil](../README.md) · [Aset](../aot/).

```mermaid
flowchart TD
    W[Jadwal] --> C[Kartu statistik]
    C --> M[README]
    A[Aset tampilan] --> M
    M --> G[Profil GitHub]
```

## Alur pengguna

Pengunjung membaca ringkasan, memilih kategori karya dan membuka portofolio bila memerlukan detail.

```mermaid
flowchart TD
    N0[Buka profil] --> N1[Tinjau proyek] --> N2[Lihat teknologi dan pengalaman] --> N3[Buka portofolio]
```

## Struktur data



```mermaid
flowchart TD
    A[Profil] --> A0[Proyek]
    A[Profil] --> A1[Panel teknologi]
    A[Profil] --> A2[Kartu statistik]
    A[Profil] --> A3[Kredit]
```

Tidak ada skema relasional yang dibuktikan untuk alur ini. Bagan menunjukkan struktur informasi pada halaman, bukan tabel aplikasi.
