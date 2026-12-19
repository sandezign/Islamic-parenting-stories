---
id: GOV-000
title: Step 1 Handover Validation & Step 2 Architecture Proposal
type: governance
status: proposal
version: 0.1.0
created: 2026-12-19
updated: 2026-12-19
owner: founder
tags:
  - governance
  - architecture
  - step-2
related:
  - FND-001
  - FND-002
  - FND-003
  - FND-004
  - BRD-001
  - BRD-002
evidence_status: recommendation
---

# Validasi Handover Step 1 & Usulan Arsitektur Step 2

> **Status: usulan untuk ditinjau founder.** Belum ada folder repository yang dibuat, dan belum ada berkas Fase 1–5 yang dipindah atau diubah. Scaffolding penuh dikerjakan setelah usulan ini Anda setujui.
>
> Dasar struktur: gambar struktur folder yang Anda kirim pada 19 Desember 2026. Bagian setelah `04-content-strategy/` terpotong di gambar, jadi lanjutannya adalah **usulan saya** dan diberi tanda **[USULAN]**.

---

## Bagian 1 — Validasi Handover Step 1

### 1.1 Dokumen Step 1 yang tersedia

| Dokumen handover | Path di handover | Tersedia? | Yang dilakukan |
|---|---|---|---|
| FND-001 Vision, Mission & Goals | `01-foundation/FND-001-vision-mission-goals.md` | Tidak | Disusun ulang, dibagi ke `vision-mission.md` (FND-001) dan `success-metrics.md` (FND-004) |
| FND-002 Audience & Parent Personas | `01-foundation/FND-002-audience-parent-personas.md` | Tidak | Disusun ulang sebagai `audience-personas.md` (FND-002) |
| FND-003 Brand Positioning | `01-foundation/FND-003-brand-positioning.md` | Tidak | Disusun ulang sebagai `brand-positioning.md` (FND-003) |
| BRD-001 Personality & Tone of Voice | `02-brand-system/BRD-001-personality-tone-of-voice.md` | Tidak | Disusun ulang, dibagi ke `brand-personality.md` (BRD-001) dan `tone-of-voice.md` (BRD-002) |
| Draf pilot "Ketika Api Menjadi Dingin" | Tidak disebut | Tidak | Tidak dipakai. Lima cerita kita menjadi pilot, sesuai jawaban Anda. |

Keenam berkas di `repo-draft/` diberi status `draft-reconstructed`. Isinya disusun dari handover dan dokumen Fase 1–5, **bukan salinan** dokumen asli yang pernah disetujui.

Dokumen kita yang tersedia dan dipakai sebagai sumber:

- `fase-1/fase-1-strategi-dan-katalog.md` (strategi, pilar, katalog 30 cerita, peta jalan, tinjauan mutu)
- `fase-2/fase-2-outline-5-cerita.md`
- `fase-3/fase-3-lima-cerita-lengkap.md` (digantikan versi final Fase 5)
- `fase-4/fase-4-naskah-reels.md` (digantikan versi final Fase 5)
- `fase-5/fase-5-cerita-dibacakan-final.md`
- `fase-5/fase-5-naskah-reels-final.md`
- `fase-5/fase-5-laporan-tinjauan-mutu.md`

### 1.2 Perbedaan antara handover dan data kita

Sesuai arahan Anda, **data kita dipakai, struktur handover diikuti.**

| # | Hal | Handover | Data kita | Penanganan |
|---|---|---|---|---|
| 1 | Nama pilar | P01 "Aku Mengenal dan Mencintai Allah", dst. | P1 "Iman & Cinta kepada Allah", dst. | Pakai nama kita. Nama "Aku…" diusulkan sebagai subjudul untuk anak (Bagian 4.1). |
| 2 | Format ID cerita | P01-S01 | P1-S01 | Pakai P1-S01 (Bagian 4.1). |
| 3 | Cerita pilot | Ibrahim, "Ketika Api Menjadi Dingin", sebagai P01-S01 | Lima cerita prioritas. Kisah Ibrahim adalah P5-S01, dijadwalkan minggu 26. | Lima cerita kita jadi pilot. |
| 4 | Nama brand | Belum diputuskan | *Kisah Benar, Hati Bersinar* disetujui sebagai nama seri di Fase 1 | Tetap nama seri untuk Kategori A dan B. Nama brand tetap terbuka (FND-003 bagian 10). |
| 5 | Platform | Instagram dan YouTube Shorts | Instagram Reels saja | YouTube Shorts dicatat sebagai keputusan baru dari handover. Penyesuaian formatnya belum dibahas. |
| 6 | Kategori C (fiksi) | Diizinkan | Belum ada di katalog | Dicatat sebagai celah. Nama "Kisah Benar" tidak cocok untuk fiksi. |
| 7 | Kategori B | "Hadis sahih" | P5-S02 memakai Tirmidzi (hasan sahih). P6-S02 memakai detail dari Abu Dawud. | Keputusan terbuka OD-14. |
| 8 | Kebijakan visual | Tidak menampilkan nabi | Tidak menampilkan nabi, malaikat, sahabat, dan tokoh riwayat, termasuk tangan dan siluet | Pakai versi kita yang lebih ketat. |
| 9 | Keputusan yang tidak ada di handover | — | Terjemahan Kemenag, fikih Syafi'i dan Muhammadiyah, audio tanpa alat musik, penomoran hadis sunnah.com | Masuk decision log (Bagian 6). |
| 10 | Tinjauan keaslian | Butuh verifikasi editorial sebelum terbit | Fase 5 meninjau lima cerita, tetapi dikerjakan AI dengan membaca sumber daring, bukan ulama | Status cerita: `editorial-reviewed`, belum `approved`. Proses tinjauan ulama tetap OD-04. |
| 11 | Ringkasan katalog | — | Laporan Fase 5 mencatat dua kalimat penilaian di katalog Fase 1 (P2-S02 "disembunyikan", P6-S01 "menegur dengan lembut") | Diperbaiki saat katalog dipindah ke `story-catalog.md`, dengan catatan di changelog. |
| 12 | Kemungkinan dua versi Fase 4 | — | Catatan kerja menyebut sesi di project lama juga mulai menyusun Fase 4 | Hanya versi di channel ini yang dipetakan. |

---

## Bagian 2 — Struktur Repository yang Diusulkan

Nama folder akar `islamic-parenting-storytelling/` adalah nama kerja, bukan nama brand (DEC-006). Lokasi repository diputuskan nanti. Untuk sekarang lokal.

Bagian bertanda **[USULAN]** tidak ada di gambar Anda.

```
islamic-parenting-storytelling/
├── README.md
├── AGENTS.md
├── PROJECT_INSTRUCTIONS.md
│
├── 00-project-governance/
│   ├── roadmap.md
│   ├── decision-log.md
│   ├── changelog.md
│   ├── document-registry.md          [USULAN] daftar semua dokumen, ID, status, versi
│   ├── open-decisions.md             [USULAN] keputusan terbuka OD-01 dst.
│   └── standards/                    [USULAN]
│       ├── metadata-schema.md
│       ├── naming-conventions.md
│       ├── versioning.md
│       ├── content-lifecycle.md
│       └── repository-maintenance.md
│
├── 01-foundation/
│   ├── vision-mission.md             FND-001
│   ├── audience-personas.md          FND-002
│   ├── brand-positioning.md          FND-003
│   └── success-metrics.md            FND-004
│
├── 02-brand-system/
│   ├── brand-personality.md          BRD-001
│   ├── tone-of-voice.md              BRD-002
│   ├── visual-identity.md            BRD-003 (menunggu OD-02, isinya placeholder)
│   └── illustration-guidelines.md    BRD-004
│
├── 03-islamic-editorial/
│   ├── source-policy.md              EDT-001
│   ├── authenticity-checklist.md     EDT-002
│   ├── narrative-boundaries.md       EDT-003
│   └── child-safety-guidelines.md    EDT-004
│
├── 04-content-strategy/
│   ├── content-pillars.md            CST-001
│   ├── story-catalog.md              CST-002
│   ├── storytelling-framework.md     CST-003
│   └── editorial-calendar.md         CST-004
│
├── 05-production/                    [USULAN]
│   ├── production-workflow.md        PRD-001  alur source-first (DEC-005)
│   ├── short-video-guidelines.md     PRD-002  format Reels dan Shorts, teks layar, subtitle
│   ├── audio-guidelines.md           PRD-003  narasi, nasyid vokal, suara alam
│   └── publishing-checklist.md       PRD-004  cek sebelum unggah
│
├── 06-stories/                       [USULAN] satu folder per cerita
│   ├── P5-S04-teka-teki-pohon-kurma/
│   │   ├── story-card.md             ringkasan, metadata, status, sumber
│   │   ├── research.md               fakta riwayat, batas adaptasi, sumber yang dibaca
│   │   ├── outline.md                alur A–G
│   │   ├── read-aloud.md             cerita dibacakan, pertanyaan, aktivitas, kalimat kunci
│   │   ├── short-video.md            ringkasan Format B, storyboard, narasi, caption
│   │   └── qa-review.md              checklist dan temuan tinjauan
│   ├── P4-S02-sepatu-penuh-air/
│   ├── P6-S01-sebutlah-nama-allah/
│   ├── P2-S02-tumpukan-gandum/
│   └── P1-S01-air-di-lembah-kering/
│
├── 07-templates/                     [USULAN]
│
├── 08-research/                      [USULAN]
│   ├── audience/                     riset persona (OD-05)
│   ├── competitors/                  audit pesaing (OD-11)
│   └── sources/
│       └── source-index.md           daftar sumber yang pernah dibaca, per cerita
│
└── 99-archive/                       [USULAN]
    └── phase-docs/                   salinan utuh fase-1 sampai fase-5, tidak diubah
```

**Pilihan untuk storyboard.** Di naskah kita, storyboard dan narasi video ada dalam satu tabel. Karena itu saya usulkan satu berkas `short-video.md`. Bila Anda ingin storyboard terpisah, `short-video.md` bisa dipecah menjadi `short-video-script.md` dan `storyboard.md`.

**Pertanyaan, aktivitas, dan kalimat kunci** tetap berada di `read-aloud.md`, karena di naskah kita semuanya bagian dari cerita dibacakan. Caption video berada di `short-video.md`.

---

## Bagian 3 — Konvensi ID dan Nama Berkas

### 3.1 Rekomendasi

**Nama berkas mengikuti gambar Anda. ID tetap ada di frontmatter.** **[REKOMENDASI]**

- Nama berkas: deskriptif, huruf kecil, kebab-case, tanpa prefiks ID. Contoh: `vision-mission.md`.
- ID dokumen: di frontmatter (`id: FND-001`) dan di judul pertama (`# FND-001 — Vision, Mission & Goals`).
- `document-registry.md` memetakan setiap ID ke path-nya.

Alasan:

1. Sesuai struktur yang Anda pilih dan mudah dibaca.
2. ID tetap stabil walau berkas diganti nama atau dipindah, sesuai aturan handover "preserve stable document IDs".
3. AI dan manusia bisa mencari berdasarkan ID (`grep "id: FND-001"`) atau berdasarkan nama.

Alternatif bila Anda lebih suka ID terlihat di nama berkas: `FND-001-vision-mission.md`. Ini memudahkan pengurutan, tetapi nama berkas jadi lebih panjang dan berbeda dari gambar Anda.

### 3.2 Prefiks ID

| Prefiks | Arti | Folder |
|---|---|---|
| GOV- | Tata kelola proyek | 00-project-governance |
| FND- | Fondasi | 01-foundation |
| BRD- | Sistem brand | 02-brand-system |
| EDT- | Editorial Islami | 03-islamic-editorial |
| CST- | Strategi konten | 04-content-strategy |
| PRD- | Produksi | 05-production |
| P#-S## | Cerita (ID katalog) | 06-stories |
| TPL- | Template | 07-templates |
| RSC- | Riset | 08-research |
| DEC- | Keputusan | di dalam decision-log.md |
| OD- | Keputusan terbuka | di dalam open-decisions.md |

### 3.3 Pemetaan handover → berkas

| ID | Berkas | Asal isi | Status sekarang |
|---|---|---|---|
| GOV-001 | `00-project-governance/roadmap.md` | Langkah Step 1–2 handover, prioritas 12 bulan FND-001 | belum dibuat |
| GOV-002 | `00-project-governance/decision-log.md` | Handover DEC-001–006, keputusan Fase 1–5, keputusan 19 Des | draf ada di Bagian 6 dokumen ini |
| GOV-003 | `00-project-governance/changelog.md` | — | belum dibuat |
| GOV-004 | `00-project-governance/document-registry.md` | — | draf ada di Bagian 5 dokumen ini |
| GOV-005 | `00-project-governance/open-decisions.md` | Handover bagian 9, temuan baru | daftar ada di Bagian 8 dokumen ini |
| FND-001 | `01-foundation/vision-mission.md` | Handover FND-001 (tanpa metrik) | draf rekonstruksi ada |
| FND-002 | `01-foundation/audience-personas.md` | Handover FND-002 | draf rekonstruksi ada |
| FND-003 | `01-foundation/brand-positioning.md` | Handover FND-003 | draf rekonstruksi ada |
| FND-004 | `01-foundation/success-metrics.md` | Handover FND-001 (North Star, indikator) | draf rekonstruksi ada |
| BRD-001 | `02-brand-system/brand-personality.md` | Handover BRD-001 (kepribadian) | draf rekonstruksi ada |
| BRD-002 | `02-brand-system/tone-of-voice.md` | Handover BRD-001 (suara dan gaya) | draf rekonstruksi ada |

Catatan: handover menyebut "empat dokumen Step 1". Di struktur Anda, keempatnya menjadi enam berkas. Ini mengubah susunan, **bukan** makna strateginya.

---

## Bagian 4 — Pemetaan Data yang Ada

### 4.1 Pilar dan ID cerita

**Rekomendasi:** pertahankan ID pilar P1–P6 dan ID cerita P1-S01 dari Fase 1. Alasannya, ID ini sudah dipakai di semua dokumen Fase 1–5, dan dengan enam pilar tidak perlu nol di depan. Nama pilar versi handover dipakai sebagai **subjudul untuk anak** di materi yang dilihat anak.

| ID | Nama pilar (Fase 1) | Subjudul untuk anak (dari handover) | ID handover |
|---|---|---|---|
| P1 | Iman & Cinta kepada Allah | Aku Mengenal dan Mencintai Allah | P01 |
| P2 | Jujur & Amanah | Aku Anak Jujur dan Amanah | P02 |
| P3 | Sabar & Kelola Emosi | Aku Belajar Sabar dan Mengelola Perasaan | P03 |
| P4 | Kasih Sayang & Hubungan | Aku Sayang dan Peduli Sesama | P04 |
| P5 | Berani & Semangat Belajar | Aku Berani Belajar dan Berusaha | P05 |
| P6 | Ibadah & Adab Harian | Kebiasaan Baikku Setiap Hari | P06 |

Keenam pilar cocok satu per satu. Kisah Ibrahim di handover masuk P01 (iman), sedangkan di katalog kita masuk P5 (berani membela kebenaran). Katalog kita yang dipakai.

### 4.2 Kategori konten untuk katalog 30 cerita

| Kategori | Cerita | Jumlah |
|---|---|---|
| A — Kisah Qur'ani | P1-S03, P1-S04, P1-S05, P2-S04, P3-S02, P3-S05, P5-S01, P6-S04 | 8 |
| A + B (gabungan) | P1-S02, P5-S05 | 2 |
| B — Hadis sahih | P1-S01, P2-S01, P2-S02, P2-S03, P2-S05, P3-S01, P3-S03, P3-S04, P4-S01, P4-S02, P4-S03, P4-S04, P4-S05, P5-S03, P5-S04, P6-S01, P6-S02*, P6-S03, P6-S05 | 19 |
| B? (menunggu OD-14) | P5-S02 (Tirmidzi, hasan sahih) | 1 |
| C — Fiksi sehari-hari | belum ada | 0 |

\* P6-S02: inti kisah dari Bukhari dan Muslim. Detail mimpi dari Abu Dawud diberi label terpisah.

Kelima cerita pilot semuanya Kategori B.

### 4.3 Dokumen Fase 1–5 → struktur baru

Aturan umum: **berkas asli disalin utuh ke `99-archive/phase-docs/` tanpa diubah.** Isi yang dipakai disalin ke berkas baru, dengan `derived_from` di frontmatter yang menunjuk ke bagian asalnya.

| Sumber | Bagian | Tujuan |
|---|---|---|
| Fase 1 | Kesepakatan dasar (Kemenag, penomoran hadis, fikih) | `03-islamic-editorial/source-policy.md`, `decision-log.md` |
| Fase 1 | Usulan nama seri | `decision-log.md`, `01-foundation/brand-positioning.md` |
| Fase 1 | A1 kebutuhan audiens | `01-foundation/audience-personas.md` |
| Fase 1 | A2 filosofi, A5 tujuan | `01-foundation/vision-mission.md` |
| Fase 1 | A3 pendekatan, A6 interaksi | `04-content-strategy/storytelling-framework.md` |
| Fase 1 | A4 standar verifikasi | `source-policy.md`, `narrative-boundaries.md` |
| Fase 1 | A7 prinsip visual | `02-brand-system/illustration-guidelines.md` |
| Fase 1 | B enam pilar | `04-content-strategy/content-pillars.md` |
| Fase 1 | C katalog 30 cerita, F1 skor, F2 celah sumber, F4 kisah dikeluarkan, F6 keberagaman, F7 cadangan | `04-content-strategy/story-catalog.md` |
| Fase 1 | D lima prioritas | `story-catalog.md`, `decision-log.md` |
| Fase 1 | E peta jalan 30 minggu dan ritme | `04-content-strategy/editorial-calendar.md` |
| Fase 1 | F3 topik sensitif | `03-islamic-editorial/child-safety-guidelines.md`, `story-card.md` tiap cerita |
| Fase 1 | F5 miskonsepsi sejarah | `narrative-boundaries.md` |
| Fase 2 | Cara membaca, penanda 📜/💬, alur A–G | `storytelling-framework.md` |
| Fase 2 | Per cerita: fakta riwayat, batas adaptasi | `06-stories/<cerita>/research.md` |
| Fase 2 | Per cerita: alur A–G | `06-stories/<cerita>/outline.md` |
| Fase 2 | Ringkasan verifikasi | `08-research/sources/source-index.md` |
| Fase 3 | Lima cerita | Hanya arsip (digantikan Fase 5) |
| Fase 4 | Pedoman produksi visual | `illustration-guidelines.md` |
| Fase 4 | Pedoman teks layar, subtitle, penanda seri | `05-production/short-video-guidelines.md` |
| Fase 4 | Pedoman audio | `05-production/audio-guidelines.md` |
| Fase 4 | Daftar cek sebelum mengunggah | `05-production/publishing-checklist.md` |
| Fase 4 | Lima naskah Reels | Hanya arsip (digantikan Fase 5) |
| Fase 5 | Cerita dibacakan final, per cerita | `06-stories/<cerita>/read-aloud.md` |
| Fase 5 | Naskah Reels final, per cerita | `06-stories/<cerita>/short-video.md` |
| Fase 5 | Laporan: checklist per cerita, temuan | `06-stories/<cerita>/qa-review.md` |
| Fase 5 | Laporan: format checklist | `03-islamic-editorial/authenticity-checklist.md` |
| Fase 5 | Laporan: sumber yang dibaca | `source-index.md` |
| Step 1 (draf baru) | Enam berkas | `01-foundation/`, `02-brand-system/` |

### 4.4 Folder lima cerita pilot

| Folder | Cerita | Status lifecycle yang diusulkan |
|---|---|---|
| `P5-S04-teka-teki-pohon-kurma` | Teka-teki Pohon yang Mirip Muslim | `editorial-reviewed` |
| `P4-S02-sepatu-penuh-air` | Sepatu Penuh Air untuk Anjing yang Haus | `editorial-reviewed` |
| `P6-S01-sebutlah-nama-allah` | "Nak, Sebutlah Nama Allah" | `editorial-reviewed` |
| `P2-S02-tumpukan-gandum` | Rahasia di Bawah Tumpukan Gandum | `editorial-reviewed` |
| `P1-S01-air-di-lembah-kering` | Air yang Memancar di Lembah Kering | `editorial-reviewed` |

Status `editorial-reviewed` berarti tinjauan mutu Fase 5 sudah selesai. Status ini belum berarti disetujui untuk terbit, karena persetujuan founder dan proses tinjauan ulama (OD-04) belum ada.

---

## Bagian 5 — Registri Dokumen (draf)

Akan menjadi `00-project-governance/document-registry.md`.

| ID | Judul | Path | Status | Versi |
|---|---|---|---|---|
| FND-001 | Vision, Mission & Goals | 01-foundation/vision-mission.md | draft-reconstructed | 0.1.0 |
| FND-002 | Audience & Parent Personas | 01-foundation/audience-personas.md | draft-reconstructed | 0.1.0 |
| FND-003 | Brand Positioning & Differentiation | 01-foundation/brand-positioning.md | draft-reconstructed | 0.1.0 |
| FND-004 | Success Metrics | 01-foundation/success-metrics.md | draft-reconstructed | 0.1.0 |
| BRD-001 | Brand Personality | 02-brand-system/brand-personality.md | draft-reconstructed | 0.1.0 |
| BRD-002 | Tone of Voice | 02-brand-system/tone-of-voice.md | draft-reconstructed | 0.1.0 |
| BRD-003 | Visual Identity | 02-brand-system/visual-identity.md | placeholder (OD-02) | — |
| BRD-004 | Illustration Guidelines | 02-brand-system/illustration-guidelines.md | akan dibuat dari Fase 1 A7 dan Fase 4/5 | — |
| EDT-001 – EDT-004 | Editorial Islami | 03-islamic-editorial/ | akan dibuat | — |
| CST-001 – CST-004 | Strategi konten | 04-content-strategy/ | akan dibuat | — |
| PRD-001 – PRD-004 | Produksi | 05-production/ | akan dibuat | — |
| P5-S04, P4-S02, P6-S01, P2-S02, P1-S01 | Lima cerita pilot | 06-stories/ | editorial-reviewed | 0.2.0 |

---

## Bagian 6 — Decision Log (draf)

Akan menjadi `00-project-governance/decision-log.md`. Setiap entri: ID, tanggal, keputusan, sumber, status.

| ID | Keputusan | Sumber | Status |
|---|---|---|---|
| DEC-001 | Prioritas 12 bulan: dampak pendidikan, audiens, kepercayaan, produksi konsisten, keterlibatan. Monetisasi bukan tujuan utama. | Handover | Keputusan founder |
| DEC-002 | Audiens utama orang tua muslim dengan anak 6–8 tahun. Pengguna akhir anak 6–8 tahun. | Handover | Keputusan founder |
| DEC-003 | Tiga kategori konten: A Qur'ani, B hadis sahih, C fiksi sehari-hari berlabel. | Handover | Keputusan founder |
| DEC-004 | Nada: hangat, ceria, reflektif, khidmat bila sesuai. | Handover | Keputusan founder |
| DEC-005 | Distribusi awal Instagram dan YouTube Shorts. Sumber utama cerita dibacakan. Alur source-first. | Handover | Keputusan founder |
| DEC-006 | "Islamic Parenting Storytelling" hanya judul kerja. Nama brand, logo, tagline butuh persetujuan terpisah. | Handover | Keputusan founder |
| DEC-007 | Terjemahan Al-Qur'an mengikuti Kemenag RI. | Fase 1, kesepakatan dasar | Keputusan pengguna |
| DEC-008 | Rujukan fikih mazhab Syafi'i dan Majelis Tarjih Muhammadiyah. Bila berbeda, keduanya disebutkan. | Fase 1, kesepakatan dasar | Keputusan pengguna |
| DEC-009 | Nama seri *Kisah Benar, Hati Bersinar*. | Fase 1, usulan nama seri | Keputusan pengguna |
| DEC-010 | Lima cerita prioritas: P5-S04, P4-S02, P6-S01, P2-S02, P1-S01. | Fase 1, Bagian D | Keputusan pengguna |
| DEC-011 | Audio latar nasyid vokal tanpa alat musik, atau suara alam. | Fase 2 | Keputusan pengguna |
| DEC-012 | Visual tidak menampilkan nabi, malaikat, sahabat, dan tokoh riwayat, termasuk tangan dan siluet. | Fase 1 A7, Fase 4 | Keputusan pengguna (Fase 4 disetujui) |
| DEC-013 | Penanda 📜 fakta riwayat dan 💬 narasi penjelas di semua naskah. Tidak ada dialog karangan. | Fase 2–3 | Keputusan pengguna (Fase 2–3 disetujui) |
| DEC-014 | Penomoran hadis mengikuti sunnah.com (Bukhari: Fath al-Bari, Muslim: Fu'ad Abdul Baqi). | Fase 1 A4 | Standar editorial dari Fase 1 |
| DEC-015 | Dokumen Step 1 disusun ulang dari dokumen yang ada. | Pesan Anda, 19 Des 2026 | Keputusan pengguna |
| DEC-016 | Lima cerita kita menjadi pilot, menggantikan pilot Ibrahim di handover. | Pesan Anda, 19 Des 2026 | Keputusan pengguna |
| DEC-017 | Data kita dipakai. Handover hanya diikuti strukturnya. | Pesan Anda, 19 Des 2026 | Keputusan pengguna |
| DEC-018 | Repository disimpan lokal dulu. Lokasi akhir diputuskan nanti. | Pesan Anda, 19 Des 2026 | Keputusan pengguna |
| DEC-019 | Struktur folder mengikuti gambar referensi Anda. | Pesan Anda, 19 Des 2026 | Keputusan pengguna |

Catatan: DEC-007 sampai DEC-013 diambil dari dokumen Fase 1–5 dan catatan kerja. Teks persetujuan asli Anda untuk Fase 1–4 ada di project lama dan tidak saya baca ulang di tugas ini.

---

## Bagian 7 — Standar

### 7.1 Skema metadata

Wajib untuk semua dokumen:

```yaml
id: FND-001                 # stabil, tidak pernah dipakai ulang
title: Vision, Mission & Goals
type: foundation            # governance | foundation | brand-system | editorial | content-strategy | production | story | template | research
status: draft               # lihat 7.4
version: 0.1.0
created: 2026-12-19
updated: 2026-12-19
owner: founder
tags: []
related: []                 # ID dokumen lain
derived_from: []            # sumber isi, termasuk dokumen arsip
evidence_status: reconstructed  # strategy-decision | reconstructed | hypothesis | verified-source | editorial-judgement | recommendation
```

Tambahan untuk berkas cerita (`story-card.md`):

```yaml
story_id: P5-S04
pillar: P5
category: B                 # A | B | C
verification: VS            # VQ | VS | VO | PV | FICTION
primary_sources:
  - "HR. Bukhari no. 61"
  - "HR. Muslim no. 2811"
lifecycle: editorial-reviewed
editorial_review:
  date: 2026-12-19
  by: "AI (Fase 5)"
scholar_review:
  status: not-started       # menunggu OD-04
  reviewer: null
  date: null
age_range: "6-8"
sensitivity: low            # low | medium | high
```

### 7.2 Konvensi penamaan

- Huruf kecil, kebab-case, ekstensi `.md`, tanpa spasi dan tanpa diakritik.
- Folder bernomor dua digit (`00-` sampai `08-`, arsip `99-`).
- Folder cerita: `{story-id}-{slug}`, contoh `P5-S04-teka-teki-pohon-kurma`. Slug 2–5 kata.
- Berkas di dalam folder cerita memakai nama tetap: `story-card.md`, `research.md`, `outline.md`, `read-aloud.md`, `short-video.md`, `qa-review.md`.
- Aset produksi (bila nanti disimpan): `{story-id}-{jenis}-v{n}.{ext}`, contoh `P5-S04-cover-v1.png`.
- Tanggal: format ISO `YYYY-MM-DD`.

### 7.3 Versioning

Semantic versioning `MAJOR.MINOR.PATCH`:

- **MAJOR:** perubahan makna strategi atau perubahan isi riwayat. Butuh persetujuan founder.
- **MINOR:** bagian baru atau perubahan isi yang tidak mengubah strategi.
- **PATCH:** salah ketik, format, tautan.
- `0.x` = draf. `1.0.0` = pertama kali disetujui founder.
- Untuk cerita: Fase 3/4 = 0.1.0, versi final Fase 5 = 0.2.0, disetujui untuk terbit = 1.0.0. Versi yang sudah terbit tidak ditimpa. Perubahan setelah terbit mendapat versi baru dan dicatat di changelog.
- Setiap perubahan MAJOR dicatat di decision log. Setiap rilis versi dicatat di changelog.

### 7.4 Status dan lifecycle

**Dokumen:** `draft` → `draft-reconstructed` (khusus Step 1) → `in-review` → `approved-for-baseline` → `superseded` → `archived`

**Cerita:**

| Status | Arti | Gerbang ke status berikutnya |
|---|---|---|
| `idea` | Ada di katalog | Sumber ditemukan |
| `researching` | Sumber sedang dibaca | Fakta riwayat dan batas adaptasi tertulis |
| `sources-verified` | Sumber terbaca dan dicatat | Outline ditulis |
| `outline` | Alur A–G | Founder setuju |
| `draft` | Cerita dibacakan dan naskah video ditulis | Tinjauan editorial |
| `editorial-reviewed` | Lolos checklist keaslian dan keselamatan anak | Tinjauan ulama (sesuai OD-04) |
| `scholar-reviewed` | Diperiksa peninjau agama | Founder setuju |
| `approved` | Disetujui untuk produksi dan terbit | Produksi |
| `in-production` | Rekaman, ilustrasi, penyuntingan | Cek sebelum unggah |
| `published` | Sudah terbit | — |
| `needs-revision` | Ada temuan setelah terbit | Kembali ke `draft` |
| `retired` | Ditarik | — |

Cerita Kategori C melewati alur yang sama, tetapi `research.md` diganti catatan nilai dan konteks, dan wajib diberi label fiksi.

---

## Bagian 8 — Keputusan Terbuka

| ID | Keputusan | Asal |
|---|---|---|
| OD-01 | Nama brand publik | Handover |
| OD-02 | Logo dan identitas visual | Handover |
| OD-03 | Target KPI angka | Handover |
| OD-04 | Proses tinjauan ulama dan penanggung jawabnya | Handover |
| OD-05 | Validasi audiens dan riset persona | Handover |
| OD-06 | Format distribusi cerita dibacakan | Handover |
| OD-07 | Ritme terbit rinci | Handover |
| OD-08 | Peluang monetisasi jangka panjang | Handover |
| OD-09 | Apakah pendidik dilayani khusus | Baru (FND-002) |
| OD-10 | Nama dan label seri untuk cerita Kategori C | Baru (FND-003) |
| OD-11 | Audit pesaing sebelum klaim pembeda dipakai | Baru (FND-003) |
| OD-12 | Persetujuan North Star Metric dan cara ukurnya | Baru (FND-004) |
| OD-13 | Pemakaian gelar *'alaihissalām* dan *raḍiyallāhu 'anhu* | Baru (BRD-002) |
| OD-14 | Apakah Kategori B menerima hadis hasan sahih (P5-S02) dan detail Abu Dawud (P6-S02) | Baru (validasi) |
| OD-15 | Penyesuaian format untuk YouTube Shorts | Baru (validasi) |
| OD-16 | Lokasi akhir repository: lokal, GitHub, atau Google Drive | Pesan Anda, 19 Des 2026 |

---

## Bagian 9 — Isi Berkas Akar

### README.md

- Apa proyek ini, dalam 3–4 kalimat. Nama kerja, bukan nama brand.
- Status sekarang: Step 1 draf rekonstruksi, lima cerita pilot `editorial-reviewed`.
- Peta folder dengan satu kalimat per folder.
- Cara mulai: baca `PROJECT_INSTRUCTIONS.md`, lalu `document-registry.md`.
- Tautan ke `open-decisions.md` dan `decision-log.md`.

### PROJECT_INSTRUCTIONS.md

Aturan proyek untuk manusia dan AI. Satu-satunya tempat aturan inti ditulis.

- Konteks proyek dan peran.
- Kebijakan keaslian Islam (ringkas, tautan ke `source-policy.md`).
- Prinsip keselamatan anak (ringkas, tautan ke `child-safety-guidelines.md`).
- Alur produksi source-first dan gerbang persetujuan.
- Yang butuh persetujuan founder: nama brand, logo, perubahan makna strategi, persetujuan terbit.
- Cara membedakan fakta, asumsi, rekomendasi, dan keputusan terbuka.

### AGENTS.md

Prosedur kerja untuk asisten AI. Merujuk ke `PROJECT_INSTRUCTIONS.md` dan tidak mengulang isinya.

- Urutan baca: PROJECT_INSTRUCTIONS → document-registry → decision-log → open-decisions → dokumen yang relevan.
- Aturan keras: tidak mengarang riwayat, tidak mengubah `99-archive/`, tidak mengubah dokumen `approved-for-baseline` tanpa persetujuan, tidak menyebut sesuatu disetujui atau ditinjau bila belum.
- Saat mengubah berkas: perbarui `version`, `updated`, registri, dan changelog.
- Saat menemukan pertentangan: catat di `open-decisions.md`, jangan memilih sendiri.
- Tempat menulis hasil kerja baru dan cara memberi nama.

---

## Bagian 10 — Template

Akan berada di `07-templates/`. **[USULAN]**

| ID | Template | Dipakai untuk |
|---|---|---|
| TPL-001 | `document-template.md` | Dokumen strategi dan standar baru |
| TPL-002 | `decision-record-template.md` | Entri decision log |
| TPL-003 | `story-card-template.md` | Kartu cerita dan metadata |
| TPL-004 | `story-research-template.md` | Fakta riwayat, batas adaptasi, sumber |
| TPL-005 | `story-outline-template.md` | Alur A–G |
| TPL-006 | `read-aloud-template.md` | Cerita dibacakan dengan penanda 📜/💬 |
| TPL-007 | `short-video-template.md` | Ringkasan Format B, storyboard, caption |
| TPL-008 | `qa-review-template.md` | Checklist keaslian, usia, konsistensi |
| TPL-009 | `fiction-story-template.md` | Cerita Kategori C dengan label fiksi |
| TPL-010 | `changelog-entry-template.md` | Entri changelog |

---

## Bagian 11 — Pedoman Pemeliharaan Repository

**[USULAN]** Akan menjadi `standards/repository-maintenance.md`.

- Satu aturan, satu tempat. Dokumen lain merujuk, tidak menyalin.
- Berkas lama tidak dihapus. Ubah status ke `superseded` atau pindahkan ke `99-archive/`.
- Setiap minggu terbit: perbarui status cerita, registri, dan changelog.
- Setiap bulan: periksa tautan antar-dokumen, keputusan terbuka yang bisa ditutup, dan dokumen yang `updated`-nya lebih dari 3 bulan.
- Perubahan isi riwayat pada cerita yang sudah terbit wajib melalui `qa-review.md` baru dan dicatat sebagai ralat.

---

## Bagian 12 — Yang Perlu Anda Putuskan

1. **Setujui struktur folder,** termasuk lanjutan [USULAN] setelah `04-content-strategy/`.
2. **Konvensi nama berkas:** nama deskriptif seperti gambar dengan ID di frontmatter (rekomendasi), atau prefiks ID di nama berkas.
3. **Pembagian empat dokumen handover menjadi enam berkas** (FND-004 dan BRD-002 sebagai ID baru).
4. **Rekomendasi nama seri:** *Kisah Benar, Hati Bersinar* tetap untuk Kategori A dan B, tidak dipakai untuk fiksi, dan nama brand tetap terbuka.
5. **ID dan pilar:** tetap P1-S01 dengan nama pilar Fase 1, dan nama "Aku…" sebagai subjudul untuk anak.
6. **Storyboard:** satu berkas `short-video.md` atau dipisah.

Setelah disetujui, langkah berikutnya:

1. Membuat folder `islamic-parenting-storytelling/` secara lokal di folder project.
2. Menyalin fase-1 sampai fase-5 utuh ke `99-archive/phase-docs/` (berkas asli tetap di tempatnya).
3. Memindahkan enam draf Step 1 dari `repo-draft/`.
4. Membuat berkas akar, governance, standar, template, dan lima folder cerita pilot dari versi final Fase 5.
5. Membuat `document-registry.md` dan `changelog.md` versi pertama.
