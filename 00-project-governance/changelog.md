---
id: GOV-003
title: Changelog
type: governance
status: active
version: 0.5.3
created: 2026-12-20
updated: 2026-12-21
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
- `04-content-strategy/tauhid-curriculum-catalog.md` (CST-005) 0.1.0: 30 topik KT-01 sampai KT-30 dari kurikulum tauhid dan rukun iman, dengan label usia 6–7 atau 8–10, pilar P1–P6, lima fase, penanda [Q]/[H]/[T]/[P], tanda tumpang tindih dengan CST-002, dan tanda tinjauan U+K atau K. Hanya katalog, belum ada outline atau story card. `evidence_status: hypothesis` karena ayat belum diverifikasi ulang di repository.
- Prefiks ID `KT-` di `naming-conventions.md`.
- DEC-022. OD-19, OD-20, OD-21.

### Diubah
- `story-catalog.md` (CST-002) 0.1.1 dan `content-pillars.md` (CST-001) 0.1.1: rujukan silang ke CST-005. Isi tidak berubah.
- `README.md` 0.1.1, `roadmap.md` 0.1.1: menyebut katalog baru.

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
