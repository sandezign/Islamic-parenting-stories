---
id: GOV-009
title: Content Lifecycle
type: governance
status: draft
version: 0.2.0
created: 2026-12-20
updated: 2026-12-21
owner: founder
tags:
  - governance
  - standards
related:
  - GOV-004
derived_from:
  - 99-archive/step-2-proposal/STEP-2-PROPOSAL.md (Bagian 7.4)
evidence_status: strategy-decision
---

# GOV-009 — Content Lifecycle

> **Status: draf.** Disetujui sebagai bagian struktur Step 2 (DEC-020). Isi rinci masih bisa diubah founder.


**Dokumen:** `draft` → `draft-reconstructed` (khusus Step 1) → `in-review` → `approved-for-baseline` → `superseded` → `archived`

**Cerita:**

| Status | Arti | Gerbang ke status berikutnya |
|---|---|---|
| `idea` | Ada di katalog | Sumber ditemukan |
| `researching` | Sumber sedang dibaca | Fakta riwayat dan batas adaptasi tertulis |
| `sources-verified` | Sumber terbaca dan dicatat | Outline ditulis |
| `outline` | Alur A–G | Founder setuju |
| `draft` | Cerita dibacakan dan naskah video ditulis | Tinjauan editorial |
| `editorial-reviewed` | Lolos checklist keaslian dan keselamatan anak | Founder setuju (tinjauan ulama opsional, DEC-027) |
| `scholar-reviewed` | Opsional: diperiksa peninjau agama | Founder setuju |
| `approved` | Disetujui untuk produksi dan terbit | Produksi |
| `in-production` | Rekaman, ilustrasi, penyuntingan | Cek sebelum unggah |
| `published` | Sudah terbit | — |
| `needs-revision` | Ada temuan setelah terbit | Kembali ke `draft` |
| `retired` | Ditarik | — |

Cerita Kategori C melewati alur yang sama, tetapi `research.md` diganti catatan nilai dan konteks, dan wajib diberi label fiksi.

## Siapa yang boleh mengubah status

| Perpindahan | Oleh |
|---|---|
| `idea` sampai `draft` | Penyusun (manusia atau AI) |
| `draft` → `editorial-reviewed` | Peninjau editorial, dengan `authenticity-checklist.md` terisi |
| `editorial-reviewed` → `scholar-reviewed` | Peninjau agama, opsional (DEC-027) |
| `editorial-reviewed` atau `scholar-reviewed` → `approved` | Founder |
| `approved` → `published` | Founder atau tim produksi, setelah `publishing-checklist.md` |
| apa pun → `needs-revision` | Siapa pun yang menemukan masalah, dengan catatan di `qa-review.md` |
