---
id: GOV-003
title: Changelog
type: governance
status: active
version: 0.18.0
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

## 2026-12-25 (usulan naskah video dan storyboard P3-S03)

### Ditambahkan
- `09-video/P3-S03-tamu-yang-keliru/`: `naskah.md`, `storyboard.html`, `storyboard.png`, dan `sumber/tamu.py`. Status usulan, menunggu persetujuan founder. Diperiksa AI dua putaran (naskah dan gambar).

### Diubah
- `09-video/_bersama/potret_storyboard.py`: bisa memakai Chrome di Linux.
- `09-video/README.md` (PRD-005) 0.1.0 → 0.1.1: perintah untuk storyboard baru.
- `document-registry.md` (GOV-004) 0.3.1 → 0.3.2, `changelog.md` (GOV-003) 0.17.0 → 0.18.0.

### Status cerita
- P3-S03 tetap `editorial-reviewed`. `short-video.md` diisi setelah naskah video disetujui.

## 2026-12-25 (cerita dibacakan P3-S03)

### Ditambahkan
- `06-stories/P3-S03-tamu-yang-keliru/read-aloud.md` dan `qa-review.md` 0.1.0.

### Diubah
- `outline.md` P3-S03 0.1.0 → 0.1.1: disetujui founder, termasuk pilihan kata "buang air kecil". `story-card.md` 0.1.0 → 0.2.0.
- `editorial-calendar.md` (CST-004) 0.1.0 → 0.1.1: status P3-S03.
- `document-registry.md` (GOV-004) 0.3.0 → 0.3.1, `changelog.md` (GOV-003) 0.16.0 → 0.17.0.

### Status cerita
- P3-S03: `outline` → `draft` → `editorial-reviewed`. Peninjau AI. Teks hadis belum dicocokkan dengan sumber kedua.

## 2026-12-25 (cerita baru P3-S03)

### Ditambahkan
- `06-stories/P3-S03-tamu-yang-keliru/`: `story-card.md`, `research.md`, `outline.md` 0.1.0.

### Diubah
- `source-index.md` (RSC-001) 0.1.0 → 0.2.0: bagian sumber untuk cerita setelah pilot.
- `document-registry.md` (GOV-004) 0.2.4 → 0.3.0, `changelog.md` (GOV-003) 0.15.0 → 0.16.0.

### Status cerita
- P3-S03: `idea` → `outline`. Menunggu persetujuan founder. Teks hadis belum dicocokkan dengan sumber kedua.

## 2026-12-21 (gabung usulan alur agen)

### Diubah
- Cabang usulan alur agen digabung. Nomor `agent-workflow-proposal.md`: PRD-005 → PRD-006, karena PRD-005 dipakai `09-video/README.md`. Entri di bawah yang berasal dari cabang itu memakai nomor baru.
- `agent-workflow-proposal.md` 0.3.0 → 0.4.0: catatan agen mana yang dipakai.
- `story-researcher.md` dan `editorial-qa.md` tidak dipakai, karena perannya sudah ada di `peneliti-sumber` dan `pemeriksa-kisah`. Aturan batas tiga situs dan baca ulang sumber dipindah ke dua agent itu.
- `repo-keeper.md` dipakai. `AGENTS.md` 0.2.0 → 0.3.0.

## 2026-12-21 (audit repo-keeper)

### Diubah
- `05-production/agent-workflow-proposal.md` (PRD-006) 0.2.1 → 0.3.0: bagian 4 merujuk ke GOV-005 dan tidak lagi menyalin teks OD-22 sampai OD-25; format daftar bagian 2.6 diperbaiki; hasil uji `repo-keeper` ditambahkan.
- `.claude/agents/repo-keeper.md`: bagian "Kasus khusus" (berkas `.claude/`, aturan versi, penamaan entri changelog, dokumen usulan, duplikasi).
- `document-registry.md` (GOV-004) 0.2.3 → 0.2.4, `changelog.md` (GOV-003) 0.5.1 → 0.5.2.
- Entri "hasil uji agen" di atas: butir "Susulan" dipecah ke format lama → baru.

### Status cerita
- Tidak ada perubahan.

## 2026-12-21 (hasil uji agen)

### Diubah
- `05-production/agent-workflow-proposal.md` (PRD-006) 0.2.0 → 0.2.1: butir tambahan di bagian 2.6. Catatan: menurut GOV-008 penambahan isi seharusnya MINOR; nomor 0.2.1 tidak ditulis ulang.
- `.claude/agents/story-researcher.md`: fakta riwayat dikosongkan bila semua PV, entri `source-index.md` sebagai bagian baru.
- `document-registry.md` (GOV-004) 0.2.2 → 0.2.3, `changelog.md` (GOV-003) 0.5.0 → 0.5.1.
- `05-production/agent-workflow-proposal.md` (PRD-006) 0.1.0 → 0.2.0: bagian 2.6 hasil uji pertama `story-researcher` (P1-S04) dan `editorial-qa` (P2-S02). `repo-keeper` belum diuji.
- `.claude/agents/story-researcher.md` dan `editorial-qa.md`: perbaikan dari uji (simbol ❓, rekomendasi `needs-revision`, pembuatan story-card, batas host, `evidence_status`).
- `open-decisions.md` (GOV-005) 0.4.0 → 0.5.0: OD-24 diperluas, OD-25 ditambahkan. `document-registry.md` (GOV-004) 0.2.1 → 0.2.2, `changelog.md` (GOV-003) 0.4.0 → 0.5.0.

### Status cerita
- Tidak ada perubahan. P2-S02 tetap `editorial-reviewed`. Uji menemukan masalah yang perlu diputuskan manusia, belum diverifikasi terhadap teks hadis.

## 2026-12-21 (usulan alur agen)

### Ditambahkan
- `05-production/agent-workflow-proposal.md` (PRD-006) 0.1.0: usulan alur kerja agen untuk produksi konten. Statusnya usulan, belum disetujui founder. `PRD-001` tidak diubah.
- `.claude/agents/story-researcher.md`, `editorial-qa.md`, `repo-keeper.md`: definisi tiga agen pertama untuk tahap 0–1, tahap 6, dan administrasi repository. Belum pernah dijalankan atau diuji.
- OD-22, OD-23, OD-24.

### Diubah
- `open-decisions.md` (GOV-005) 0.3.0 → 0.4.0, `document-registry.md` (GOV-004) 0.2.0 → 0.2.1, `changelog.md` (GOV-003) 0.3.0 → 0.4.0: baris dan entri baru.

## 2026-12-21 (gabung main ke setup-agent)

### Diubah
- `08-research/quran-stories-mapping.md`: RSC-002 → RSC-004, karena RSC-002 sudah dipakai `08-research/audience/README.md`.
- `04-content-strategy/story-catalog.md` (CST-002) 0.2.0 → 0.2.1: gabungan katalog kandidat dari `main` dengan nama seri baru.

## 2026-12-21 (tinjauan ulama opsional)

### Keputusan
- DEC-027: tinjauan ulama opsional dan tidak menjadi syarat tahap mana pun.

### Diubah
- `00-project-governance/decision-log.md`
- `00-project-governance/open-decisions.md`
- `00-project-governance/standards/content-lifecycle.md`
- `00-project-governance/roadmap.md`
- `05-production/production-workflow.md`
- `05-production/publishing-checklist.md`
- `PROJECT_INSTRUCTIONS.md`
- `03-islamic-editorial/source-policy.md`
- `03-islamic-editorial/authenticity-checklist.md`
- `04-content-strategy/tauhid-curriculum-catalog.md`
- `01-foundation/brand-positioning.md`
- `01-foundation/vision-mission.md`
- `07-templates/qa-review-template.md`
- `00-project-governance/standards/metadata-schema.md`
- `00-project-governance/pre-mortem-alur-produksi.md`
- `/produksi`, `/posisi`, `/storyboard`, dan lima `qa-review.md`: gerbang tinjauan ulama dihapus.

## 2026-12-21 (pre-mortem alur produksi)

### Ditambahkan
- `00-project-governance/pre-mortem-alur-produksi.md` (GOV-014) 0.1.0: risiko alur produksi dan target Ramadan 2027. Usulan, belum diputuskan founder.

## 2026-12-21 (alur agent dan folder video)

### Keputusan
- DEC-026: video disimpan di repository ini, dikerjakan dengan agent, dan berhenti di storyboard sampai tinjauan ulama selesai.

### Ditambahkan
- `09-video/`: tiga folder video dipindah dari luar repository. Kode gambar yang sama disatukan di `_bersama/`, dan skrip tidak lagi bergantung pada folder sementara.
- `09-video/README.md` (PRD-005) 0.1.0.
- `CLAUDE.md`, tiga agent, dan empat perintah di `.claude/`.

### Diubah
- `AGENTS.md` 0.1.0 → 0.2.0: pembagian peran agent.
- `05-production/production-workflow.md` 0.1.0 → 0.2.0: perintah dan pemeriksa per tahap.
- `PROJECT_INSTRUCTIONS.md` 0.1.4, `README.md` 0.1.3, `naming-conventions.md` 0.1.2.

## 2026-12-21 (penggabungan dengan GitHub)

### Diubah
- Perubahan lokal (video Zamzam, nama seri, aturan tokoh) digabung dengan `main` (katalog kurikulum tauhid).
- Keputusan katalog kurikulum tauhid dinomori ulang dari DEC-022 menjadi **DEC-025**, karena dua salinan kerja memakai DEC-022 pada waktu yang sama. DEC-022 tetap untuk nama seri. Isi kedua keputusan tidak berubah.

## 2026-12-20 (cara menampilkan tokoh)

### Keputusan
- DEC-024: lingkaran nama Arab khusus nabi dan istri nabi. Sahabat dari belakang, tokoh umum berwajah sederhana. Mengubah sebagian DEC-012.

### Diubah
- `02-brand-system/illustration-guidelines.md` 0.4.0 → 0.5.0: tabel cara menampilkan tokoh.
- `PROJECT_INSTRUCTIONS.md` 0.1.2 → 0.1.3: ringkasan keputusan.
- `source-policy.md`, `authenticity-checklist.md`, dan `publishing-checklist.md`: diselaraskan dengan aturan baru.

## 2026-12-20 (suara video Zamzam)

### Diubah
- `06-stories/P1-S01-air-di-lembah-kering/short-video.md` 0.6.0 → 0.7.0: waktu adegan mengikuti rekaman suara, total ±117 detik. Narasi tidak berubah.
- `qa-review.md`, `story-card.md`, dan `05-production/short-video-guidelines.md`: versi dan durasi.

## 2026-12-20 (revisi gerak video Zamzam)

### Diubah
- `06-stories/P1-S01-air-di-lembah-kering/short-video.md` 0.5.0 → 0.6.0: adegan 5 menjadi 7 detik, total ±100 detik, dan visual adegan 2, 3, 4, 5, 8, 11. Narasi tidak berubah.
- `qa-review.md`, `story-card.md`, dan `05-production/short-video-guidelines.md`: versi dan durasi.

## 2026-12-20 (uji gerak video Zamzam)

### Diubah
- `06-stories/P1-S01-air-di-lembah-kering/short-video.md` 0.4.0 → 0.5.0: adegan 7 menjadi 15 detik, total ±98 detik, gaya orang di adegan 10 dan 11. Narasi tidak berubah.
- `02-brand-system/illustration-guidelines.md` 0.3.0 → 0.4.0: orang masa kini digambar sederhana dan luwes, bukan siluet.
- `qa-review.md`, `story-card.md`, dan `05-production/short-video-guidelines.md`: versi dan durasi.

## 2026-12-20 (storyboard 3 video Zamzam)

### Diubah
- `06-stories/P1-S01-air-di-lembah-kering/short-video.md` 0.3.1 → 0.4.0: visual dan teks layar mengikuti storyboard 3. Narasi tidak berubah.
- `qa-review.md` (0.3.1) dan `story-card.md` (0.2.3) di folder yang sama: versi dan catatan untuk peninjau.

## 2026-12-20 (tokoh sebagai tulisan nama)

### Keputusan
- DEC-023: tokoh riwayat boleh tampil sebagai tulisan nama. DEC-012 tetap berlaku.

### Diubah
- `02-brand-system/illustration-guidelines.md` 0.1.0 → 0.3.0: aturan menampilkan tulisan nama, lingkaran nama Arab, siluet khusus orang masa kini, dan batas ornamen.
- `PROJECT_INSTRUCTIONS.md` 0.1.1 → 0.1.2: DEC-023 ditambahkan ke daftar keputusan.

## 2026-12-20 (nama seri baru)

### Keputusan
- DEC-022: nama seri menjadi *Satu Kisah, Satu Kebaikan*, menggantikan *Kisah Benar, Hati Bersinar* (DEC-009).

### Diubah
- Nama seri dan tagar (#SatuKisahSatuKebaikan) diganti di semua dokumen aktif. Isi cerita tidak berubah. `99-archive/` tidak diubah.
- `01-foundation/brand-positioning.md` bagian 10: alasan nama seri disesuaikan, karena nama baru tidak lagi menyebut keaslian.

## 2026-12-20 (revisi naskah video Zamzam)

### Diubah
- `06-stories/P1-S01-air-di-lembah-kering/short-video.md` 0.2.0 → 0.3.0: 12 adegan, ±94 detik. Hajar diperkenalkan, istilah dijelaskan, adegan sa'i dipindah ke setelah air memancar, penanda masa kini dan pesan rasa aman ditambahkan. Status kembali ke `draft` sampai ditinjau ulang.
- `qa-review.md` (0.3.0) dan `story-card.md` (0.2.1) di folder yang sama: catatan revisi, durasi, dan versi.
- `05-production/short-video-guidelines.md` 0.1.0 → 0.1.1: durasi dan jumlah kata video Zamzam.

## 2026-12-20 (riset kisah Al-Qur'an)

### Ditambahkan
- `08-research/quran-stories-mapping.md` (RSC-004) 0.1.0 — daftar pemetaan 50 baris kisah Al-Qur'an ke pilar P1–P6, dengan usia, sensitivitas, cek tumpang tindih dengan CST-002, dan daftar kisah BPK/tunda. Hanya daftar, bukan outline atau naskah.

### Diubah
- `04-content-strategy/story-catalog.md` (CST-002) 0.1.0 → 0.2.0 — ditambahkan 29 kandidat kisah Qur'ani (P1-S06 dst.), Kategori A, status `idea`, atas permintaan founder. 30 cerita awal, lima prioritas, dan skor tidak diubah. Kisah BPK/Tunda belum diberi ID.

## 2026-12-20 (katalog kurikulum tauhid)

### Ditambahkan
- `04-content-strategy/tauhid-curriculum-catalog.md` (CST-005) 0.1.0: 30 topik KT-01 sampai KT-30 dari kurikulum tauhid dan rukun iman, dengan label usia 6–7 atau 8–10, pilar P1–P6, lima fase, penanda [Q]/[H]/[T]/[P], tanda tumpang tindih dengan CST-002, dan tanda tinjauan U+K atau K. Hanya katalog, belum ada outline atau story card. `evidence_status: hypothesis` karena ayat belum diverifikasi ulang di repository.
- Prefiks ID `KT-` di `naming-conventions.md`.
- DEC-025. OD-19, OD-20, OD-21.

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
