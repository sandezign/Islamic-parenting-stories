---
id: CST-005
title: Katalog Kurikulum Tauhid dan Rukun Iman
type: content-strategy
status: draft
version: 0.2.0
created: 2026-12-20
updated: 2026-12-21
owner: founder
tags:
  - content
  - catalog
  - tauhid
  - rukun-iman
related:
  - CST-001
  - CST-002
  - CST-003
  - EDT-001
  - EDT-003
  - EDT-004
  - GOV-005
derived_from:
  - "Naskah 'Kurikulum Keluarga: Kisah-Kisah Al-Qur'an sebagai Pondasi Tauhid dan Rukun Iman untuk Anak Usia 6–10 Tahun', diserahkan founder pada 2026-12-20"
evidence_status: hypothesis
---

# CST-005 — Katalog Kurikulum Tauhid dan Rukun Iman

> **Status: draf.** Katalog 30 topik, terpisah dari `story-catalog.md` (CST-002) atas keputusan founder (DEC-025). Hanya daftar topik. Belum ada riset per kisah, outline, story card, atau naskah. Belum ditinjau ulama dan belum disetujui founder sebagai baseline.

**Asal dan status bukti.** Isi berasal dari naskah kurikulum yang diserahkan founder. Rujukan ayat belum dibaca ulang di repository ini dengan terjemahan Kemenag (DEC-007), jadi `evidence_status` diisi `hypothesis`, bukan `verified-source`. Setiap topik harus lolos verifikasi ayat dan `research.md` sebelum naik dari `idea` (lihat `content-lifecycle.md`). Rujukan hadis di naskah asal (Bukhari no. 74/3400 untuk Musa–Khidr, no. 5997 untuk kasih sayang kepada anak) belum dicocokkan dengan penomoran DEC-014. Bukhari no. 5997 hanya pelengkap gaya pengasuhan, bukan sumber topik mana pun.

## 1. Cara membaca katalog

### 1.1 Penanda kepastian bahan

| Penanda | Arti | Cara memakainya |
|---|---|---|
| **[Q]** | Disebut eksplisit oleh Al-Qur'an | Boleh diceritakan sebagai bunyi ayat |
| **[H]** | Rincian tambahan dari hadis sahih | Sebut perawi dan nomor |
| **[T]** | Penjelasan tafsir yang mapan, bukan bunyi ayat | Katakan "sebagian ahli tafsir menjelaskan…", jangan "Allah berfirman…" |
| **[P]** | Aplikasi pedagogis: tujuan, hook, pertanyaan, aplikasi sehari-hari | Rancangan belajar, bukan tafsir ayat |

Penanda ini mengikuti pemisahan 📜/💬 di `narrative-boundaries.md` (DEC-013). Kolom "Dasar" memuat [Q], [H], [T]. Kolom tujuan, hook, dan aplikasi adalah [P].

### 1.2 ID topik

ID memakai prefiks **KT-** (Kurikulum Tauhid), `KT-01` sampai `KT-30`, mengikuti nomor topik di naskah asal. ID tidak dipakai ulang. Bila nanti sebuah topik dijadikan folder cerita, namanya `KT-##-{slug}` di `06-stories/`. Prefiks ditambahkan di `naming-conventions.md`.

### 1.3 Label usia

| Label | Arti |
|---|---|
| **6–7** | Kedalaman bahasan paling cocok untuk anak 6–7 tahun. Termasuk audiens utama (DEC-002). |
| **8–10** | Kedalaman bahasan paling cocok untuk anak 8–10 tahun. Anak 8 tahun termasuk audiens utama, anak 9–10 tahun **belum** (OD-19). |

Label menunjukkan kedalaman bahasan, bukan larangan. Anak 6–7 tahun boleh mendengar topik berlabel 8–10 dengan pembahasan lebih sederhana. Sebaran: 15 topik berlabel 6–7, 15 topik berlabel 8–10.

DEC-002 (audiens 6–8 tahun) tidak diubah oleh katalog ini. Apakah audiens diperluas sampai 10 tahun adalah OD-19. Sampai diputuskan, topik berlabel 8–10 tetap boleh masuk daftar, tetapi tidak dijadwalkan di kalender editorial.

### 1.4 Lima fase kurikulum

Fase adalah label tambahan. Pilar P1–P6 tetap menjadi pengelompokan utama (CST-001, DEC-017).

| Fase | Nama | Topik |
|---|---|---|
| F1 | Mengenal Allah | KT-01 sampai KT-06 |
| F2 | Tauhid dan tawakal | KT-07 sampai KT-09 |
| F3 | Wahyu, malaikat, dan para rasul | KT-10 sampai KT-17 |
| F4 | Hati dan akhlak orang beriman | KT-18 sampai KT-27 |
| F5 | Qadar, akhirat, dan tanggung jawab hidup | KT-28 sampai KT-30 |

Naskah asal menyebut kelompok 1–6, 7–17, 18–27, dan 29–30. Batas F2/F3 dan penempatan KT-28 di F5 adalah penetapan penyusun katalog ini dan bisa diubah founder.

### 1.5 Tinjauan wajib

| Tanda | Arti |
|---|---|
| **U+K** | Perlu tinjauan child-safety sebelum outline ditulis; tinjauan ulama disarankan tetapi opsional (DEC-027). Ditandai sekarang, ditinjau ulang kemudian (keputusan founder, DEC-025). |
| **K** | Perlu tinjauan child-safety (`child-safety-guidelines.md`). |
| — | Hanya alur standar. |

Tinjauan ulama opsional untuk semua topik (DEC-027). Tanda U+K berarti ada persoalan khusus yang harus dibahas.

## 2. Ringkasan pemetaan

### 2.1 Tabel indeks

| ID | Judul | Usia | Pilar | Pilar 2 | Fase | Rukun iman utama | Sensitivitas | Tinjauan | Tumpang tindih |
|---|---|---|---|---|---|---|---|---|---|
| KT-01 | Siapa yang Mengajari Adam? | 6–7 | P5 | P6 | F1 | Allah, malaikat | rendah | — | — |
| KT-02 | Bintang, Bulan dan Matahari: Siapa Tuhan Sebenarnya? | 6–7 | P1 | — | F1 | Allah | rendah | — | cadangan F7 CST-002 |
| KT-03 | Ketika Ibrahim Menantang Berhala | 6–7 | P5 | — | F1 | Allah | sedang | K | **P5-S01** (sama ayat) |
| KT-04 | Kapal Nuh dan Ketaatan di Tengah Ejekan | 6–7 | P5 | P2 | F1 | Allah, rasul | **tinggi** | **U+K** | — |
| KT-05 | Doa Nabi Yunus dari Kegelapan | 6–7 | P1 | — | F1 | Allah | rendah | — | **P1-S03** (sama ayat) |
| KT-06 | Ayyub: Tetap Menghadap Allah Saat Sakit | 6–7 | P3 | — | F1 | Allah | rendah | — | **P3-S05** (sama kisah) |
| KT-07 | Seorang Ibu Melepaskan Bayinya ke Sungai | 6–7 | P1 | — | F2 | Allah, qadar | sedang | — | cadangan F7 CST-002 |
| KT-08 | Musa Berhadapan dengan Para Penyihir | 8–10 | P5 | — | F2 | Rasul | rendah | — | — |
| KT-09 | Di Depan Laut, Musa Berkata: Tuhanku Akan Membimbingku | 6–7 | P1 | — | F2 | Allah, qadar | rendah | — | — |
| KT-10 | Allah Memberi Musa Kitab Petunjuk | 8–10 | P5 | — | F3 | Kitab | rendah | — | — |
| KT-11 | Zakariya: Doa yang Sangat Pelan, tetapi Didengar Allah | 6–7 | P1 | P6 | F3 | Allah | rendah | — | sebagian **P1-S05** (tokoh sama, ayat berbeda) |
| KT-12 | Maryam dan Utusan dari Allah | 6–7 | P1 | — | F3 | Malaikat | sedang | — | sebagian **P1-S05** (tokoh Maryam) |
| KT-13 | Isa Lahir Tanpa Ayah, Apakah Itu Membuatnya Tuhan? | 8–10 | P1 | — | F3 | Rasul, Allah | sedang | **U+K** | — |
| KT-14 | Isa Melakukan Mukjizat, Dengan Izin Siapa? | 8–10 | P1 | — | F3 | Rasul, Allah | rendah | — | — |
| KT-15 | Dawud: Kemenangan Tidak Selalu Milik yang Terlihat Paling Kuat | 8–10 | P5 | — | F3 | Rasul | sedang | — | — |
| KT-16 | Seekor Semut Membuat Sulaiman Bersyukur | 6–7 | P6 | P1 | F3 | Rasul | rendah | — | **P6-S04** (ayat 27:18–19 termasuk di dalamnya) |
| KT-17 | Hudhud Membawa Kabar tentang Negeri yang Menyembah Matahari | 8–10 | P5 | — | F3 | Allah, rasul | rendah | — | — |
| KT-18 | Yusuf dan Mimpi yang Belum Dipahami | 6–7 | P3 | — | F4 | Qadar | sedang | K | sebagian **P3-S02** (kisah Yusuf, bagian berbeda) |
| KT-19 | Yusuf Memilih Allah ketika Tidak Ada Orang yang Melihat | 8–10 | P2 | — | F4 | Allah | sedang | — | — |
| KT-20 | Yusuf Memilih Memaafkan | 8–10 | P3 | P4 | F4 | Rasul, qadar | rendah | — | **P3-S02** (ayat 12:89–92 termasuk di dalamnya) |
| KT-21 | Luqman: Nasihat yang Dimulai dari Tauhid | 6–7 | P1 | P4 | F4 | Allah | rendah | — | **P1-S04** (sama ayat) |
| KT-22 | Pemuda Gua: Menjaga Iman ketika Lingkungan Berbeda | 8–10 | P5 | — | F4 | Hari akhir | sedang | — | — |
| KT-23 | Dua Pemilik Kebun: Apakah Harta Membuat Kita Aman? | 8–10 | P1 | P6 | F4 | Hari akhir, Allah | sedang | K | — |
| KT-24 | Qarun: Ketika "Aku Hebat karena Diriku Sendiri" Menjadi Bahaya | 8–10 | P5 | — | F4 | Hari akhir | **tinggi** | **U+K** | — |
| KT-25 | Pemilik Kebun yang Tidak Mau Berbagi | 6–7 | P4 | — | F4 | Allah | sedang | K | — |
| KT-26 | Pasukan Gajah dan Burung-Burung Kecil | 6–7 | P1 | — | F4 | Allah | sedang | K | — |
| KT-27 | Unta Kaum Tsamud dan Batas yang Tidak Boleh Dilanggar | 8–10 | P2 | — | F4 | Rasul | **tinggi** | **U+K** | — |
| KT-28 | Ibrahim dan Putranya: Taat dalam Ujian yang Sangat Berat | 8–10 | P3 | — | F5 | Allah, qadar | **tinggi** | **U+K** | — |
| KT-29 | Musa dan Hamba yang Diberi Ilmu | 8–10 | P5 | — | F5 | Qadar | **tinggi** | **U+K** | **P5-S05** (cakupan jauh lebih luas) |
| KT-30 | Empat Burung dan Pertanyaan Ibrahim tentang Kebangkitan | 8–10 | P5 | P6 | F5 | Hari akhir | sedang | K | — |

Pilar adalah penetapan penyusun katalog ini, berdasarkan nilai utama tiap kisah. Naskah asal tidak memakai P1–P6. Pilar 2 hanya diisi bila ada nilai kedua yang jelas.

### 2.2 Sebaran pilar

| Pilar | Jumlah topik utama | Topik |
|---|---|---|
| P1 — Iman & Cinta kepada Allah | 11 | KT-02, 05, 07, 09, 11, 12, 13, 14, 21, 23, 26 |
| P2 — Jujur & Amanah | 2 | KT-19, 27 |
| P3 — Sabar & Kelola Emosi | 4 | KT-06, 18, 20, 28 |
| P4 — Kasih Sayang & Hubungan | 1 | KT-25 |
| P5 — Berani & Semangat Belajar | 11 | KT-01, 03, 04, 08, 10, 15, 17, 22, 24, 29, 30 |
| P6 — Ibadah & Adab Harian | 1 | KT-16 |
| **Jumlah** | **30** | |

Sebaran sangat condong ke P1 dan P5, karena kurikulum ini disusun berdasarkan urutan pembentukan iman, bukan keseimbangan pilar. Aturan kalender (satu blok enam cerita memuat enam pilar berbeda, CST-001 bagian 4) tidak bisa dipenuhi dari katalog ini saja. Pilihan untuk kalender harus digabung dengan CST-002.

### 2.3 Tumpang tindih dengan katalog yang ada

Tidak ada topik yang sama dengan salah satu dari lima cerita pilot (P5-S04, P4-S02, P6-S01, P2-S02, P1-S01). Tumpang tindih hanya dengan baris lain di CST-002 dan dengan cadangan judul F7. Semua **ditandai, tidak dihapus** (keputusan founder, DEC-025). Rekomendasi penanganan ada di OD-20.

| Topik | Berhadapan dengan | Jenis | Catatan |
|---|---|---|---|
| KT-03 | P5-S01 *Kapak di Leher Berhala Besar* | Duplikat: QS. Al-Anbiya 21:51–70 sama | Beda sudut: KT-03 menekankan tauhid dan bantuan kepada selain Allah, P5-S01 menekankan keberanian dan berpikir kritis |
| KT-05 | P1-S03 *Doa dari Dalam Perut Ikan* | Duplikat: QS. 21:87–88 dan 37:139–148 sama | Beda sudut: KT-05 menekankan doa dan tauhid sebagai taubat |
| KT-06 | P3-S05 *Nabi yang Tetap Bersyukur Saat Sakit* | Duplikat kisah: Ayyub | P3-S05 membatasi diri pada inti Qur'ani dan membuang versi Israiliyyat (CST-002 F2). Batas yang sama berlaku di KT-06. |
| KT-16 | P6-S04 *Semut Kecil yang Didengar Nabi Sulaiman* | Duplikat: QS. An-Naml 27:18–19 termasuk di rentang 27:15–19 | KT-16 menambah ayat 15–17 |
| KT-20 | P3-S02 *"Hari Ini Tak Ada Celaan"* | Duplikat sebagian: QS. 12:89–92 termasuk di rentang 12:88–100 | KT-20 mencakup pertemuan kembali keluarga |
| KT-21 | P1-S04 *Nasihat Ayah yang Bijak* | Duplikat: QS. Luqman 31:12–19 sama | Beda sudut: KT-21 menempatkan Luqman sebagai tauhid yang berbuah akhlak |
| KT-29 | P5-S05 *Perjalanan Nabi Musa Mencari Ilmu* | Tumpang tindih, **bentrok batas usia** | P5-S05 sengaja dibatasi pada QS. 18:60–70 karena ayat 74–81 (Khidr membunuh seorang anak) dinilai tidak cocok untuk 6–8 (CST-002 F3). KT-29 mencakup 18:60–82. Lihat OD-21. |
| KT-11, KT-12 | P1-S05 *Buah-buahan di Mihrab Maryam* | Tokoh sama, ayat berbeda (3:37 melawan 19:2–15 dan 19:16–21) | Tidak duplikat. Disebut agar outline tidak mengulang. |
| KT-18 | P3-S02 | Tokoh sama, bagian kisah berbeda (12:4–18 melawan 12:89–92) | Tidak duplikat |
| KT-02, KT-07 | Cadangan F7 CST-002 (Ibrahim dan bintang 6:74–79, ibu Musa 28:7–13) | Cadangan judul yang sekarang resmi masuk | Daftar F7 di CST-002 tidak diubah |

Satu catatan penomoran: naskah asal menyebut Bukhari no. 74/3400 untuk Musa–Khidr, sedangkan P5-S05 memakai Bukhari no. 122. Selaraskan dengan DEC-014 saat KT-29 diriset.

## 3. Katalog per fase

Kolom "Dasar" memuat [Q], [H], [T]. Kolom tujuan, hook, dan aplikasi adalah [P].

### F1 — Mengenal Allah (KT-01 sampai KT-06)

| ID | Judul | Usia | Dasar | Tujuan iman/tauhid [P] | Hook dan pertanyaan reflektif [P] | Aplikasi sehari-hari [P] |
|---|---|---|---|---|---|---|
| KT-01 | **Siapa yang Mengajari Adam?** | 6–7 | **[Q]** Allah memberitahu malaikat tentang penciptaan manusia, mengajari Adam nama-nama, dan malaikat mengakui bahwa pengetahuan mereka hanya yang Allah ajarkan. Al-Baqarah 2:30–33. | Mengenal Allah sebagai **Al-'Alim**, sumber seluruh ilmu. Pengantar iman kepada malaikat. | "Kalau malaikat saja berkata, 'Kami hanya tahu apa yang Allah ajarkan,' dari mana kepintaran kita berasal?" | Sebelum belajar ucapkan basmalah. Setelah memahami sesuatu katakan *alhamdulillah*. Biasakan anak berani berkata "aku belum tahu". |
| KT-02 | **Bintang, Bulan dan Matahari: Siapa Tuhan Sebenarnya?** | 6–7 | **[Q]** Ibrahim diperlihatkan kerajaan langit dan bumi. Rangkaian bintang, bulan dan matahari berujung pada penolakan terhadap menjadikan sesuatu yang terbenam sebagai Tuhan. Al-An'am 6:74–83. | Tauhid: ciptaan yang indah bukan Tuhan. Keindahan alam mengantar kepada Pencipta. | "Matahari sangat besar. Mengapa Ibrahim tetap tidak menyembahnya?" | Saat melihat langit atau hujan, latihan "lihat ciptaan → ingat Pencipta", bukan sekadar mengagumi objeknya. |
| KT-03 | **Ketika Ibrahim Menantang Berhala** | 6–7 | **[Q]** Ibrahim mempertanyakan penyembahan patung, berargumentasi dengan kaumnya, lalu Allah memerintahkan api menjadi dingin dan keselamatan baginya. Al-Anbiya 21:51–70. | Allah saja yang disembah. Keberanian mempertahankan kebenaran. Allah berkuasa atas sebab-sebab alam. | "Kalau patung tidak bisa menolong dirinya sendiri, mengapa manusia meminta pertolongan kepadanya?" | Bedakan "meminta bantuan manusia pada hal yang mampu dilakukan" dengan doa dan ibadah yang ditujukan hanya kepada Allah. |
| KT-04 | **Kapal Nuh dan Ketaatan di Tengah Ejekan** | 6–7 | **[Q]** Nuh menyeru kaumnya agar hanya menyembah Allah. Kisah kemudian mencakup pembuatan bahtera dan banjir. Hud 11:25–49. | Tauhid, istiqamah dan ketaatan walaupun tidak populer. | "Kalau semua orang menertawakan kita, apakah yang benar otomatis menjadi salah?" | Anak berlatih memilih kejujuran walau teman mengajak berbohong atau curang. |
| KT-05 | **Doa Nabi Yunus dari Kegelapan** | 6–7 | **[Q]** Yunus ditelan ikan besar. Dalam kegelapan ia mentauhidkan Allah dan mengakui kesalahannya, lalu Allah menyelamatkannya. Al-Anbiya 21:87–88. As-Saffat 37:139–148. | Allah mendengar doa di mana pun. Taubat mengandung tauhid, tasbih dan pengakuan salah. | "Kalau tidak ada satu manusia pun yang bisa mendengar Yunus, siapa yang masih mendengarnya?" | Saat melakukan kesalahan: berhenti, akui, minta maaf kepada manusia jika perlu, lalu berdoa kepada Allah. |
| KT-06 | **Ayyub: Tetap Menghadap Allah Saat Sakit** | 6–7 | **[Q]** Ayyub mengadukan penderitaannya kepada Allah dan Allah memberinya jalan kesembuhan. Sad 38:41–44. | Sabar bukan berarti tidak boleh mengeluh kepada Allah. Allah tempat berharap ketika sakit dan sulit. | "Apakah orang sabar boleh berkata kepada Allah bahwa ia sedang sakit dan sedih?" | Saat sakit, gabungkan doa, pengobatan dan sikap sabar. Hindari mengatakan bahwa sakit pasti berarti Allah marah. |

### F2 — Tauhid dan tawakal (KT-07 sampai KT-09)

| ID | Judul | Usia | Dasar | Tujuan iman/tauhid [P] | Hook dan pertanyaan reflektif [P] | Aplikasi sehari-hari [P] |
|---|---|---|---|---|---|---|
| KT-07 | **Seorang Ibu Melepaskan Bayinya ke Sungai** | 6–7 | **[Q]** Allah memberi petunjuk kepada ibu Musa agar menyusui Musa lalu meletakkannya di sungai ketika khawatir, sambil menjanjikan bahwa Musa akan dikembalikan kepadanya. Kemudian janji itu terpenuhi. Al-Qasas 28:7–13. | Tawakal berarti percaya kepada Allah sambil melakukan langkah yang diperintahkan dan masuk akal. | "Bagaimana seorang ibu bisa melakukan sesuatu yang begitu berat ketika Allah menjanjikan akan menjaga anaknya?" | Saat takut menghadapi sekolah, ujian atau dokter: lakukan persiapan, berdoa, lalu serahkan hasil kepada Allah. |
| KT-08 | **Musa Berhadapan dengan Para Penyihir** | 8–10 | **[Q]** Musa datang sebagai rasul Allah dengan tanda-tanda-Nya. Para penyihir akhirnya mengakui kebenaran dan beriman. Al-A'raf 7:103–126. | Mukjizat adalah tanda dari Allah, bukan "sihir yang lebih hebat". Kebenaran dapat mengubah orang yang sebelumnya menjadi lawan. | "Mengapa orang-orang yang paling paham sihir justru menjadi orang yang paling cepat menyadari bahwa apa yang mereka lihat bukan sihir biasa?" | Belajar membedakan bukti dari sekadar klaim. Ketika menemukan kebenaran, berani mengubah pendapat. |
| KT-09 | **Di Depan Laut, Musa Berkata: Tuhanku Akan Membimbingku** | 6–7 | **[Q]** Fir'aun dan pasukannya mengejar Musa dan kaumnya. Allah kemudian menyelamatkan Musa dan pengikutnya. Asy-Syu'ara 26:60–68. | Tawakal ketika jalan keluar belum terlihat. Allah tidak terbatas oleh perhitungan manusia. | "Kalau di depan ada laut dan di belakang ada pasukan, apakah itu berarti benar-benar tidak ada jalan?" | Ketika anak berkata "tidak mungkin", ajak memisahkan: apa yang bisa kita lakukan, dan apa yang kita serahkan kepada Allah. |

### F3 — Wahyu, malaikat, dan para rasul (KT-10 sampai KT-17)

| ID | Judul | Usia | Dasar | Tujuan iman/tauhid [P] | Hook dan pertanyaan reflektif [P] | Aplikasi sehari-hari [P] |
|---|---|---|---|---|---|---|
| KT-10 | **Allah Memberi Musa Kitab Petunjuk** | 8–10 | **[Q]** Allah menyatakan bahwa Musa diberi *al-Kitab* dan *al-Furqan* agar manusia memperoleh petunjuk. Al-A'raf juga menyebut lembaran-lembaran yang diberikan kepada Musa. Al-Baqarah 2:53. Al-A'raf 7:144–145. | Rukun iman kepada kitab-kitab Allah: wahyu menjadi ukuran benar-salah, bukan sekadar perasaan manusia. | "Kalau setiap orang membuat aturan benar-salah sendiri, bagaimana kita tahu mana petunjuk dari Allah?" | Biasakan mencari jawaban agama dari Al-Qur'an dan Sunnah yang sahih, bukan dari video viral atau "katanya". |
| KT-11 | **Zakariya: Doa yang Sangat Pelan, tetapi Didengar Allah** | 6–7 | **[Q]** Zakariya berdoa kepada Allah secara tersembunyi. Allah kemudian memberinya kabar gembira tentang Yahya. Maryam 19:2–15. | Allah mendengar doa bahkan tanpa suara keras. Harapan kepada Allah tidak bergantung pada kelihatannya mudah atau sulit. | "Kalau Zakariya berdoa sangat pelan, bagaimana Allah mendengarnya?" | Buat "doa pribadi" antara anak dan Allah untuk satu hal baik yang ingin ia minta secara rutin. |
| KT-12 | **Maryam dan Utusan dari Allah** | 6–7 | **[Q]** Maryam didatangi utusan Allah yang tampil dalam rupa manusia. Al-Qur'an menyebutnya sebagai *ruh Kami*, dan di ayat lain malaikat membawa kabar tentang Isa. Maryam 19:16–21. Ali 'Imran 3:45. | Pengantar iman kepada malaikat: mereka adalah makhluk dan utusan Allah, bukan objek ibadah. | "Mengapa malaikat menyampaikan pesan Allah tetapi tidak pernah meminta disembah?" | Anak belajar: kita mencintai malaikat karena mereka taat kepada Allah, tetapi doa tetap hanya kepada Allah. |
| KT-13 | **Isa Lahir Tanpa Ayah. Apakah Itu Membuatnya Tuhan?** | 8–10 | **[Q]** Al-Qur'an menceritakan kelahiran Isa dari Maryam tanpa ayah dan menyebut Isa sebagai hamba Allah serta nabi. Maryam 19:16–36. | Mengimani Isa sebagai rasul Allah. Kekuasaan Allah menciptakan tidak menjadikan ciptaan sebagai Tuhan. | "Kalau Allah dapat menciptakan Isa tanpa ayah, siapa sebenarnya yang lebih besar: Isa atau Allah yang menciptakannya?" | Latihan membedakan "mukjizat seorang nabi" dan "kekuasaan Allah yang memberi mukjizat". |
| KT-14 | **Isa Melakukan Mukjizat. Dengan Izin Siapa?** | 8–10 | **[Q]** Isa menyebut berbagai mukjizat sebagai tanda, berulang kali dengan frasa "dengan izin Allah". Ia juga menyeru agar menyembah Allah, Tuhannya dan Tuhan manusia. Ali 'Imran 3:49–51. | Para nabi tidak memiliki kuasa ilahi independen. Mukjizat terjadi dengan izin Allah. | "Mengapa Al-Qur'an berulang kali mengatakan 'dengan izin Allah' ketika menceritakan mukjizat Isa?" | Ketika kagum pada kemampuan seseorang, biasakan mengatakan bahwa bakat, ilmu dan kekuatan adalah pemberian Allah. |
| KT-15 | **Dawud: Kemenangan Tidak Selalu Milik yang Terlihat Paling Kuat** | 8–10 | **[Q]** Dalam kisah Talut dan pasukannya, kelompok kecil berdoa meminta kesabaran dan pertolongan. Dawud kemudian membunuh Jalut dan Allah memberinya kerajaan dan hikmah. Al-Baqarah 2:246–251. | Kekuatan sejati tidak hanya dihitung dari jumlah atau ukuran. Keberanian harus disertai doa dan ketaatan. | "Apakah kelompok yang lebih banyak selalu menang?" | Dalam tantangan: siapkan kemampuan, jangan sombong karena keunggulan, jangan putus asa karena merasa kecil. |
| KT-16 | **Seekor Semut Membuat Sulaiman Bersyukur** | 6–7 | **[Q]** Sulaiman mendengar peringatan seekor semut, tersenyum, lalu berdoa agar dapat mensyukuri nikmat Allah. An-Naml 27:15–19. | Nikmat luar biasa seharusnya melahirkan syukur, bukan kesombongan. | "Mengapa seorang raja besar justru belajar bersyukur ketika mendengar seekor semut?" | Setiap hari anak menyebut satu nikmat lalu satu cara memakai nikmat itu untuk kebaikan. |
| KT-17 | **Hudhud Membawa Kabar tentang Negeri yang Menyembah Matahari** | 8–10 | **[Q]** Hudhud melaporkan kepada Sulaiman bahwa sebuah kaum bersujud kepada matahari. Rangkaian kisah berakhir dengan sang ratu menyatakan ketundukan kepada Allah, Tuhan seluruh alam. An-Naml 27:20–44. | Tauhid dapat dipahami melalui tanda-tanda Allah. Kedudukan, kerajaan dan teknologi tidak menggantikan kebutuhan kepada petunjuk. | "Bagaimana mungkin sebuah negeri yang begitu maju masih salah tentang siapa yang layak disembah?" | Anak belajar bahwa "banyak orang melakukannya" dan "orang itu pintar" bukan bukti bahwa suatu keyakinan benar. |

### F4 — Hati dan akhlak orang beriman (KT-18 sampai KT-27)

| ID | Judul | Usia | Dasar | Tujuan iman/tauhid [P] | Hook dan pertanyaan reflektif [P] | Aplikasi sehari-hari [P] |
|---|---|---|---|---|---|---|
| KT-18 | **Yusuf dan Mimpi yang Belum Dipahami** | 6–7 | **[Q]** Yusuf menceritakan mimpi kepada ayahnya. Kemudian rangkaian peristiwa membawa Yusuf menghadapi kecemburuan saudara-saudaranya dan dimasukkan ke sumur. Yusuf 12:4–18. | Kita tidak selalu mengerti apa yang sedang Allah atur. Kecemburuan dapat mendorong perbuatan buruk. | "Kalau Yusuf berada di dasar sumur, apakah cerita hidupnya sebenarnya sudah 'hancur'?" | Saat sesuatu tidak berjalan sesuai rencana, anak berlatih berkata: "Aku belum tahu bagaimana akhirnya." |
| KT-19 | **Yusuf Memilih Allah ketika Tidak Ada Orang yang Melihat** | 8–10 | **[Q]** Yusuf menghadapi ajakan kepada perbuatan tidak pantas dan memilih berlindung kepada Allah. Allah menyebutnya sebagai hamba yang dipilih. Yusuf 12:23–35. | Ihsan dan muraqabah: Allah mengetahui pilihan kita ketika manusia tidak melihat. | "Apa yang membuat Yusuf tetap berkata tidak ketika pintu sudah tertutup?" | Cocok untuk mengajarkan integritas digital: tidak melihat, menulis atau membuka sesuatu yang dilarang hanya karena orang tua tidak melihat. |
| KT-20 | **Yusuf Memilih Memaafkan** | 8–10 | **[Q]** Di akhir kisah Yusuf, saudara-saudaranya kembali kepadanya dalam keadaan membutuhkan. Yusuf mengungkapkan identitasnya dan keluarga dipertemukan kembali. Yusuf 12:88–100. | Iman tidak berhenti pada "Allah menolongku". Pertolongan Allah seharusnya melahirkan kemurahan hati dan pengampunan. | "Kalau kamu sudah menjadi kuat, apa yang akan kamu lakukan kepada orang yang dahulu menyakitimu?" | Bedakan memaafkan dari membiarkan kezaliman berulang. Ajarkan meminta bantuan orang dewasa ketika ada perundungan. |
| KT-21 | **Luqman: Nasihat yang Dimulai dari Tauhid** | 6–7 | **[Q]** Luqman menasihati anaknya tentang syukur, larangan syirik, bakti kepada orang tua, kesadaran bahwa Allah mengetahui perbuatan sekecil apa pun, salat dan akhlak. Luqman 31:12–19. **[T]** Mayoritas ulama dalam tafsir memandang Luqman sebagai hamba saleh, bukan nabi. | Menunjukkan bahwa tauhid berbuah menjadi ibadah dan akhlak. | "Mengapa Luqman membicarakan cara berjalan dan cara berbicara setelah mengajarkan tauhid?" | Pilih satu "amal tauhid" per pekan: salat tepat waktu, berbicara lembut, membantu orang tua, tidak sombong. |
| KT-22 | **Pemuda Gua: Menjaga Iman ketika Lingkungan Berbeda** | 8–10 | **[Q]** Sejumlah pemuda berlindung di gua dan berdoa meminta rahmat dan petunjuk. Allah menidurkan mereka selama bertahun-tahun dan membangunkan mereka kembali. Al-Kahf 18:9–26. | Teguh dalam iman, doa saat tertekan, dan pengantar konkret kepada kemampuan Allah membangkitkan manusia. | "Bagaimana rasanya menjadi anak muda yang keyakinannya berbeda dari lingkungan di sekitarnya?" | Latih kalimat sederhana untuk tekanan teman sebaya: "Aku tidak ikut, itu tidak sesuai yang aku yakini." |
| KT-23 | **Dua Pemilik Kebun: Apakah Harta Membuat Kita Aman?** | 8–10 | **[Q]** Perumpamaan dua pemilik kebun menggambarkan seorang pemilik yang membanggakan kekayaan dan meragukan akhirat, sementara temannya menegaskan tauhid. Al-Kahf 18:32–44. | Rezeki adalah pemberian, bukan bukti seseorang lebih dicintai Allah. Kekayaan tidak menjamin keamanan. | "Kalau kebun seseorang sangat subur hari ini, apakah itu berarti ia bisa menjamin kebun itu tetap ada besok?" | Ketika mendapat hadiah atau nilai tinggi, ubah "aku hebat" menjadi "alhamdulillah; sekarang bagaimana nikmat ini dipakai baik?" |
| KT-24 | **Qarun: Ketika "Aku Hebat karena Diriku Sendiri" Menjadi Bahaya** | 8–10 | **[Q]** Qarun memiliki kekayaan besar, bersikap melampaui batas, dan menghubungkan keberhasilannya dengan pengetahuan dirinya. Akhirnya ia dan rumahnya ditelan bumi. Al-Qasas 28:76–82. | Menolak kesombongan dan ilusi bahwa keberhasilan sepenuhnya hasil diri sendiri. | "Apa bedanya berkata 'aku belajar keras' dengan berkata 'semua ini cuma karena aku'?" | Anak belajar formula: usaha → syukur → berbagi, bukan usaha → sombong. |
| KT-25 | **Pemilik Kebun yang Tidak Mau Berbagi** | 6–7 | **[Q]** Pemilik-pemilik kebun berencana memanen tanpa memberi bagian kepada orang miskin. Kebun mereka mengalami kehancuran dan mereka kemudian menyadari kesalahan. Al-Qalam 68:17–33. | Rezeki berasal dari Allah dan membawa tanggung jawab sosial. | "Mengapa orang yang punya banyak justru bisa menjadi orang yang merasa tidak punya cukup untuk berbagi?" | Sisihkan sebagian uang hadiah atau makanan untuk berbagi. Orang tua tidak memaksa jumlah besar, tetapi membangun kebiasaan memberi. |
| KT-26 | **Pasukan Gajah dan Burung-Burung Kecil** | 6–7 | **[Q]** Surah Al-Fil menyebut pasukan bergajah, rencana mereka yang digagalkan Allah, dan burung berkelompok yang melempari mereka dengan batu. Al-Fil 105:1–5. | Kekuasaan Allah tidak bergantung pada besar-kecilnya sarana. Kekuatan manusia terbatas. | "Siapa yang kelihatannya lebih kuat: pasukan bergajah atau burung-burung kecil?" | Ketika takut kepada orang yang lebih kuat, ajarkan mencari perlindungan yang benar, yaitu orang tua atau guru untuk masalah nyata dan doa kepada Allah, bukan membalas sendiri. |
| KT-27 | **Unta Kaum Tsamud dan Batas yang Tidak Boleh Dilanggar** | 8–10 | **[Q]** Kaum Tsamud mendustakan rasul mereka. Mereka diperingatkan agar tidak mengganggu unta Allah dan hak minumnya, tetapi melanggar larangan itu dan menerima hukuman. Asy-Syams 91:11–15. | Takut kepada Allah secara sehat: perintah Allah memiliki konsekuensi dan kesombongan dapat membuat manusia melampaui batas. | "Mengapa sebuah aturan yang kelihatannya sederhana, yaitu jangan ganggu unta itu, menjadi ujian besar?" | Ajarkan bahwa amanah kecil tetap amanah: mengembalikan barang, tidak merusak milik orang, menaati batas yang jelas. |

### F5 — Qadar, akhirat, dan tanggung jawab hidup (KT-28 sampai KT-30)

| ID | Judul | Usia | Dasar | Tujuan iman/tauhid [P] | Hook dan pertanyaan reflektif [P] | Aplikasi sehari-hari [P] |
|---|---|---|---|---|---|---|
| KT-28 | **Ibrahim dan Putranya: Taat dalam Ujian yang Sangat Berat** | 8–10 | **[Q]** Ibrahim mendapat seorang putra yang penyabar. Ketika anak itu telah cukup besar untuk bekerja bersamanya, Ibrahim menceritakan mimpi tentang penyembelihan dan sang anak menyatakan kesediaan taat. Allah kemudian menebusnya. As-Saffat 37:99–111. **Catatan ketelitian:** putra tersebut **tidak disebut namanya dalam rangkaian ayat ini**. Karena itu jangan mengatakan "Al-Qur'an menyebut namanya Ismail". | Ketaatan kepada Allah, kepercayaan, dan bahwa Allah tidak membutuhkan darah atau penderitaan manusia. | "Mengapa ujian itu berhenti dan Allah menyediakan tebusan?" | Untuk anak, fokuskan pada kepercayaan dan ketaatan, **bukan detail visual penyembelihan**. Hubungkan dengan "taat saat sulit": salat, berkata jujur, meninggalkan yang haram. |
| KT-29 | **Musa dan Hamba yang Diberi Ilmu: Mengapa Kita Tidak Memahami Semua yang Terjadi?** | 8–10 | **[Q]** Musa bepergian untuk belajar dari seorang hamba yang Allah beri rahmat dan ilmu. Tiga kejadian yang tampak membingungkan baru dijelaskan di akhir. Al-Kahf 18:60–82. **[H]** Hadis sahih mengidentifikasi hamba itu sebagai Al-Khidr. | Kerendahan hati dalam ilmu dan pengantar qadar: pengetahuan manusia terbatas sementara ilmu Allah sempurna. | "Bisakah sesuatu terlihat buruk dari satu potongan cerita tetapi berbeda ketika kita tahu seluruh ceritanya?" | Jika rencana gagal, hindari mengatakan "pasti Allah melakukan ini karena X". Ajarkan: kita boleh mencari hikmah, tetapi tidak mengklaim mengetahui alasan Allah tanpa dalil. |
| KT-30 | **Empat Burung dan Pertanyaan Ibrahim tentang Kebangkitan** | 8–10 | **[Q]** Ibrahim meminta Allah memperlihatkan bagaimana Dia menghidupkan yang mati. Ia menegaskan bahwa ia sudah beriman tetapi ingin hatinya lebih tenteram, lalu Allah memperlihatkan tanda melalui empat burung. Al-Baqarah 2:260. | Rukun iman kepada hari akhir dan kebangkitan. Pertanyaan yang tulus untuk menambah ketenteraman iman bukan lawan dari iman. | "Mengapa Ibrahim yang sudah beriman masih bertanya?" | Ciptakan "kotak pertanyaan iman": anak boleh menulis pertanyaan apa pun tanpa ditertawakan. Cari jawabannya bersama dari sumber tepercaya. |

## 4. Cakupan rukun iman

Satu kisah dapat menguatkan beberapa rukun sekaligus. Matriks ini berasal dari naskah asal. Kolom "Rukun iman utama" di tabel indeks adalah pemetaan penyusun katalog dan tidak identik dengan matriks ini.

| Rukun iman | Topik utama | Topik penguat |
|---|---|---|
| Iman kepada Allah | KT-01 sampai KT-07 | Hampir seluruh 30 topik |
| Iman kepada malaikat | KT-01, KT-12 | KT-13 |
| Iman kepada kitab-kitab Allah | KT-10 | KT-21, karena nasihat Qur'ani menunjukkan fungsi petunjuk wahyu |
| Iman kepada rasul-rasul | KT-03 sampai KT-20 | KT-27 sampai KT-30 |
| Iman kepada hari akhir | KT-22, KT-23, KT-30 | KT-04, KT-13, KT-24 |
| Iman kepada qadar Allah | KT-07, KT-18, KT-29 | KT-09, KT-15, KT-20 |

Qadar untuk usia ini **tidak dirumuskan sebagai "apa pun yang terjadi, jangan bertanya"**. Jaga dua sisi: Allah Mahakuasa, dan manusia tetap bertanggung jawab atas pilihannya (Al-Baqarah 2:286). Rukun iman keenam hanya muncul lewat topik penguat. Katalog ini tidak menggantikan pelajaran akidah dasar.

## 5. Panduan penyampaian dan batas kepastian

Disarikan dari naskah asal. Selaras dengan `child-safety-guidelines.md`, `narrative-boundaries.md`, dan `source-policy.md`.

### 5.1 Pola penyampaian orang tua

Hook → baca ayat → ceritakan hanya yang pasti → tanyakan makna → hubungkan ke kehidupan → tutup dengan doa atau satu tindakan kecil. Usia 6–7: satu sesi 10–15 menit, satu gagasan besar. Usia 8–10: tambahkan pertanyaan "mengapa" dan "bagaimana kamu tahu?".

### 5.2 Kisah hukuman

Pada kisah Nuh, Tsamud, Qarun, dan Fir'aun, fokus pada keadilan Allah, pilihan moral, kesempatan untuk beriman, dan akibat kesombongan. Jangan menjadikan kisah hukuman alat menakut-nakuti anak agar patuh. Tanpa detail kehancuran dan tanpa gambar mengerikan.

### 5.3 Catatan khusus per topik

| Topik | Catatan |
|---|---|
| KT-28 | Putra Ibrahim tidak disebut namanya dalam ayat. Jangan membuat rekonstruksi grafis. Jangan mengatakan kepada anak "kalau taat kepada Allah kamu harus siap disakiti". Jangan mengarang nama atau rincian. Yang ditonjolkan: dialog ayah dan anak, ketundukan, kesabaran, dan **Allah mengganti ujian itu dengan tebusan**. |
| KT-29 | Jangan mengajarkan bahwa manusia boleh melakukan tindakan berbahaya karena "mungkin ada hikmah tersembunyi". Peristiwa itu bagian dari kisah wahyu khusus. Nama Khidr berasal dari hadis sahih, bukan dari Al-Kahf (di ayat: "seorang hamba di antara hamba-hamba Kami"). |
| KT-21 | Luqman disebut namanya. Al-Qur'an tidak menyatakan eksplisit bahwa ia nabi. Pandangan mayoritas ulama tafsir: hamba saleh [T]. |
| KT-11, 05, 07 | Doa dan tawakal tidak diajarkan sebagai transaksi "aku berdoa maka keinginanku pasti terjadi". Bedakan "Allah dapat melakukan apa pun" dari "Allah pasti melakukan yang kita minta dengan cara yang kita pilih". |
| KT-22 | Al-Qur'an mengalihkan perhatian dari spekulasi jumlah pemuda gua kepada pelajaran iman. Ikuti pola itu. |
| Semua | Bila tafsir menambah nama tempat, jumlah orang, jenis hewan, atau percakapan, perkenalkan dengan "sebagian ahli tafsir menjelaskan…" dan beri penanda [T]. Jangan mengisi ruang kosong agar cerita lebih dramatis. |

### 5.4 Kaitan dengan aturan proyek

- **DEC-012:** visual tidak menampilkan nabi, malaikat, sahabat, dan tokoh riwayat. Banyak topik di sini memuat nabi dan malaikat sebagai tokoh utama (KT-12, KT-13, KT-14). Bentuk visual harus diputuskan di outline dan story card.
- **DEC-013:** tanpa dialog karangan. Hook dan pertanyaan di kolom [P] adalah ajakan berpikir bertanda 💬, bukan ucapan tokoh.
- **DEC-007 dan DEC-008:** terjemahan ayat mengikuti Kemenag. Perbedaan fikih disebut dua-duanya.
- **Cakupan akidah:** katalog ini pintu masuk berbasis kisah, bukan akidah primer lengkap. Sifat-sifat Allah, rincian malaikat, hakikat qadar, alam kubur, hisab, surga, dan neraka memerlukan pelajaran bertahap tersendiri.

## 6. Hal yang belum dikerjakan

- Verifikasi tiap ayat dengan terjemahan Kemenag, dan `research.md` per kisah.
- Outline, story card, cerita dibacakan, naskah video (diminta founder untuk nanti).
- Tinjauan child-safety (tinjauan ulama opsional, DEC-027) atas topik bertanda U+K dan K.
- Keputusan OD-19, OD-20, OD-21.
