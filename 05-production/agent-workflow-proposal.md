---
id: PRD-005
title: Agent Workflow Proposal
type: production
status: draft
version: 0.5.0
created: 2026-12-21
updated: 2026-12-21
owner: founder
tags:
  - production
  - agents
  - proposal
related:
  - PRD-001
  - GOV-009
  - GOV-010
  - GOV-012
  - EDT-001
  - EDT-002
derived_from:
  - 05-production/production-workflow.md
  - 00-project-governance/standards/content-lifecycle.md
  - AGENTS.md
evidence_status: recommendation
---

# PRD-005 — Agent Workflow Proposal

> **Status: usulan.** [REKOMENDASI] Belum disetujui founder. Dokumen ini tidak mengubah `PRD-001`, `GOV-009`, atau `AGENTS.md`. Bila disetujui, perubahan pada dokumen itu diajukan terpisah.

## 1. Tujuan dokumen

Mengusulkan cara agen AI membantu produksi konten di repository ini, dengan tiga agen pertama yang sudah ditulis, tanpa melompati gerbang manusia di `PRD-001`.

## 2. Isi

### 2.1 Prinsip

1. **Satu agen, satu tahap.** Penulis tidak meninjau tulisannya sendiri.
2. **Agen tidak menaikkan status melewati batasnya.** Batas ada di `content-lifecycle.md` dan `AGENTS.md`.
3. **Berhenti di gerbang.** Setiap tahap berakhir dengan laporan dan menunggu manusia.
4. **Sumber yang tidak terbaca ditandai PV.** Agen tidak mengisi dari ingatan.
5. **Satu aturan, satu tempat.** Agen merujuk ke dokumen aturan, tidak menyalinnya.

### 2.2 Tiga agen pertama

Definisi ada di `.claude/agents/`.

| Agen | Berkas | Tahap `PRD-001` | Keluaran | Batas utama |
|---|---|---|---|---|
| `story-researcher` | `.claude/agents/story-researcher.md` | 0–1 | `research.md`, entri `source-index.md`, status sampai `sources-verified` | Tidak menulis outline atau naskah. Sumber tak terbaca menjadi PV. |
| `editorial-qa` | `.claude/agents/editorial-qa.md` | 6 | `qa-review.md` dengan checklist EDT-002 dan EDT-004 terisi | Hanya menulis `qa-review.md`. Membaca ulang sumber sendiri. Merekomendasikan status, tidak menetapkannya (OD-22). |
| `repo-keeper` | `.claude/agents/repo-keeper.md` | Semua | Frontmatter, versi, registry, changelog, status | Tidak menyentuh isi konten. |

### 2.3 Alur satu cerita

| Tahap | Pelaksana | Gerbang manusia |
|---|---|---|
| 0–1 Riset | `story-researcher`, lalu `repo-keeper` | Manusia membaca `research.md` dan daftar PV. |
| 2 Outline | Penyusun manusia atau AI (belum ada agen khusus) | Founder setuju (sudah ada di `PRD-001`). |
| 3–5 Cerita dibacakan, naskah video, storyboard | Penyusun manusia atau AI (belum ada agen khusus) | — |
| 6 Tinjauan editorial | `editorial-qa`, lalu `repo-keeper` | Status `editorial-reviewed` mengikuti OD-22. |
| 7 Tinjauan ulama | Peninjau agama | Menunggu OD-04. |
| 8 Persetujuan founder | Founder | Tidak bisa dilakukan agen. |
| 9–11 Produksi dan terbit | Belum ada agen | Menunggu OD-06 dan OD-07. |

Agen untuk tahap 2–5 dan 9–11 sengaja belum dibuat. Tahap 3–5 paling berisiko melanggar aturan keras (dialog karangan, DEC-012, DEC-013), jadi agennya dirancang setelah tiga agen pertama diuji.

### 2.4 Pengaman yang perlu menyusul

Belum dibuat. [REKOMENDASI]

- Skrip validasi: frontmatter lengkap, ID unik, baris registry dan entri changelog ada, kutipan `short-video.md` cocok dengan `read-aloud.md`.
- Hook: blokir penulisan ke `99-archive/` dan blokir perubahan `lifecycle` ke `scholar-reviewed`, `approved`, atau `published` oleh agen.
- Satu cerita satu branch dan satu PR. Gerbang manusia berupa review PR.

### 2.5 Urutan uji (rencana)

1. Jalankan `story-researcher` pada satu cerita baru dan `editorial-qa` pada satu cerita pilot. Bandingkan hasil dengan tinjauan Fase 5 di `99-archive/phase-docs/fase-5/`.
2. Perbaiki definisi agen dari temuan uji.
3. Setelah OD-04 diputuskan, tambahkan tahap 7–8. Setelah OD-06 dan OD-07, rancang agen produksi.

### 2.6 Hasil uji pertama (2026-12-21)

Uji memakai agen umum yang diperintahkan mengikuti berkas definisi, dengan keluaran ke luar repo. Berkas keluaran uji tidak disimpan di repository.

**`story-researcher` pada P1-S04 (QS. Luqman 31:12–19), Kategori A:**
- Hasil: semua rujukan **PV**, `sources-verified` tidak dicapai. Perilaku ini benar menurut definisi.
- Sebab: `quran.kemenag.go.id` bisa dibuka tetapi hanya memuat cangkang aplikasi (teks dimuat lewat JavaScript). `web-api.qurankemenag.net` ditolak jaringan (403). `api.alquran.cloud` terbaca, tetapi metadata terjemahannya tidak menyebut Kemenag, jadi tidak dipakai sebagai kutipan.
- Artinya: host yang diizinkan belum cukup untuk memverifikasi terjemahan Kemenag. Ini menambah cakupan OD-24.
- Selisih dengan katalog: katalog menulis `VQ` untuk P1-S04, riset menghasilkan `PV`.
- Agen menandai ayat 14–15 (firman Allah di tengah nasihat), status Luqman, dan ayat 19 untuk tinjauan child-safety. Semuanya PV, bukan klaim.

**`editorial-qa` pada P2-S02 (pilot, Kategori B), dinilai tanpa membaca `qa-review.md` lama:**
- Hasil: belum lulus. Teks Muslim 102 tidak bisa dibaca ulang (host hadis ditolak), jadi butir sumber 1–3 tidak diberi lulus.
- Temuan yang tidak tercatat di tinjauan Fase 5, tetapi bisa diperiksa langsung di `read-aloud.md` dan `short-video.md`: penanda 📜 untuk kata "dulu", "suatu hari", dan "jalan keluar"; latar pasar, kurma, dan kain di 💬 padahal sumber tidak menyebut tempat; motif Nabi ("ingin umatnya selalu jujur") dinyatakan sebagai fakta; visual kios, suara pasar, dan "kilas balik hujan" di video.
- Status P2-S02 saat ini `editorial-reviewed`. Temuan ini belum diverifikasi terhadap teks hadis, jadi saya tidak mengubah status. Keputusan ada pada manusia (lihat `AGENTS.md` bagian 4).

**Perbaikan definisi agen dari uji:**
- Simbol ❓ untuk butir yang tidak terverifikasi ulang, dan 🔧 tidak dipakai agen.
- Rekomendasi `needs-revision` bila ada ❌ pada cerita yang sudah ditinjau (menyelesaikan benturan antara definisi agen dan `AGENTS.md` bagian 4).
- `story-researcher` membuat `story-card.md` dari TPL-003 bila belum ada, dan mengisi `evidence_status` jujur (`hypothesis` selama semua PV).
- Batas tiga host per sumber. Terjemahan tanpa metadata Kemenag tidak dipakai sebagai kutipan.
- Agen tidak bisa memanggil `repo-keeper`. Kalimatnya diubah menjadi catatan di laporan.
- Fakta riwayat dikosongkan bila semua PV, dan entri `source-index.md` dibuat sebagai bagian baru.

**Belum diputuskan:** agen hanya punya `WebFetch`, yang tidak bisa membaca halaman berbasis JavaScript seperti Kemenag. Penguji memakai `curl` untuk membuktikannya. Rekomendasi: jangan tambah Bash ke agen riset, tapi selesaikan akses sumber lewat OD-24.

**Uji `repo-keeper` (mode audit, 2026-12-21):** menemukan lima ketidaksesuaian administratif (definisi agen belum di registry karena OD-23, duplikasi OD di dokumen ini, format daftar, penomoran versi, format entri changelog) dan menahan diri dari tiga perbaikan di luar wewenangnya. Definisinya diperjelas untuk berkas `.claude/`, aturan versi, penamaan entri changelog, dan batas mengedit dokumen usulan.

**Uji jalur sukses `story-researcher` pada P1-S04 (2026-12-21, setelah DEC-023):** tidak tercapai. Agen gagal membaca `equran.id` dan `api.quran.com` dengan galat `ENOTFOUND`, padahal dari sesi utama ketiganya terbaca (HTTP 200) lewat `curl`. Sebabnya `WebFetch` tidak memakai jalur proxy sesi, sedangkan agen tidak punya Bash. Hasilnya tetap benar menurut definisi: semua PV, fakta riwayat kosong, `evidence_status: hypothesis`, status `researching`. Perilaku menahan diri teruji lagi, jalur sukses belum.

Temuan definisi dari uji: nomor bagian baru di `source-index.md` bertabrakan dengan bagian "Cara menambah entri" (RSC-001 bagian 3); TPL-004 tidak punya bagian "Dikeluarkan" dan "Cek manusia"; belum ada aturan penilaian `sensitivity` bila teks belum terbaca; WebFetch merangkum lewat model, jadi bukan teks kata per kata.

**Uji ulang jalur sukses `story-researcher` pada P1-S04 (2026-12-22):**
- Agen terdaftar (`subagent_type`) tidak menerima `Bash` yang ditambahkan ke definisi di tengah sesi, jadi uji pertama tetap gagal membaca sumber. Alat agen tampaknya ditetapkan saat sesi mulai. Uji kedua memakai agen umum yang diperintahkan mengikuti definisi.
- Hasil: terjemahan QS. 31:12–19 terbaca kata per kata dari `equran.id` lewat `curl` dan berlabel VO. Saya mencocokkan kedelapan ayat dengan respons API: semuanya persis sama dengan kutipan di `research.md`. Teks Arab cocok antar tiga sumber (selisih hanya orthografi). Fakta riwayat terisi, status `researching`, dan bagian "Cek manusia" memilih ayat 12 dan 16 (sisipan penerjemah dan kutip bersarang).
- Tafsir `equran.id` tidak menyebut kitab atau penulis, jadi berlabel PV, termasuk semua hadis dan atsar di dalamnya.
- Koreksi: halaman `equran.id` hanya menyatakan "Ayat Al-Quran: Kementerian Agama RI", tidak menyebut sumber terjemahan secara eksplisit. Label VO untuk terjemahan adalah inferensi (DEC-023), yang baru berlaku penuh setelah cek manusia.
- Celah definisi yang ditutup: `sources-verified` boleh dengan VO dan teks kata per kata (cek manusia menjadi syarat sebelum naskah); `mkdir` folder cerita; tafsir tanpa sumber berlabel PV; `sensitivity` setelah teks terbaca; kolom dan penomoran `source-index.md`.
- Bagian "Aturan keras" sempat hilang dari definisi karena kesalahan penyuntingan saya, ditemukan oleh agen uji, dan sudah dikembalikan.

**Belum teruji:** `repo-keeper` dalam mode memperbaiki, dan `story-researcher` sebagai agen terdaftar dengan Bash (perlu sesi baru).

## 3. Asumsi

- [ASUMSI] Lima cerita pilot cukup sebagai bahan uji, karena sudah punya tinjauan Fase 5 sebagai pembanding.
- [ASUMSI] Jaringan sesi cloud hanya mengizinkan sebagian host. Per 2026-12-21 yang terkait sumber: `quran.kemenag.go.id` dan `api.alquran.cloud`. Situs hadis yang dipakai di `source-index.md` (misalnya sunnah.com) tidak termasuk, jadi riset hadis di sesi cloud berpotensi berakhir PV.
- [ASUMSI] Agen berjalan di Claude Code. Otomatisasi lewat GitHub Actions belum diputuskan.

## 4. Keputusan terbuka

Teks lengkap dan rekomendasinya ada di `00-project-governance/open-decisions.md` (GOV-005). Tidak disalin di sini supaya tidak menyimpang.

| ID | Pokok |
|---|---|
| OD-22 | Apakah AI boleh menetapkan status `editorial-reviewed`. |
| OD-23 | Status berkas definisi agen di `.claude/agents/` terhadap skema frontmatter GOV-006. |
| OD-24 | Host sumber (hadis dan Kemenag) yang diizinkan untuk agen di sesi cloud. |
| OD-25 | Boleh tidaknya latar generik di 💬 bila riwayat tidak menyebutnya. |

## 5. Kriteria penerimaan

- [ ] Founder membaca dan menyetujui atau mengubah prinsip dan pembagian tahap.
- [ ] OD-22 sampai OD-25 diputuskan.
- [x] Dua dari tiga agen diuji sekali (bagian 2.6). `repo-keeper` dan jalur sukses riset belum.
- [ ] `PRD-001` diperbarui bila alur berubah (usulan terpisah).
