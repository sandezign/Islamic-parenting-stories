# Prompt Gambar yang Masih Kurang

Semua benda ini sudah ada versi sketsanya di video uji gerak. Gambar dari generator akan menggantikannya satu per satu, jadi tidak harus selesai sekaligus.

## Cara pakai

1. Lampirkan gambar lembah Anda (`Misty Stone Valley at Dawn.png`) sebagai contoh gaya.
2. Simpan hasilnya ke `video-air-zamzam/assets/gambar/` dengan nama file di bawah.
3. Kalau generator Anda bisa membuat latar transparan, ganti kalimat magenta dengan `transparent background`.

Tambahkan teks gaya ini di awal setiap prompt:

```text
Same art style as the attached image: flat 2D children's storybook illustration, soft rounded shapes, no outlines, gentle hand-painted brush texture, subtle paper grain, soft daylight from the upper left. Warm, cheerful and calm, suitable for children aged 6 to 8.
```

## Prioritas 1: adegan 3 dan 6

**`kurma-penuh.png`** (persegi, minimal 1200 × 1200)

```text
A single plump, rounded cloth pouch filled with dates, a few shiny brown dates visible at the open top and two dates lying beside it. Warm brown #C17A45 with a pale yellow tie #F2C879. Front view, centered, with space around it. Completely flat magenta background (#FF00FF). No hands, no people, no text.
```

**`kurma-kosong.png`** (lampirkan `kurma-penuh.png`)

```text
The same pouch, now empty, soft and flattened on the ground, same colors, same angle and same scale. No dates. Completely flat magenta background (#FF00FF). No hands, no people, no text.
```

**`wadah-penuh.png`**

```text
A single rounded traditional leather water skin, full and plump, with a short neck and a simple stopper. Warm tan #D3935A. Front view, centered, with space around it. Completely flat magenta background (#FF00FF). No water drop symbol, no hands, no people, no text.
```

**`wadah-kosong.png`** (lampirkan `wadah-penuh.png`)

```text
The same leather water skin, now empty, limp and flattened on the ground, same colors, same angle and same scale. Completely flat magenta background (#FF00FF). No water, no hands, no people, no text.
```

## Prioritas 2: adegan 10 dan 11

Orangnya digerakkan dengan kode, jadi ruangannya dibuat **kosong**.

**`koridor-sai.png`** (tegak 9:16, minimal 1440 × 2560)

```text
A long, bright modern indoor walkway seen in one-point perspective from slightly above, inspired by a large modern pilgrimage hall. Smooth pale floor, simple rounded columns on both sides, soft cream and sand colors. Completely empty. The upper third is simple and clear. No people, no signs, no writing, no calligraphy, no text.
```

**`kamar-anak.png`** (tegak 9:16, minimal 1440 × 2560)

```text
A cozy modern child's bedroom wall and floor at evening, warm terracotta wall #C97A3F and dark wood floor. A wooden desk stands in the lower middle, seen straight from the front, with a desk lamp and a small potted plant on its left side. A window with warm light is on the upper right wall. The space in front of the desk is empty. No people, no animals, no books, no religious symbols, no text.
```

## Prioritas 3: adegan 1 dan 9

**`batu-depan.png`** (tegak 9:16)

```text
A few large, smooth, rounded river stones in the bottom left and bottom right corners only, covering no more than the lowest fifth of the frame. Grey #6E7770 and sand #B59F7C. Completely flat magenta background (#FF00FF). No water, no plants, no animals, no people, no text. The stones lie low and wide, not upright.
```

## Cek sebelum dipakai

- [ ] Tidak ada orang, tangan, atau tulisan di gambar.
- [ ] Tidak ada warna biru, karena biru disimpan untuk air.
- [ ] Versi penuh dan kosong punya ukuran dan sudut yang sama.
- [ ] Batu rendah dan melebar, tidak seperti nisan.
