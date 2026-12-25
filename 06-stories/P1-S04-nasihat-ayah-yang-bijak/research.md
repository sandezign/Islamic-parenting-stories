---
id: P1-S04-RS
title: Story Research
type: story-research
status: sources-verified
version: 0.1.1
created: 2026-12-22
updated: 2026-12-25
owner: founder
tags:
  - story
  - P1
related:
  - P1-S04
  - CST-002
  - EDT-001
  - EDT-003
derived_from:
  - 04-content-strategy/story-catalog.md
  - 08-research/quran-stories-mapping.md
evidence_status: verified-source
---

# P1-S04 — Riset Sumber: Nasihat Ayah yang Bijak

> Kategori A (Kisah Qur'ani). Terjemahan dibaca dari `equran.id` (label **VO**, DEC-023). Belum ada pengecekan manusia di `quran.kemenag.go.id`, jadi **tidak ada kutipan di sini yang boleh disebut siap naskah** sebelum bagian 7 dikerjakan. `quran.kemenag.go.id` tidak dicoba di sesi ini (OD-24: teksnya dimuat lewat JavaScript, API-nya menolak, sehingga bukan jalur baca yang andal).

## 1. Sumber

- Rujukan: QS. Luqman [31]: 12–19.
- Status verifikasi: **VO** untuk terjemahan Indonesia ayat 12–19 (lihat tabel di bawah). Teks Arab: cocok antar tiga sumber (bagian 1.2).
- Selisih dengan katalog: `story-catalog.md` bagian 1 menulis **VQ**. Hasil sesi ini **VO**, karena terjemahan tidak terbaca langsung dari situs Kemenag (DEC-023). Katalog tidak diubah; selisih dicatat di `story-card.md`.
- Situs yang dibaca (curl GET, JSON apa adanya, dibaca per ayat), 2026-12-22:
  - `https://equran.id/api/v2/surat/31`: teks Arab dan terjemahan Indonesia (`teksIndonesia`), ayat 12–19. Metadata surah: Luqman, Makkiyyah, 34 ayat.
  - `https://equran.id/api/v2/tafsir/31`: tafsir ayat 12–19 (sumber tafsir tidak disebut eksplisit di respons).
  - `https://api.quran.com/api/v4/quran/verses/uthmani?chapter_number=31`: teks Arab (`text_uthmani`) saja.
  - `https://api.alquran.cloud/v1/surah/31/quran-uthmani`: teks Arab saja.
- Tidak ada host yang ditolak proxy. `quran.kemenag.go.id` tidak dicoba (lihat OD-24).

### 1.1 Label per ayat

| Ayat | Terjemahan | Teks Arab | Alasan |
|---|---|---|---|
| 12 | VO | cocok (3 sumber) | Terbaca dari equran.id |
| 13 | VO | cocok | idem |
| 14 | VO | cocok | idem |
| 15 | VO | cocok | idem |
| 16 | VO | cocok | idem |
| 17 | VO | cocok | idem |
| 18 | VO | cocok | idem |
| 19 | VO | cocok | idem |

### 1.2 Pencocokan teks Arab

- `api.quran.com` (`text_uthmani`) dan `api.alquran.cloud` (`quran-uthmani`) cocok kata per kata di ayat 12–19. Perbedaan hanya penulisan tanda baca: alquran.cloud menambah tanda tanwin berpindah (ۭ atau ۢ) pada kata akhir bertanwin (12 *ḥamīd*, 13 *'aẓīm*, 14 *wahn*, 15 *'ilm* dan *ma'rūfā*, 16 *ḥabbah*, *khardal*, *khabīr*, 18 *mukhtāl*, *fakhūr*), dan quran.com memakai tatwil sebelum alif khanjariyah (mis. *Luqmān*, *yā bunayya*). Ayat 19 identik karakter demi karakter. Rangka konsonan sama.
- `equran.id` memakai ortografi mushaf Indonesia (mis. *ātaynā* ditulis dengan alif-madd, bukan hamzah di atas alif). Setelah tanda baris, tanda waqaf, dan variasi alif dinormalkan, rangka hurufnya sama dengan quran.com untuk ayat 12–19. Tidak ada perbedaan kata. Perbandingan ini hanya pada rangka huruf, bukan kata per kata dengan harakat.

## 2. Fakta riwayat (📜)

Kutipan terjemahan di bawah dari equran.id, label VO, **belum dicek di quran.kemenag.go.id**. Tanda kurung dalam kutipan berasal dari terjemahan, bukan dari penyusun.

- QS. Luqman [31]: 12. Allah memberikan hikmah kepada Luqman: "Sungguh, Kami benar-benar telah memberikan hikmah kepada Luqman, yaitu, “Bersyukurlah kepada Allah! Siapa yang bersyukur, sesungguhnya dia bersyukur untuk dirinya sendiri. Siapa yang kufur (tidak bersyukur), sesungguhnya Allah Maha Kaya lagi Maha Terpuji.”" (VO)
- QS. Luqman [31]: 13. Luqman berkata kepada anaknya saat menasihatinya: "(Ingatlah) ketika Luqman berkata kepada anaknya, saat dia menasihatinya, “Wahai anakku, janganlah mempersekutukan Allah! Sesungguhnya mempersekutukan (Allah) itu benar-benar kezaliman yang besar.”" (VO)
- QS. Luqman [31]: 14. Kalimat ini diawali "Kami mewasiatkan", yaitu ucapan Allah, bukan ucapan Luqman yang dikutip: "Kami mewasiatkan kepada manusia (agar berbuat baik) kepada kedua orang tuanya. Ibunya telah mengandungnya dalam keadaan lemah yang bertambah-tambah dan menyapihnya dalam dua tahun. (Wasiat Kami,) “Bersyukurlah kepada-Ku dan kepada kedua orang tuamu.” Hanya kepada-Ku (kamu) kembali." (VO)
- QS. Luqman [31]: 15. Juga ucapan Allah (orang pertama "Aku"): "Jika keduanya memaksamu untuk mempersekutukan-Ku dengan sesuatu yang engkau tidak punya ilmu tentang itu, janganlah patuhi keduanya, (tetapi) pergaulilah keduanya di dunia dengan baik dan ikutilah jalan orang yang kembali kepada-Ku. Kemudian, hanya kepada-Ku kamu kembali, lalu Aku beri tahukan kepadamu apa yang biasa kamu kerjakan." (VO)
- QS. Luqman [31]: 16. Luqman berkata kepada anaknya (kata "Luqman berkata" ada dalam tanda kurung terjemahan, yaitu tambahan penerjemah): "(Luqman berkata,) “Wahai anakku, sesungguhnya jika ada (suatu perbuatan) seberat biji sawi dan berada dalam batu, di langit, atau di bumi, niscaya Allah akan menghadirkannya (untuk diberi balasan). Sesungguhnya Allah Maha Lembut lagi Maha Teliti." (VO)
- QS. Luqman [31]: 17. Nasihat berikutnya, kalimat seruan "Wahai anakku": "Wahai anakku, tegakkanlah salat dan suruhlah (manusia) berbuat yang makruf dan cegahlah (mereka) dari yang mungkar serta bersabarlah terhadap apa yang menimpamu. Sesungguhnya yang demikian itu termasuk urusan yang (harus) diutamakan." (VO)
- QS. Luqman [31]: 18. "Janganlah memalingkan wajahmu dari manusia (karena sombong) dan janganlah berjalan di bumi ini dengan angkuh. Sesungguhnya Allah tidak menyukai setiap orang yang sombong lagi sangat membanggakan diri." (VO)
- QS. Luqman [31]: 19. "Berlakulah wajar dalam berjalan dan lembutkanlah suaramu. Sesungguhnya seburuk-buruk suara ialah suara keledai.”" (VO; tanda kutip penutup menutup ucapan Luqman yang dimulai di ayat 16)

Yang **tidak** disebut ayat 12–19 (dari bacaan teksnya): umur anak, nama anak, tempat dan waktu Luqman menasihati, bagaimana anak menanggapi, kapan dan berapa kali Luqman menasihati, status pekerjaan atau asal Luqman, bahwa Luqman seorang nabi, dan perasaan Luqman atau anaknya. Ayat 13 menyebut Luqman "menasihati" (*ya'iẓuhu*); ayat tidak menyebut nada suaranya.

## 3. Tafsir atau penjelasan ulama (diberi label)

Sumber: `equran.id/api/v2/tafsir/31`. Respons tidak menyebut nama kitab tafsir. Gaya dan isinya menyerupai Tafsir Kementerian Agama, tetapi **itu dugaan penyusun, belum terkonfirmasi**; pakai hanya sebagai "tafsir (sumber belum teridentifikasi)". Tidak ada yang dari bagian ini boleh masuk bagian 2.

- Tafsir ayat 12, status Luqman: "Kebanyakan ulama mengatakan bahwa Lukman adalah seorang yang arif, bijak, dan bukan nabi." Teks yang sama juga mencatat riwayat asal-usul yang saling tidak sesuai (budak dari Habasyah, Sudan, keturunan Bani Israil, qadhi) dan menyatakan "yang jelas dan diyakini ialah Lukman adalah seorang hamba Allah yang telah dianugerahi hikmah". Label: tafsir, pendapat ulama. Konsisten dengan `quran-stories-mapping.md` (QSM-003) dan KT-21: sebut "hamba yang diberi hikmah".
- Tafsir ayat 12 mengutip hadis Ibnu Umar ("Lukman bukanlah seorang nabi, tetapi ia adalah seorang hamba..."). Derajat hadis tidak disebut dan **tidak diperiksa**: **PV**. Jangan dipakai.
- Tafsir ayat 13: kewajiban ayah memberi nasihat; mengutip Bukhari dari Ibnu Mas'ud tentang QS. 6:82 dan kaitannya dengan ayat 13. Nomor hadis tidak disebut dan tidak dibaca dari sumber hadis: **PV**. Jangan dipakai.
- Tafsir ayat 14: alasan berbakti kepada ibu (hamil dan menyusui), dan hadis Bahz bin Hakim (Abu Dawud, at-Tirmidzi). Derajat dan nomor tidak diperiksa: **PV**. Banyak isi tambahan (ASI, jarak kelahiran) bukan tafsir ayat langsung; jangan dipakai.
- Tafsir ayat 15: sebab turun ayat berkaitan dengan Sa'ad bin Abi Waqqash. Dalam teks tafsir ini ditulis "Diriwayatkan bahwa..." tanpa rujukan perawi/nomor: **PV**. Jangan dipakai (juga DEC-012: sahabat tidak ditampilkan).
- Tafsir ayat 18 dan 19: respons `equran.id` mengembalikan teks tafsir yang identik untuk kedua ayat (digabung). Cakupan: sombong, gaya berjalan, nada bicara; mengutip riwayat 'Aisyah dan atsar Abdullah bin Amr tentang kubur (konteks kematian, tidak cocok untuk 6–8 tahun). Derajat riwayat tidak diperiksa: **PV**.
- Tafsir ayat 16: menyebut balasan surga dan neraka. Untuk usia 6–8, itu bagian yang perlu ditinjau child-safety (bagian 4).
- Pemetaan internal: KT-21 (`tauhid-curriculum-catalog.md`) menempatkan cerita ini sebagai "tauhid yang berbuah akhlak". Itu sudut pandang editorial proyek, bukan tafsir ulama.

## 4. Batas adaptasi

Detail yang tidak boleh ditambahkan (EDT-001 bagian 5, EDT-003 bagian 3, DEC-012, DEC-013):

- Tidak ada percakapan karangan. Satu-satunya ucapan Luqman yang boleh jadi 📜 adalah ucapan di ayat 13 dan 16–19, sebagai terjemahan makna. Jawaban anak, pertanyaan anak, dan suasana "obrolan" tidak ada di ayat. Frasa katalog "Obrolan ayah/ibu dan anak" adalah koneksi anak (💬 masa kini), bukan adegan riwayat.
- Jangan menyebut umur, nama, rupa, tempat (rumah, kebun, jalan), atau waktu penyampaian nasihat. Ayat tidak menyebutnya.
- Jangan menyebut Luqman nabi. Sebut "hamba yang diberi hikmah" (31:12).
- Jangan menyebut Luqman budak, tukang kayu, asal negeri, atau qadhi: itu riwayat tafsir yang saling bertentangan (bagian 3).
- Ayat 14–15 adalah firman Allah, bukan ucapan Luqman. Jangan dijadikan dialog Luqman. Bila dimasukkan, sebut sebagai pesan dari Allah (pembeda 📜 dengan teks ayat).
- Jangan menambah perasaan anak (patuh, takut, bangga) atau perasaan Luqman (sayang, sabar). Ayat tidak menyebutnya. Pengamatan semacam itu hanya boleh sebagai 💬.
- "Ayah" dalam judul katalog: ayat menyebut "anaknya" (*li-ibnihi*); status ayah dari Luqman sebagai orang tua anak itu wajar disimpulkan dari kata "anaknya", tetapi ayat tidak memakai kata "ayah". Pemakaian "ayah" di judul adalah kerangka editorial. Putuskan di outline.
- Jangan menafsirkan "biji sawi dalam batu" (16) dengan contoh atau mukjizat tambahan. Cukup apa yang disebut ayat: perbuatan seberat biji sawi, di batu, langit, atau bumi, Allah menghadirkannya.
- Ayat 19: "suara keledai" adalah perumpamaan di ayat. Jangan ditambah dengan peragaan merendahkan atau lelucon yang menghina orang atau hewan; keputusan penyajian di outline dan child-safety.
- Jangan membuat visual yang menampilkan Luqman atau anaknya (DEC-012).

Yang diusulkan dikeluarkan atau dipotong untuk 6–8 tahun (usulan, belum diputuskan):

| Bagian | Alasan |
|---|---|
| Rincian kehamilan dan menyusui di tafsir ayat 14 | Tafsir, bukan ayat; bukan inti cerita |
| Ayat 15 (jangan patuhi bila memaksa syirik) | Bisa membingungkan anak tentang taat orang tua. Usulan: ditangani di catatan orang tua, bukan naskah anak. Keputusan penyusun outline dan child-safety |
| Ayat 16 bagian balasan (surga/neraka di tafsir) | Tidak ada di ayat; jangan ditambahkan |
| Riwayat kubur dan atsar sahabat di tafsir ayat 18–19 | Tidak cocok usia 6–8 dan PV |

## 5. Hal yang belum terverifikasi

| Hal | Yang perlu dicek |
|---|---|
| Bunyi terjemahan Kemenag ayat 12–19 | Cek manusia di `quran.kemenag.go.id` (bagian 7) |
| Nama kitab tafsir di equran.id | Konfirmasi sumber tafsir sebelum dipakai sebagai "tafsir Kemenag" |
| Hadis dalam tafsir (Ibnu Umar, Ibnu Mas'ud, Bahz bin Hakim, 'Aisyah, Malik, Bukhari-Muslim "Sembahlah Allah..."): derajat dan nomor | PV semuanya. Hanya dicek bila ada alasan memakai |
| Sebab turun ayat 15 (Sa'ad bin Abi Waqqash) | PV. Cek di kitab hadis atau asbabun nuzul tepercaya bila diperlukan |
| Status kenabian Luqman | Tafsir mencatat pendapat; belum diperiksa pada sumber tafsir primer. Sebut "hamba yang diberi hikmah" |
| Kata "ayah" untuk Luqman dan kata "nasihat" sebagai terjemah *yaʿiẓuhu* | Kata "menasihati" sudah di terjemahan; "ayah" hanya kerangka editorial |
| Kepekaan | Lihat bagian 6 |

## 6. Kepekaan

`low` dari katalog pemetaan (QSM-003, `quran-stories-mapping.md`) dan KT-21. Setelah membaca teks ayat 12–19, tidak ditemukan alasan menaikkan atau menurunkan secara pasti, tetapi dua bagian perlu perhatian child-safety: **ayat 15** (kepatuhan kepada orang tua ada batasnya) dan **ayat 16** (balasan atas perbuatan, tafsir menyebut surga/neraka). Ini bukan hasil tinjauan child-safety; hanya catatan peneliti. Nilai `sensitivity` di story-card: `low`, **belum ditinjau child-safety**.

## 7. Cek manusia (`quran.kemenag.go.id`)

Terjemahan equran.id berlabel VO. Sebelum kutipan masuk naskah, manusia perlu mencocokkan di `quran.kemenag.go.id`:

1. **QS. Luqman [31]: 12.** Alasan: kalimat paling panjang, memuat penjelasan "yaitu" dan "(tidak bersyukur)" yang mungkin hasil sunting; ada dua tanda kutip bersarang.
2. **QS. Luqman [31]: 16.** Alasan: tanda kurung "(Luqman berkata,)", "(suatu perbuatan)", dan "(untuk diberi balasan)" adalah sisipan penerjemah; rumusan kalimat paling mungkin berbeda antar edisi Kemenag. Ayat 16 juga tanpa tanda kutip penutup di ayat itu (tutup di ayat 19).

Sampai cek ini selesai: jangan menyebut kutipan siap naskah.

## 8. Dikeluarkan

| Bahan | Alasan |
|---|---|
| Semua hadis dan atsar di tafsir equran.id | PV, bukan teks ayat |
| Sebab turun ayat 15 (Sa'ad bin Abi Waqqash) | PV; sahabat tidak ditampilkan (DEC-012) |
| Riwayat asal-usul dan profesi Luqman | Riwayat tafsir yang saling bertentangan; bukan dari ayat |
| Atsar kubur (tafsir 18–19) | Tidak cocok usia 6–8 dan PV |
| Kisah dari F4 (`story-catalog.md` bagian 3) | Diperiksa: tidak ada yang menyangkut Luqman |

## 9. Pertanyaan untuk manusia (bukan keputusan peneliti)

- Apakah ayat 14–15 masuk naskah anak atau hanya catatan orang tua? (rekomendasi: catatan orang tua untuk 15; 14 dapat masuk sebagai pesan Allah tentang bersyukur kepada orang tua). Keputusan di outline.
- Pencocokan ID: `story-catalog.md` memberi **VQ**; hasil sesi ini **VO**. Tidak ada pertentangan antar-dokumen yang perlu dicatat di `open-decisions.md` selain selisih label ini (dijelaskan DEC-023).
