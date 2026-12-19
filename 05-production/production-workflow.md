---
id: PRD-001
title: Production Workflow
type: production
status: draft
version: 0.1.0
created: 2026-12-20
updated: 2026-12-20
owner: founder
tags:
  - production
  - workflow
related:
  - CST-003
  - EDT-002
  - PRD-004
derived_from:
  - handover Step 1 (DEC-005)
  - alur kerja Fase 1–5
evidence_status: strategy-decision
---

# PRD-001 — Production Workflow

> **Status: draf.** Alur source-first dari handover (DEC-005), dicocokkan dengan cara kerja Fase 1–5. Belum disetujui founder sebagai baseline.

## 1. Alur

| # | Tahap (handover) | Berkas di folder cerita | Status lifecycle setelah selesai | Gerbang |
|---|---|---|---|---|
| 0 | Pemilihan dari katalog | `story-card.md` | `idea` | Ada di `story-catalog.md` |
| 1 | Riset dan verifikasi | `research.md` | `sources-verified` | Teks sumber dibaca, dicatat di `source-index.md` |
| 2 | Outline | `outline.md` | `outline` | Founder setuju |
| 3 | Cerita dibacakan | `read-aloud.md` | `draft` | — |
| 4 | Naskah video pendek | `short-video.md` | `draft` | Kutipan sama dengan `read-aloud.md` |
| 5 | Storyboard | `short-video.md` | `draft` | — |
| 6 | Tinjauan editorial | `qa-review.md` | `editorial-reviewed` | Lolos `authenticity-checklist.md` |
| 7 | Tinjauan ulama | `qa-review.md` | `scholar-reviewed` | Proses OD-04 (belum diputuskan) |
| 8 | Persetujuan founder | `story-card.md` | `approved` | Founder setuju, versi 1.0.0 |
| 9 | Produksi | aset produksi | `in-production` | — |
| 10 | QA sebelum unggah | `publishing-checklist.md` | — | Semua butir tercentang |
| 11 | Publikasi | `story-card.md` | `published` | Catat tanggal dan tautan |

Status lengkap dan definisinya ada di `00-project-governance/standards/content-lifecycle.md`.

## 2. Cara kerja Fase 1–5 dibandingkan dengan alur ini

| Fase lama | Tahap di alur ini |
|---|---|
| Fase 1 — Strategi dan katalog | Tahap 0 dan dokumen strategi |
| Fase 2 — Outline | Tahap 1 dan 2 |
| Fase 3 — Cerita lengkap | Tahap 3 |
| Fase 4 — Naskah Reels | Tahap 4 dan 5 |
| Fase 5 — Tinjauan mutu | Tahap 6 |

Lima cerita pilot sudah sampai tahap 6. Tahap 7 dan 8 belum.

## 3. Aturan

- Jangan lompati tahap riset. Video tidak boleh menjadi sumber fakta sendiri.
- Perubahan isi riwayat di tahap mana pun membawa cerita kembali ke tahap 6.
- Konten tidak diterbitkan sebelum status `approved`.
- Setiap perpindahan status dicatat di `story-card.md` dan `changelog.md`.
