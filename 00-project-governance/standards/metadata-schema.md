---
id: GOV-006
title: Metadata Schema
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
  - 99-archive/step-2-proposal/STEP-2-PROPOSAL.md (Bagian 7.1)
evidence_status: strategy-decision
---

# GOV-006 — Metadata Schema

> **Status: draf.** Disetujui sebagai bagian struktur Step 2 (DEC-020). Isi rinci masih bisa diubah founder.


Wajib untuk semua dokumen:

```yaml
id: FND-001                 # stabil, tidak pernah dipakai ulang
title: Vision, Mission & Goals
type: foundation            # governance | foundation | brand-system | editorial | content-strategy | production | story | template | research
status: draft               # lihat content-lifecycle.md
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
  status: not-started       # opsional (DEC-027)
  reviewer: null
  date: null
age_range: "6-8"
sensitivity: low            # low | medium | high
```


## Aturan

- Setiap berkas `.md` di repository punya frontmatter, kecuali berkas di `99-archive/`.
- Nilai `id` tidak pernah dipakai ulang dan tidak berubah walau berkas dipindah.
- `derived_from` wajib diisi bila isi diambil dari dokumen lain.
- `evidence_status` harus jujur. Jangan memakai `verified-source` untuk asumsi atau rekomendasi.
- Berkas cerita lain (`research.md`, `outline.md`, `read-aloud.md`, `short-video.md`, `qa-review.md`) memakai ID `{story_id}-{kode}`: RS riset, OL outline, RA cerita dibacakan, SV video pendek, QA tinjauan.
