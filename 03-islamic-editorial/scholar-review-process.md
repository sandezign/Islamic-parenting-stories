---
id: EDT-005
title: Scholar Review Process
type: editorial
status: draft
version: 0.1.0
created: 2026-12-30
updated: 2026-12-30
owner: founder
tags:
  - editorial
  - islamic-authenticity
  - scholar-review
  - proposal
related:
  - EDT-001
  - EDT-002
  - EDT-003
  - GOV-005
  - GOV-009
  - PRD-001
derived_from:
  - 00-project-governance/decision-log.md (DEC-024, DEC-027)
  - 00-project-governance/open-decisions.md (OD-04, OD-13, OD-14, OD-21, OD-22)
  - 00-project-governance/standards/content-lifecycle.md
  - 03-islamic-editorial/source-policy.md (bagian 8)
  - 03-islamic-editorial/authenticity-checklist.md
  - 06-stories/*/qa-review.md
evidence_status: recommendation
---

# EDT-005 — Scholar Review Process

> **Status: draf usulan.** Ini rekomendasi cara menjalankan tinjauan ulama **bila founder memintanya**. Dokumen ini tidak mengubah keputusan apa pun. Belum disetujui founder. Belum pernah dijalankan untuk cerita mana pun.

## 1. Tujuan dokumen

OD-04 (proses tinjauan ulama dan penanggung jawabnya) sudah ditutup oleh DEC-027: **tinjauan ulama opsional dan bukan syarat tahap mana pun.** Dokumen ini tidak membukanya lagi dan tidak menjadikan tinjauan sebagai gerbang.

Yang diisi dokumen ini adalah celah yang tersisa: bila founder memutuskan meminta tinjauan untuk satu cerita atau satu pertanyaan, bagaimana caranya supaya hasilnya bisa dicatat dengan jujur dan dipakai tanpa menimbulkan klaim yang berlebihan. Saat ini `scholar_review` masih `not-started` di semua cerita, dan sudah ada beberapa pertanyaan agama yang menunggu jawaban (bagian 9).

## 2. Prinsip

1. **[KEPUTUSAN-F] Opsional.** Tinjauan tidak menahan outline, naskah, storyboard, produksi, atau terbit (DEC-027). Gerbang produksi tetap persetujuan founder dan storyboard yang disetujui.
2. **[KEPUTUSAN-F] Klaim hanya bila terjadi.** Konten tidak boleh disebut "ditinjau ulama" kecuali tinjauan itu benar dilakukan untuk cerita tersebut dan dicatat (DEC-027, `PROJECT_INSTRUCTIONS.md` bagian 6).
3. **[REKOMENDASI] Tinjauan menjawab pertanyaan, bukan menggantikan riset.** Riset sumber dan tinjauan editorial (`authenticity-checklist.md`) tetap dikerjakan lebih dulu. Peninjau agama diminta untuk hal yang tidak bisa diputuskan dari teks sumber saja.
4. **[REKOMENDASI] Satu versi, satu tinjauan.** Tinjauan berlaku untuk versi berkas yang dikirim. Bila isi riwayat berubah (versi MAJOR, `versioning.md`), tinjauan lama tidak berlaku untuk versi baru.
5. **[REKOMENDASI] Masukan agent bukan tinjauan ulama.** Laporan `pemeriksa-kisah`, `pemeriksa-visual`, dan `peneliti-sumber` tidak pernah dicatat sebagai tinjauan ulama.

## 3. Kapan tinjauan layak diminta

Keputusan meminta tinjauan ada pada founder. Pemicu yang disarankan, dari yang paling berpengaruh:

| Pemicu | Contoh di repository |
|---|---|
| Aturan penggambaran yang belum dikonfirmasi | Sahabat digambar dari belakang (DEC-024, `illustration-guidelines.md`); nama nabi dalam lingkaran Arab dan ejaannya (`qa-review.md` P1-S01) |
| Topik bertanda U+K atau K di katalog tauhid | KT-04, 13, 24, 27, 28, 29 (OD-21) |
| Perbedaan pendapat fikih atau akidah yang perlu disebut di catatan orang tua | DEC-008, `authenticity-checklist.md` gerbang 1 no. 11 |
| Penerimaan hadis di luar sahih penuh | Hadis hasan sahih dan detail dari Abu Dawud (OD-14) |
| Pemakaian gelar dan lafaz penghormatan | OD-13 |
| Doa, lafaz Arab, atau penjelasan ulama yang akan dibacakan | Gerbang 1 no. 7 dan 9 |
| Keinginan founder untuk bisa menyebut "ditinjau ulama" di materi publik | `publishing-checklist.md` |

Tidak perlu tinjauan untuk cerita yang seluruh isinya sudah lolos `authenticity-checklist.md` dan tidak memuat pemicu di atas, kecuali founder ingin.

## 4. Peran

| Peran | Tugas | Batas |
|---|---|---|
| **Founder** | Memutuskan perlu tidaknya tinjauan, memilih peninjau, menetapkan lingkup, menerima atau menolak masukan, menetapkan status. | Penanggung jawab akhir. Persetujuan terbit tetap milik founder. |
| **Peninjau agama** | Menjawab pertanyaan tertulis dalam lingkup yang disepakati, menyebut dasar jawabannya, dan menyatakan hasil. | Hanya menilai lingkup yang diminta. Tidak mengubah berkas repository. |
| **Penyusun (manusia atau AI)** | Menyiapkan paket tinjauan, mencatat hasil di `qa-review.md`, memperbaiki naskah sesuai keputusan founder. | Tidak menaikkan status ke `scholar-reviewed` sendiri (`AGENTS.md` bagian 2). |
| **Agent pemeriksa** | Melapor ke percakapan utama. | Bukan peninjau agama dan bukan persetujuan. |

**[TERBUKA] Siapa peninjaunya.** Belum ada nama peninjau di repository, dan dokumen ini tidak menyebut satu pun. Rekomendasi kriteria calon:

- menguasai tafsir dan ilmu hadis sampai bisa menilai sumber yang dipakai,
- bisa menjawab selaras dengan rujukan proyek: Syafi'i dan Muhammadiyah (DEC-008), terjemahan Kemenag (DEC-007),
- bersedia memberi jawaban tertulis dan dasarnya, bukan hanya persetujuan lisan,
- bersedia menyatakan secara tertulis apakah namanya boleh disebut di materi publik,
- paham bahwa audiens akhir adalah anak 6–8 tahun.

Satu orang cukup untuk memulai. Menambah peninjau kedua berguna untuk topik yang pendapatnya beragam (misalnya penggambaran sahabat), tetapi tidak wajib.

## 5. Langkah

| # | Langkah | Oleh | Hasil |
|---|---|---|---|
| 1 | Pastikan cerita sudah `editorial-reviewed` dan temuan terakhir sudah ditutup. | Penyusun | Berkas siap |
| 2 | Tulis daftar pertanyaan yang spesifik. Satu pertanyaan, satu halaman rujukan. | Penyusun | Paket tinjauan (bagian 6) |
| 3 | Putuskan peninjau dan lingkupnya. Satu paket boleh memuat beberapa cerita. | Founder | Lingkup tertulis |
| 4 | Kirim paket. Catat tanggal kirim dan tanggal balasan yang disepakati. | Founder | Catatan di `qa-review.md` |
| 5 | Terima tanggapan tertulis. Simpan teks tanggapan atau ringkasannya yang disetujui peninjau. | Founder, Penyusun | Entri tinjauan |
| 6 | Catat tiap temuan dengan hasil (bagian 7) dan tindakannya. | Penyusun | Tabel temuan |
| 7 | Perbaiki naskah dan naikkan versi sesuai `versioning.md`. Tanyakan lagi hanya untuk bagian yang berubah makna. | Penyusun | Versi baru |
| 8 | Founder menetapkan status: `scholar-reviewed` untuk lingkup yang ditinjau, atau tetap `editorial-reviewed`. | Founder | Status dan catatan di registry |

Tidak ada langkah di atas yang menjadi syarat langkah produksi. Produksi boleh berjalan paralel, dengan risiko bahwa jawaban peninjau mengubah naskah atau gambar yang sudah dibuat.

## 6. Isi paket tinjauan

- Daftar pertanyaan (maksimal sekitar sepuluh, urutkan dari yang paling berpengaruh).
- `research.md` dan `read-aloud.md` dari cerita yang dituju, dan `short-video.md` atau gambar storyboard bila pertanyaannya soal visual.
- Bagian terjemahan dan kutipan yang dipakai, lengkap dengan nomor ayat atau hadis dan label PV bila ada.
- Pernyataan jelas tentang apa yang tidak diminta untuk dinilai (misalnya kualitas ilustrasi atau gaya bahasa).
- Konteks singkat: audiens usia 6–8 tahun, dibacakan orang tua, tidak ada dialog karangan, penanda 📜 dan 💬.

Penyusun tidak menulis jawaban yang diharapkan. Pertanyaan ditulis terbuka.

## 7. Hasil dan kriteria

Setiap pertanyaan atau temuan dicatat dengan satu hasil:

| Hasil | Arti | Tindakan |
|---|---|---|
| **Sesuai** | Tidak ada keberatan | Catat |
| **Sesuai dengan catatan** | Boleh dipakai, dengan penyesuaian kecil atau tambahan catatan orang tua | Perbaiki, catat |
| **Perlu diubah** | Ada kekeliruan atau bagian yang sebaiknya dihapus | Perbaiki sebelum dipakai. Tanyakan ulang bila maknanya berubah |
| **Tidak dinilai** | Di luar bidang peninjau atau ada khilaf yang tidak bisa diputuskan | Cantumkan di catatan orang tua atau keluarkan bagian itu. Bila dibutuhkan, cari peninjau lain |

**Kriteria menetapkan `scholar-reviewed`** (semua harus terpenuhi):

- [ ] Tinjauan benar terjadi dan tertulis, atas versi berkas yang tercatat.
- [ ] Peninjau, tanggal, lingkup, dan hasil tiap pertanyaan tercatat.
- [ ] Tidak ada hasil "Perlu diubah" yang masih terbuka.
- [ ] Hasil "Tidak dinilai" sudah ditangani (dikeluarkan, dibuat catatan orang tua, atau ditinjau peninjau lain).
- [ ] Founder yang menetapkan status, bukan agent.

Status itu hanya berlaku untuk **lingkup** yang ditinjau. Tinjauan atas satu pertanyaan (misalnya cara menggambar sahabat) tidak membuat seluruh cerita `scholar-reviewed`. Dalam kasus itu catat hasilnya di `qa-review.md` tanpa mengubah status cerita.

## 8. Pencatatan dan batas klaim

**Di repository.** Catat di `qa-review.md` cerita yang bersangkutan (baris "Tinjauan ulama" dan tabel temuan), dan isi blok `scholar_review` di `story-card.md`:

```yaml
scholar_review:
  status: not-started | requested | completed-with-notes | completed
  reviewer: "nama atau inisial yang disetujui peninjau"
  date: YYYY-MM-DD
  scope: "pertanyaan atau bagian yang ditinjau"
  version_reviewed: "versi berkas yang dikirim"
```

> **[REKOMENDASI]** Metadata saat ini hanya memuat `status`, `reviewer`, `date`. Menambah `scope` dan `version_reviewed` mengubah `metadata-schema.md` (GOV-006), jadi menunggu persetujuan founder. Sebelum itu, tulis lingkup dan versi di `qa-review.md`.

**Di materi publik.** Rumusan yang boleh dipakai hanya bila syaratnya terpenuhi, dan harus sesuai kenyataan:

| Keadaan | Boleh ditulis |
|---|---|
| Belum ada tinjauan | Tidak ada klaim tinjauan. Pakai sumber dan label seperti biasa. |
| Satu bagian ditinjau | "Bagian [x] telah ditanyakan kepada [peninjau] pada [tanggal]." Jangan menulis "cerita ini ditinjau ulama". |
| Seluruh cerita ditinjau | "Naskah versi [n] ditinjau oleh [peninjau] pada [tanggal]." |
| Peninjau tidak setuju namanya disebut | "Ditinjau oleh peninjau agama" tanpa nama, hanya bila peninjau mengizinkan. |

Jangan menulis "disahkan", "difatwakan", atau "dijamin sesuai syariat". Tinjauan ulama bukan fatwa dan bukan persetujuan terbit.

## 9. Pertanyaan yang sudah menunggu peninjau

Dikumpulkan dari dokumen yang ada. Ini daftar awal untuk paket pertama, belum diurutkan founder.

| # | Pertanyaan | Rujukan |
|---|---|---|
| 1 | Bolehkah sahabat digambar dari belakang tanpa wajah dengan nama Latin? | DEC-024, `illustration-guidelines.md` bagian 2 |
| 2 | Cara menampilkan nama nabi di lingkaran dan ejaan Arabnya. | `qa-review.md` P1-S01 bagian 4, DEC-023 |
| 3 | Penempatan sabda tentang sa'i setelah air memancar. | `qa-review.md` P1-S01 bagian 4 |
| 4 | Pemakaian gelar *'alaihissalām* dan *raḍiyallāhu 'anhu* di teks dan suara. | OD-13 |
| 5 | Apakah hadis hasan sahih dan detail dari Abu Dawud layak untuk Kategori B? | OD-14 |
| 6 | Batas penyampaian kisah Musa dan Khidr, serta topik U+K lain, untuk anak. | OD-21 |
| 7 | Rumusan catatan orang tua untuk perbedaan Syafi'i dan Muhammadiyah, bila ada. | DEC-008 |

Nomor 1 dan 2 paling berpengaruh karena menyangkut gambar yang sudah dibuat. Pertanyaan ini sebaiknya disertai contoh gambar.

## 10. Lini masa

**[ASUMSI]** Angka berikut perkiraan, bukan data. Waktu peninjau di luar kendali proyek.

| Tahap | Perkiraan | Catatan |
|---|---|---|
| Menyiapkan paket (langkah 1–2) | 1–3 hari | Penyusun |
| Menentukan peninjau (langkah 3) | Tergantung founder | Belum ada calon di repository |
| Menunggu tanggapan (langkah 4–5) | 1–3 minggu | Sepakati tanggal balasan saat mengirim |
| Perbaikan dan catatan (langkah 6–7) | 1–3 hari per cerita | Penyusun |
| Penetapan status (langkah 8) | Segera setelah catatan lengkap | Founder |

Saran: kirim satu paket untuk beberapa cerita sekaligus, jangan satu per satu, dan letakkan pertanyaan tentang gambar di urutan pertama. Karena tinjauan tidak menahan produksi, keterlambatan balasan tidak menunda jadwal. Konsekuensinya, naskah atau gambar yang sudah jadi bisa perlu diubah. Hal ini sebaiknya diterima sebagai risiko oleh founder, bukan dihindari dengan menahan produksi.

## 11. Asumsi

- **[ASUMSI]** Founder bersedia mencari dan menghubungi peninjau sendiri, karena DEC-027 menyatakan founder bertanya langsung bila perlu.
- **[ASUMSI]** Tanggapan peninjau bisa diberikan tertulis.
- **[ASUMSI]** Peninjau tidak diminta menandatangani apa pun. Bila peninjau meminta format tertentu, itu keputusan baru.

## 12. Keputusan terbuka

Belum diberi nomor OD. Diajukan ke founder, tidak diputuskan di sini.

| Hal | Rekomendasi |
|---|---|
| **[TERBUKA]** Nama peninjau pertama, dan apakah perlu lebih dari satu. | Satu dulu. Tambah bila topik pendapatnya beragam. |
| **[TERBUKA]** Apakah nama peninjau boleh disebut di materi publik. | Tanyakan ke peninjau. Default: tanpa nama. |
| **[TERBUKA]** Apakah `metadata-schema.md` diperluas dengan `scope` dan `version_reviewed`. | Ya, bila tinjauan pertama dijalankan. |
| **[TERBUKA]** Hubungan dengan OD-22: siapa yang boleh menetapkan `editorial-reviewed` dan `scholar-reviewed`. | Manusia menetapkan, agent merekomendasikan. Sesuai kebiasaan saat ini. |
| **[TERBUKA]** Apakah `content-lifecycle.md` bagian "Siapa yang boleh mengubah status" disesuaikan, karena kini menyebut "Peninjau agama" yang mengubah status, sedangkan `AGENTS.md` menyatakan agent tidak boleh. | Ubah menjadi "Founder, atas tanggapan peninjau". |

## 13. Kriteria penerimaan

- [ ] Tidak menutup atau mengubah isi DEC-027 atau OD-04.
- [ ] Tinjauan ulama tetap opsional di semua langkah.
- [ ] Peran, langkah, kriteria `scholar-reviewed`, dan batas klaim tercantum.
- [ ] Tidak ada nama peninjau atau klaim tinjauan yang belum terjadi.
- [ ] Pertanyaan yang sudah menunggu terdaftar dengan rujukan.
- [ ] Founder membaca dan memutuskan apakah dokumen ini dipakai.
