---
id: GOV-003
title: Changelog
type: governance
status: active
version: 0.6.2
created: 2026-12-20
updated: 2026-12-25
owner: founder
tags:
  - governance
  - changelog
related:
  - GOV-002
  - GOV-004
derived_from: []
evidence_status: strategy-decision
---

# GOV-003 — Changelog

Catatan perubahan berkas, terbaru di atas. Format entri: `07-templates/changelog-entry-template.md`.

## 2026-12-25 (keputusan P1-S04)

### Keputusan
- DEC-024: ruang lingkup naskah anak P1-S04 (QS. 31:12–13, 16, 17, 18–19; ayat 14 sebagai pesan Allah, ayat 15 di catatan orang tua), judul "Nasihat Luqman", dan Luqman sebagai tokoh riwayat menurut DEC-012. Pesan founder.

### Diubah
- `outline.md` (P1-S04-OL) 0.1.0 → 0.2.0: keputusan DEC-024 dimasukkan, status `outline`.
- `story-card.md` (P1-S04) 0.1.1 → 0.1.2: judul menjadi "Nasihat Luqman", lifecycle `outline`. `research.md` (P1-S04-RS) 0.1.0 → 0.1.1: status `sources-verified`.
- `decision-log.md` (GOV-002) 0.4.0 → 0.5.0, `document-registry.md` (GOV-004) 0.3.1 → 0.3.2, `changelog.md` (GOV-003) 0.6.1 → 0.6.2.

### Status cerita
- P1-S04: researching → sources-verified → outline. Gerbang `sources-verified`: teks terbaca kata per kata (VO). Gerbang `outline`: persetujuan founder (DEC-024).
- Catatan: nama folder tetap `P1-S04-nasihat-ayah-yang-bijak`; mengikuti `naming-conventions.md`, folder tidak dipindah karena ID dan jalur sudah tercatat. Penggantian slug diajukan bila founder menghendaki.
- Syarat sebelum `read-aloud.md`: cek manusia atas QS. 31:12 dan 16 di `quran.kemenag.go.id` (DEC-023).

## 2026-12-25 (outline P1-S04)

### Ditambahkan
- `06-stories/P1-S04-nasihat-ayah-yang-bijak/outline.md` (P1-S04-OL) 0.1.0: draf outline alur A–G. Tahap C dan E sengaja kosong karena ayat 12–19 tidak memuat peristiwa. Menunggu keputusan founder (ruang lingkup ayat, judul, ayat 14–15) dan cek manusia atas QS. 31:12 dan 16.

### Diubah
- `story-card.md` (P1-S04) 0.1.0 → 0.1.1: baris `outline.md` di tabel berkas. `document-registry.md` (GOV-004) 0.3.0 → 0.3.1, `changelog.md` (GOV-003) 0.6.0 → 0.6.1.

### Status cerita
- P1-S04 tetap `researching`. Outline berstatus draf, belum disetujui founder.

## 2026-12-25 (P1-S04 masuk repository)

### Ditambahkan
- `06-stories/P1-S04-nasihat-ayah-yang-bijak/story-card.md` (P1-S04) 0.1.0 dan `research.md` (P1-S04-RS) 0.1.0: hasil riset `story-researcher` (uji 2026-12-22), dimasukkan atas permintaan founder. Terjemahan QS. Luqman 31:12–19 dari `equran.id`, berlabel VO (DEC-023). Fakta riwayat terisi; tafsir `equran.id` tanpa sumber berlabel PV. Belum ada outline atau naskah.

### Diubah
- `08-research/sources/source-index.md` (RSC-001) 0.1.0 → 0.2.0: bagian 4 baru untuk P1-S04, "Cara menambah entri" menjadi bagian 5. Kenaikan MINOR ini juga mencakup bagian 3 (pemetaan) dari sesi lain yang sebelumnya belum menaikkan versi.
- `document-registry.md` (GOV-004) 0.2.7 → 0.3.0: baris P1-S04, P1-S04-RS, dan versi RSC-001. `changelog.md` (GOV-003) 0.5.5 → 0.6.0.

### Status cerita
- P1-S04: idea → researching (riset 2026-12-22). Katalog menulis verifikasi VQ; hasil riset VO. Katalog tidak diubah.
- Syarat naik ke `sources-verified`: cek manusia atas ayat 12 dan 16 di `quran.kemenag.go.id`.

## 2026-12-22 (uji ulang jalur sukses)

### Diubah
- `.claude/agents/story-researcher.md`: Bash terbatas (curl GET, `mkdir -p`), bagian "Aturan keras" dikembalikan setelah hilang karena salah sunting, aturan tafsir tanpa sumber, `sensitivity`, `sources-verified` dengan VO, dan kolom `source-index.md`.
- `05-production/agent-workflow-proposal.md` (PRD-005) 0.4.0 → 0.5.0: hasil uji ulang. Jalur sukses tercapai lewat agen umum; kedelapan ayat cocok dengan API.
- `document-registry.md` (GOV-004) 0.2.6 → 0.2.7, `changelog.md` (GOV-003) 0.5.4 → 0.5.5.

### Status cerita
- Tidak ada perubahan. Folder P1-S04 belum dibuat di repo.

## 2026-12-21 (penggabungan dengan sesi lain)

### Diubah
- `document-registry.md` (GOV-004) 0.2.5 → 0.2.6: versi `quran-stories-mapping.md` di baris registry disamakan dengan berkasnya (0.1.0 → 0.1.1).
- `open-decisions.md` (GOV-005) 0.6.0 → 0.7.0: OD-27, ID RSC-002 dipakai dua dokumen. Tidak diperbaiki karena menyentuh dokumen sesi lain.
- `changelog.md` (GOV-003) 0.5.3 → 0.5.4.

### Catatan
- `08-research/sources/source-index.md` (RSC-001) berisi bagian 3 baru dari sesi lain tetapi versinya masih 0.1.0 dan `updated` 2026-12-20. Penambahan bagian seharusnya MINOR. Belum diubah, perlu keputusan penulisnya.

## 2026-12-21 (OD-26 dan uji jalur sukses)

### Keputusan
- DEC-023: `equran.id` boleh dipakai agen sebagai sumber bacaan terjemahan Kemenag dengan label VO, dengan cek manusia atas satu atau dua ayat di `quran.kemenag.go.id`. Menutup OD-26. Pesan founder.

### Diubah
- `decision-log.md` (GOV-002) 0.3.0 → 0.4.0: DEC-023.
- `open-decisions.md` (GOV-005) 0.5.0 → 0.6.0: OD-26 ditambahkan dan ditutup; OD-24 dipersempit ke hadis.
- `.claude/agents/story-researcher.md`: urutan sumber Qur'an (Kemenag, lalu equran.id berlabel VO), aturan cek manusia, dan larangan memakai terjemahan alquran.cloud dan quran.com sebagai kutipan.
- `05-production/agent-workflow-proposal.md` (PRD-005) 0.3.0 → 0.4.0: hasil uji jalur sukses. Tidak tercapai karena `WebFetch` agen tidak terjangkau proxy.
- `document-registry.md` (GOV-004) 0.2.4 → 0.2.5, `changelog.md` (GOV-003) 0.5.2 → 0.5.3.

### Status cerita
- Tidak ada perubahan. Folder P1-S04 belum dibuat di repo.

## 2026-12-21 (audit repo-keeper)

### Diubah
- `05-production/agent-workflow-proposal.md` (PRD-005) 0.2.1 → 0.3.0: bagian 4 merujuk ke GOV-005 dan tidak lagi menyalin teks OD-22 sampai OD-25; format daftar bagian 2.6 diperbaiki; hasil uji `repo-keeper` ditambahkan.
- `.claude/agents/repo-keeper.md`: bagian "Kasus khusus" (berkas `.claude/`, aturan versi, penamaan entri changelog, dokumen usulan, duplikasi).
- `document-registry.md` (GOV-004) 0.2.3 → 0.2.4, `changelog.md` (GOV-003) 0.5.1 → 0.5.2.
- Entri "hasil uji agen" di atas: butir "Susulan" dipecah ke format lama → baru.

### Status cerita
- Tidak ada perubahan.

## 2026-12-21 (hasil uji agen)

### Diubah
- `05-production/agent-workflow-proposal.md` (PRD-005) 0.2.0 → 0.2.1: butir tambahan di bagian 2.6. Catatan: menurut GOV-008 penambahan isi seharusnya MINOR; nomor 0.2.1 tidak ditulis ulang.
- `.claude/agents/story-researcher.md`: fakta riwayat dikosongkan bila semua PV, entri `source-index.md` sebagai bagian baru.
- `document-registry.md` (GOV-004) 0.2.2 → 0.2.3, `changelog.md` (GOV-003) 0.5.0 → 0.5.1.
- `05-production/agent-workflow-proposal.md` (PRD-005) 0.1.0 → 0.2.0: bagian 2.6 hasil uji pertama `story-researcher` (P1-S04) dan `editorial-qa` (P2-S02). `repo-keeper` belum diuji.
- `.claude/agents/story-researcher.md` dan `editorial-qa.md`: perbaikan dari uji (simbol ❓, rekomendasi `needs-revision`, pembuatan story-card, batas host, `evidence_status`).
- `open-decisions.md` (GOV-005) 0.4.0 → 0.5.0: OD-24 diperluas, OD-25 ditambahkan. `document-registry.md` (GOV-004) 0.2.1 → 0.2.2, `changelog.md` (GOV-003) 0.4.0 → 0.5.0.

### Status cerita
- Tidak ada perubahan. P2-S02 tetap `editorial-reviewed`. Uji menemukan masalah yang perlu diputuskan manusia, belum diverifikasi terhadap teks hadis.

## 2026-12-21 (usulan alur agen)

### Ditambahkan
- `05-production/agent-workflow-proposal.md` (PRD-005) 0.1.0: usulan alur kerja agen untuk produksi konten. Statusnya usulan, belum disetujui founder. `PRD-001` tidak diubah.
- `.claude/agents/story-researcher.md`, `editorial-qa.md`, `repo-keeper.md`: definisi tiga agen pertama untuk tahap 0–1, tahap 6, dan administrasi repository. Belum pernah dijalankan atau diuji.
- OD-22, OD-23, OD-24.

### Diubah
- `open-decisions.md` (GOV-005) 0.3.0 → 0.4.0, `document-registry.md` (GOV-004) 0.2.0 → 0.2.1, `changelog.md` (GOV-003) 0.3.0 → 0.4.0: baris dan entri baru.

## 2026-12-20 (katalog kurikulum tauhid)

### Ditambahkan
- `08-research/quran-stories-mapping.md` (RSC-002) 0.1.0 — daftar pemetaan 50 baris kisah Al-Qur'an ke pilar P1–P6, dengan usia, sensitivitas, cek tumpang tindih dengan CST-002, dan daftar kisah BPK/tunda. Hanya daftar, bukan outline atau naskah.

### Diubah
- `04-content-strategy/story-catalog.md` (CST-002) 0.1.0 → 0.2.0 — ditambahkan 29 kandidat kisah Qur'ani (P1-S06 dst.), Kategori A, status `idea`, atas permintaan founder. 30 cerita awal, lima prioritas, dan skor tidak diubah. Kisah BPK/Tunda belum diberi ID.

## 2026-12-20 (GitHub)

### Keputusan
- DEC-021: repository diunggah ke GitHub privat `sandezign/islamic-parenting-stories`. OD-16 ditutup.

## 2026-12-20

### Ditambahkan
- Struktur repository Step 2 dibuat sesuai DEC-020.
- `99-archive/phase-docs/`: salinan utuh tujuh berkas Fase 1–5, isinya sama persis dengan aslinya di folder project.
- `99-archive/step-2-proposal/STEP-2-PROPOSAL.md`: usulan arsitektur yang disetujui.
- Enam dokumen Step 1 dipindah dari draf: FND-001 sampai FND-004, BRD-001, BRD-002 (status `draft-reconstructed`).
- Dokumen governance, standar, editorial, strategi konten, produksi, template, dan riset versi 0.1.0.
- Lima folder cerita pilot di `06-stories/`, isinya dari outline Fase 2 dan naskah final Fase 5. Status `editorial-reviewed`, versi 0.2.0.

### Diubah saat dipindah
- `story-catalog.md` (CST-002): kolom Kategori ditambahkan. Ringkasan peristiwa P2-S02 diganti karena kata "disembunyikan" adalah penilaian, bukan bunyi riwayat. Alasan prioritas P6-S01 diberi keterangan penilaian penyusun. Dasarnya laporan Fase 5 bagian 6 no. 3.
- `brand-personality.md` dan `vision-mission.md`: rujukan ke berkas lain disesuaikan dengan struktur baru.

### Keputusan
- DEC-020: usulan arsitektur Step 2 disetujui.

## 2026-12-19

### Ditambahkan
- Draf rekonstruksi enam dokumen Step 1 dan usulan arsitektur Step 2 (DEC-015 sampai DEC-019).
