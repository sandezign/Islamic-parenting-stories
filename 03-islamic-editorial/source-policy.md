---
id: EDT-001
title: Source Policy
type: editorial
status: draft
version: 0.2.0
created: 2026-12-20
updated: 2026-12-21
owner: founder
tags:
  - editorial
  - islamic-authenticity
  - sources
related:
  - EDT-002
  - EDT-003
  - RSC-001
  - CST-002
derived_from:
  - handover Step 1 (bagian 5, DEC-003)
  - 99-archive/phase-docs/fase-1/fase-1-strategi-dan-katalog.md (kesepakatan dasar, Bagian A no. 4, label verifikasi Bagian C)
  - 99-archive/phase-docs/fase-5/fase-5-laporan-tinjauan-mutu.md (bagian 6)
evidence_status: strategy-decision
---

# EDT-001 — Source Policy

> **Status: draf.** Disusun pada 20 Desember 2026 dari handover dan dokumen Fase 1–5. Belum disetujui founder sebagai baseline.

**Prinsip utama:** ketepatan agama lebih penting daripada nilai hiburan. (Handover bagian 5)

## 1. Urutan sumber

| Urutan | Handover | Fase 1 (lebih rinci) |
|---|---|---|
| 1 | Al-Qur'an | Al-Qur'an |
| 2 | Hadis autentik dengan rujukan dan derajat terverifikasi | Sahih Bukhari dan Muslim |
| 3 | — | Kitab hadis lain dengan penilaian derajat yang jelas |
| 4 | — | Sirah klasik, diberi label |
| 5 | Tafsir ulama yang tepercaya, disebut sumbernya dan dibedakan dari teks utama | Penjelasan ulama |

Kedua daftar tidak bertentangan. Daftar Fase 1 dipakai sebagai rincian.

## 2. Kategori konten

| Kategori | Isi | Sumber yang diterima |
|---|---|---|
| A — Kisah Qur'ani | Peristiwa dan ajaran yang disebut dalam Al-Qur'an | Ayat. Tafsir hanya dengan label. |
| B — Kisah hadis sahih | Kisah yang didukung hadis sahih | Hadis sahih dengan nomor dan derajat. Hadis hasan sahih dan detail dari kitab lain: menunggu OD-14. |
| C — Fiksi sehari-hari | Cerita rekaan tentang situasi anak | Tidak butuh riwayat, tetapi ajaran agama di dalamnya tetap harus bersumber. Wajib diberi label fiksi. |

(DEC-003)

## 3. Terjemahan dan rujukan

- **Al-Qur'an:** terjemahan Kemenag RI, dikutip dari quran.kemenag.go.id. (DEC-007)
- **Penulisan ayat:** QS. Nama Surah [nomor]: ayat. Contoh: QS. Ṭāhā [20]: 114.
- **Hadis:** sebut perawi dan nomor, misalnya HR. Bukhari no. 3364.
- **Penomoran hadis:** Bukhari mengikuti Fath al-Bari, Muslim mengikuti Fu'ad Abdul Baqi, kitab Sunan mengikuti sunnah.com. Nomor bisa berbeda di terbitan lain, misalnya Abu Dawud 3767 tercatat 3761 di sebagian terbitan. (DEC-014)
- **Terjemahan hadis:** bila memakai terjemahan terbitan (misalnya HadeethEnc), sebut sumbernya. Bila diterjemahkan sendiri, tulis "terjemahan makna oleh penyusun". (Pelajaran dari temuan C, laporan Fase 5)
- **Fikih:** mazhab Syafi'i dan Majelis Tarjih Muhammadiyah. Bila keduanya berbeda, kedua pandangan disebutkan di catatan orang tua. Cerita tidak masuk ke detail khilafiyah. (DEC-008)

## 4. Label status verifikasi

| Label | Arti |
|---|---|
| VQ | Verified — Qur'an |
| VS | Verified — Sahih Hadith |
| VO | Verified — Other Reliable Source |
| PV | Pending Verification |

Label baru untuk Kategori C: `FICTION` (lihat skema metadata).

Kisah yang tidak bisa diverifikasi dengan cukup ditandai **PV** atau dikeluarkan. Jangan mengisi kekosongan dengan karangan. (Handover bagian 5)

## 5. Kewajiban untuk setiap kisah sejarah Islam

Dari handover bagian 5. Pemeriksaannya ada di `authenticity-checklist.md`.

1. Catat rujukan sumber.
2. Tentukan fakta yang secara tegas disebut sumber.
3. Pisahkan fakta teks dari tafsir ulama.
4. Bedakan kisah sejarah dari refleksi pendidikan masa kini.
5. Jangan mengarang dialog sejarah.
6. Jangan mengarang kejadian, emosi, latar, dan motif.
7. Jangan membuat visual ilustratif terkesan sebagai rekonstruksi sejarah.
8. Jangan menampilkan sosok nabi, istri nabi, dan malaikat (DEC-012). Sahabat dan tokoh umum mengikuti tabel di `illustration-guidelines.md` (DEC-024).
9. Jangan memakai detail mukjizat yang tidak bisa diverifikasi untuk menambah drama.

## 6. Cara membaca sumber

- Baca teks riwayatnya sendiri, bukan hanya indeks atau ringkasan. Di Fase 1, nomor hadis baru dicocokkan dengan indeks daring. Teks lengkap dibaca di Fase 2 dan dicek ulang kata per kata di Fase 5.
- Catat situs atau terbitan yang dibaca dan tanggalnya di `08-research/sources/source-index.md`.
- Bila derajat hadis diambil dari pihak kedua (bukan dibaca langsung dari penilai aslinya), tulis begitu. Contoh: penilaian at-Tirmidzi untuk Tirmidzi 1858 (laporan Fase 5 bagian 6 no. 1).

## 7. Kisah yang dikeluarkan

Daftar kisah populer yang dikeluarkan beserta alasannya ada di `04-content-strategy/story-catalog.md` bagian 3 (F4). Jangan memakai kisah di daftar itu tanpa verifikasi baru.

## 8. Peninjau

Tinjauan ulama bersifat opsional dan tidak menahan produksi atau terbit (DEC-027). Founder bertanya langsung bila perlu.

- tinjauan editorial dilakukan dengan `authenticity-checklist.md`,
- status `scholar-reviewed` hanya dipakai bila tinjauan benar dilakukan,
- materi publik tidak boleh menyebut konten "ditinjau ulama" tanpa tinjauan itu.

## 9. Kriteria penerimaan

- [ ] Urutan sumber, terjemahan, penomoran, dan rujukan fikih tercantum.
- [ ] Ketiga kategori konten dan sumber yang diterima didefinisikan.
- [ ] Kewajiban handover bagian 5 tercantum.
- [ ] Peran peninjau dan batas klaim tinjauan tercantum.
