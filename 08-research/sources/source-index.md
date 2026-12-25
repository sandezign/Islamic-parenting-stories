---
id: RSC-001
title: Source Index
type: research
status: draft
version: 0.2.0
created: 2026-12-20
updated: 2026-12-25
owner: founder
tags:
  - research
  - sources
related:
  - EDT-001
  - CST-002
derived_from:
  - 99-archive/phase-docs/fase-2/fase-2-outline-5-cerita.md
  - 99-archive/phase-docs/fase-5/fase-5-laporan-tinjauan-mutu.md
evidence_status: verified-source
---

# RSC-001 — Source Index

> **Status: draf.** Disusun pada 20 Desember 2026 dari dokumen Fase 1–5 yang diarsipkan di `99-archive/phase-docs/`. Isi yang disalin tidak diubah maknanya. Belum disetujui founder sebagai baseline.

Daftar sumber yang pernah dibaca untuk lima cerita pilot. Cerita lain di katalog baru dicocokkan nomornya dengan indeks daring di Fase 1, belum dibaca teks lengkapnya (Fase 1, F2).

## 1. Fase 2

Saya membaca isi riwayat lewat ringkasan dan kutipan pendek dari halaman sunnah.com, hadithunlocked.com, dan HadeethEnc (versi Indonesia). Situs-situs ini tidak menampilkan teks lengkap secara utuh lewat alat saya. Karena itu, kutipan langsung dalam naskah Fase 3 akan memakai terjemahan Indonesia dari HadeethEnc atau terjemahan Kemenag, lalu dicek ulang kata per kata di Fase 5.

| Cerita | Sumber dibaca | Detail yang diperiksa | Catatan sisa |
|---|---|---|---|
| Pohon kurma | Bukhari 61, 72, 131; Muslim 2811 | "Paling muda", Abu Bakar & Umar diam, ucapan Umar | Penjelasan kemiripan muslim dan kurma diberi label sebagai penjelasan ulama |
| Anjing haus | Bukhari 2363; HadeethEnc (Indonesia) | Sepatu kulit, "setiap makhluk hidup ada pahala" | — |
| Adab makan | Bukhari 5376; HadeethEnc (Indonesia) | Tiga adab dan konsistensi Umar | Doa jika lupa bismillah dicek di Fase 5 |
| Gandum basah | Muslim 102 | "Terkena hujan", "letakkan di atas" | — |
| Hajar & Zamzam | Bukhari 3364; QS 14:37 | Tujuh kali, ucapan Hajar, tumit/sayap malaikat, sabda tentang sa'i & Zamzam | Bunyi terjemahan Kemenag QS 14:37 dan 3:173 dicek ulang di Fase 5 |

## 2. Fase 5

- Qur'an Kemenag: quran.kemenag.go.id (QS 14:37, QS 3:173, QS 20:114)
- sunnah.com: Bukhari 61, 62, 72, 131, 2363, 3364, 5376, 5377; Muslim 102, 2811e; Abu Dawud 3767; Tirmidzi 1858
- hadithunlocked.com: Bukhari 5378
- HadeethEnc: no. 10100 (Indonesia), no. 58120 (Inggris)
- hadithanswers.com: penilaian doa lupa bismillah

## 3. Pemetaan kisah Al-Qur'an (RSC-002)

- 2026-12-20: nomor surah dan ayat di `quran-stories-mapping.md` dicocokkan dengan terjemahan Indonesia (edisi `id.indonesian`) dari `api.alquran.cloud`. Yang diperiksa: ayat awal dan akhir tiap rentang dan ayat kunci. Teks Arab dan terjemahan Kemenag di quran.kemenag.go.id belum dibaca ulang.

## 4. P1-S04 (2026-12-22)


| ID cerita | Rujukan | Situs atau terbitan yang dibaca | Tanggal baca | Bagian yang diperiksa |
|---|---|---|---|---|
| P1-S04 | QS. Luqman [31]: 12–19 | `equran.id/api/v2/surat/31` (terjemahan Indonesia dan teks Arab; halaman API menyatakan sumber data Ayat Al-Quran: Kementerian Agama RI, tidak menyebut sumber terjemahan secara eksplisit). **VO** (DEC-023). Dibaca lewat curl GET, JSON apa adanya. | 2026-12-22 | Ayat 12–19 dibaca ayat per ayat; terjemahan Kemenag via equran.id belum dicek manusia di `quran.kemenag.go.id` (ayat 12 dan 16 diusulkan) |
| P1-S04 | QS. Luqman [31]: 12–19 (teks Arab) | `api.quran.com/api/v4/quran/verses/uthmani?chapter_number=31` dan `api.alquran.cloud/v1/surah/31/quran-uthmani` | 2026-12-22 | Teks Arab ayat 12–19. Cocok antar tiga sumber (equran.id memakai ortografi Indonesia; setelah dinormalkan rangka huruf sama). Terjemahan dari dua situs ini tidak dibaca dan tidak dipakai. |
| P1-S04 | Tafsir QS. Luqman [31]: 12–19 | `equran.id/api/v2/tafsir/31` (sumber kitab tafsir tidak disebut di respons) | 2026-12-22 | Ayat 12–19. Dipakai hanya untuk catatan status Luqman (bukan nabi, pendapat kebanyakan ulama; riwayat asal-usul saling bertentangan). Semua hadis dan atsar di dalamnya **PV**, tidak diperiksa ke kitab hadis. Tafsir ayat 18 dan 19 identik di respons. |
| P1-S04 | `quran.kemenag.go.id` | Tidak dicoba di sesi ini | n/a | OD-24: teks dimuat lewat JavaScript dan API menolak. Cek manusia atas ayat 12 dan 16 diperlukan sebelum kutipan masuk naskah. |

## 5. Cara menambah entri

Untuk setiap cerita baru, catat: ID cerita, sumber (perawi dan nomor, atau surah dan ayat), situs atau terbitan yang dibaca, tanggal baca, dan bagian yang diperiksa.
