---
id: GOV-014
title: Pre-Mortem Alur Produksi
type: governance
status: draft
version: 0.2.0
created: 2026-12-21
updated: 2026-12-21
owner: founder
tags:
  - governance
  - risk
  - workflow
related:
  - PRD-001
  - GOV-005
  - CST-004
derived_from: []
evidence_status: recommendation
---

# Pre-Mortem: alur produksi dan target Ramadan 2027

Andaikan sekarang akhir Ramadan 2027 dan tidak ada video yang terbit, atau yang terbit harus ditarik. Apa sebabnya?

**Yang diperiksa:** `/riset` (baru) → `/pilih` (baru) → `/cerita` → `/storyboard` → `/tinjauan-ulama` (baru) → `/produksi` → `/unggah` (baru) → `/evaluasi` (baru).

**Penyusun:** AI. Penilaian peluang dan dampak adalah perkiraan, bukan data. Tanggal awal Ramadan (sekitar 8 Februari 2027) adalah perkiraan kalender dan menunggu penetapan resmi. Jarak dari hari ini sekitar 7 minggu.

## Pembaruan 21 Desember 2026

Founder memutuskan tinjauan ulama opsional (DEC-027). Risiko 1 dan 2, hal 1 dan 4 yang belum dibicarakan, batas 4 Jan dan 18 Jan, dan batas tidak jadi tidak berlaku lagi sebagai penghambat. Risiko 3 menjadi pertanyaan yang boleh ditanyakan langsung. Isi di bawah adalah penilaian sebelum keputusan itu.

## Kesimpulan

**Belum siap jalan.** Hambatan utamanya bukan alurnya, tetapi belum adanya peninjau agama. Lima cerita pilot sudah `editorial-reviewed`. Dengan ritme usulan (Senin cerita, Kamis pertanyaan), lima cerita cukup untuk mengisi Ramadan. Cerita baru tidak diperlukan sebelum itu.

Ringkasan: 6 risiko nyata yang menghambat, 4 ditangani setelah terbit, 2 dipantau, 3 terlihat besar tetapi terkendali, 4 hal yang belum dibicarakan.

## Risiko yang menghambat terbit

| # | Risiko | Peluang | Dampak | Penanganan | Pemilik | Batas |
|---|---|---|---|---|---|---|
| 1 | Peninjau agama belum ada (OD-04). `/produksi` terkunci, `scholar_review` kosong di semua cerita. | Tinggi | Tidak ada yang terbit | Tentukan 2 calon, hubungi, sepakati waktu balasan | Founder | 4 Jan |
| 2 | `/tinjauan-ulama` diperlakukan sebagai tahap biasa di urutan 5, padahal waktunya di luar kendali. | Tinggi | Jadwal habis menunggu | Kirim paket lima cerita pilot sekaligus, jangan satu per satu | Agent menyiapkan, founder mengirim | 4 Jan |
| 3 | Peninjau menolak cara menggambar sahabat (belum ditanyakan, DEC-024), sehingga storyboard digambar ulang. Zamzam sudah dianimasikan sebelum ditinjau. | Sedang | Ulang gambar, gerak, dan suara | Jadikan pertanyaan pertama di paket, dengan contoh gambar | Founder | 4 Jan |
| 4 | Membangun lima perintah baru memakan waktu yang dibutuhkan untuk konten. | Tinggi | Alur rapi, konten belum siap | Sebelum Ramadan hanya buat `/tinjauan-ulama`. `/unggah` cukup memakai `publishing-checklist.md`. Sisanya sesudah Ramadan | Founder | Sekarang |
| 5 | Storyboard belum disetujui tertulis (menurut catatan 20 Des, pohon kurma dan sepatu). Dua cerita lain di lima pilot belum punya folder di `09-video/`. | Sedang | Gerbang `/produksi` tidak terbuka | Setujui atau revisi storyboard yang ada, buat dua sisanya | Founder dan agent | 11 Jan |
| 6 | Akun tayang, nama, dan sampul belum siap (OD-01, OD-02). Di repository tidak ada catatan akunnya. | Sedang | Video jadi tetapi tidak bisa terbit rapi | Pakai nama seri *Satu Kisah, Satu Kebaikan* dulu, siapkan akun | Founder | 18 Jan |

## Ditangani setelah terbit pertama

| # | Risiko | Peluang | Dampak | Penanganan | Pemilik |
|---|---|---|---|---|---|
| 7 | Satu orang menjadi penentu di semua pemberhentian, persetujuan menumpuk. | Tinggi | Jadwal meleset | Satu waktu tetap per minggu untuk semua persetujuan | Founder |
| 8 | MP4 dan `_simpanan/` hanya ada di laptop. | Rendah | Video hilang | Cadangkan ke drive setiap selesai produksi. Lakukan sekarang untuk Zamzam | Founder |
| 9 | Ritme Senin dan Kamis butuh dua video per minggu, sementara alur hanya menghasilkan video cerita. | Sedang | Kamis kosong | Tentukan format pendek pertanyaan, atau turunkan ke satu video per minggu | Founder |
| 10 | `/evaluasi` tidak punya angka yang bisa dipakai pada minggu-minggu awal (OD-03, OD-12). | Tinggi | Pilihan judul tetap tebakan | Mulai dari tabel manual mingguan seperti di `success-metrics.md` | Founder |

## Dipantau

| # | Risiko | Pemicu untuk bertindak |
|---|---|---|
| 11 | Video terlalu panjang. Zamzam 117 detik, usulan ritme 60–90 detik. | Sebagian besar penonton berhenti sebelum akhir cerita |
| 12 | Audiens bertanya soal sumber atau mengoreksi isi. | Satu koreksi keaslian: tahan unggahan cerita itu dan kembalikan ke tinjauan |

## Terlihat besar, tetapi terkendali

| Kekhawatiran | Mengapa terkendali | Menjadi nyata bila |
|---|---|---|
| Kurang cerita untuk Ramadan | Lima pilot cukup | Targetnya dinaikkan menjadi tayang tiap hari |
| Kualitas pemeriksaan naskah dan gambar | Sudah ada pemeriksa terpisah dan gerbang berhenti | Temuan agent dianggap sebagai persetujuan |
| Belum ada riset pesaing dan orang tua | Tidak menahan terbit pilot | Klaim pembeda dipakai di caption atau profil (OD-11) |

## Hal yang belum dibicarakan

1. **Siapa sebenarnya ustaznya?** Proses tinjauan sudah lama terbuka. Pembuka obrolan: "Siapa dua orang yang bisa saya hubungi minggu ini?"
2. **Apakah menambah alur terasa lebih nyaman daripada mengirim karya untuk dinilai?** Pembuka: "Kalau hari ini hanya boleh satu pekerjaan, apakah itu mengirim paket ke ustaz?"
3. **Apakah Ramadan target yang wajib?** Bila tidak, tentukan sekarang supaya tidak terburu-buru. Bila ya, tetapkan batas tidak jadi (di bawah).
4. **Kalau ustaz tidak ada sampai batasnya, apa yang terjadi?** DEC-026 melarang produksi draf. Jawabannya seharusnya "tidak terbit dulu", dan itu perlu diterima dari awal.

## Jadwal mundur yang diusulkan

| Batas | Harus sudah |
|---|---|
| 4 Jan 2027 | Peninjau bersedia, paket lima cerita terkirim |
| 11 Jan | Semua storyboard pilot disetujui founder |
| 18 Jan | Hasil tinjauan diterima, akun siap |
| 25 Jan | Perbaikan selesai, minimal 3 cerita `approved` |
| 5 Feb | Minimal 3 video jadi dan lolos `publishing-checklist.md` |
| sekitar 8 Feb | Terbit pertama |

**Batas tidak jadi:** bila pada 18 Januari belum ada hasil tinjauan, lepas target Ramadan.

## Daftar cek lanjut atau berhenti

- [ ] Peninjau agama bersedia dan ada tanggal balasan
- [ ] Paket tinjauan lima cerita terkirim
- [ ] Storyboard pilot disetujui
- [ ] Akun tayang siap
- [ ] Cara menarik video yang sudah terbit ditetapkan
- [ ] Cadangan MP4 ada di luar laptop
