---
id: PRD-005
title: Folder Video
type: production
status: draft
version: 0.1.1
created: 2026-12-21
updated: 2026-12-25
owner: founder
tags:
  - production
  - short-video
related:
  - PRD-001
  - PRD-002
derived_from: []
evidence_status: strategy-decision
---

# Folder Video

Satu folder per cerita, dengan nama yang sama seperti di `06-stories/`.

| Isi | Kegunaan |
|---|---|
| `naskah.md` | Naskah video per adegan |
| `storyboard.html`, `storyboard.png` | Storyboard bergambar |
| `sumber/` | Skrip pembuat naskah, storyboard, dan adegan |
| `assets/` | Gambar dan suara |
| `hasil/` | MP4 terbaru |
| `_simpanan/` | Versi lama |

**Tidak masuk GitHub:** semua MP4 dan `_simpanan/`. Cadangkan terpisah, karena hanya ada di laptop.

## Membuat ulang storyboard

```bash
python3 09-video/P5-S04-teka-teki-pohon-kurma/sumber/kurma.py
python3 09-video/P4-S02-sepatu-penuh-air/sumber/sepatu.py
python3 09-video/P3-S03-tamu-yang-keliru/sumber/tamu.py
python3 09-video/_bersama/board3.py
```

`board3.py` membuat storyboard Air Zamzam. Setelah itu, buat gambarnya:

```bash
python3 09-video/_bersama/potret_storyboard.py 09-video/P5-S04-teka-teki-pohon-kurma
```

Perintah itu juga membuat gambar besar per adegan di `.adegan/` untuk agent `pemeriksa-visual`. Butuh Google Chrome dan ffmpeg. Bisa di Mac dan Linux.

## Hal yang perlu diketahui

- **`naskah.md` pohon kurma, sepatu, dan tamu yang keliru ditulis oleh skripnya.** Ubah naskah di `sumber/*.py`. Perubahan langsung di `naskah.md` akan tertimpa.
- `naskah.md` Air Zamzam ditulis tangan dan dibaca oleh skripnya.
- Skrip saling memakai potongan: `sepatu.py` dan `tamu.py` membaca `kurma.py`, dan semuanya membaca `_bersama/`. Setelah mengubah `_bersama/`, buat ulang semua storyboard dan periksa hasilnya.
- `_bersama/tokoh.py` berisi gambar tokoh, `_bersama/hewan.py` gambar hewan, `_bersama/board2.py` dan `board3.py` palet, bentuk dasar, dan tata halaman.
