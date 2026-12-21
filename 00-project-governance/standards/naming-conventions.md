---
id: GOV-007
title: Naming Conventions
type: governance
status: draft
version: 0.1.2
created: 2026-12-20
updated: 2026-12-21
owner: founder
tags:
  - governance
  - standards
related:
  - GOV-004
derived_from:
  - 99-archive/step-2-proposal/STEP-2-PROPOSAL.md (Bagian 3 dan 7.2)
evidence_status: strategy-decision
---

# GOV-007 — Naming Conventions

> **Status: draf.** Disetujui sebagai bagian struktur Step 2 (DEC-020). Isi rinci masih bisa diubah founder.


- Huruf kecil, kebab-case, ekstensi `.md`, tanpa spasi dan tanpa diakritik.
- Folder bernomor dua digit (`00-` sampai `09-`, arsip `99-`).
- Folder cerita: `{story-id}-{slug}`, contoh `P5-S04-teka-teki-pohon-kurma`. Slug 2–5 kata.
- Berkas di dalam folder cerita memakai nama tetap: `story-card.md`, `research.md`, `outline.md`, `read-aloud.md`, `short-video.md`, `qa-review.md`.
- Aset produksi (bila nanti disimpan): `{story-id}-{jenis}-v{n}.{ext}`, contoh `P5-S04-cover-v1.png`.
- Folder video di `09-video/` memakai nama yang sama dengan folder ceritanya.
- Tanggal: format ISO `YYYY-MM-DD`.


## Prefiks ID dokumen


| Prefiks | Arti | Folder |
|---|---|---|
| GOV- | Tata kelola proyek | 00-project-governance |
| FND- | Fondasi | 01-foundation |
| BRD- | Sistem brand | 02-brand-system |
| EDT- | Editorial Islami | 03-islamic-editorial |
| CST- | Strategi konten | 04-content-strategy |
| PRD- | Produksi | 05-production |
| P#-S## | Cerita (ID katalog) | 06-stories |
| KT-## | Topik Kurikulum Tauhid (CST-005), folder cerita `KT-##-{slug}` | 04-content-strategy, 06-stories |
| TPL- | Template | 07-templates |
| RSC- | Riset | 08-research |
| DEC- | Keputusan | di dalam decision-log.md |
| OD- | Keputusan terbuka | di dalam open-decisions.md |

