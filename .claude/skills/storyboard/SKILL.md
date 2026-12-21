---
name: storyboard
description: Membuat naskah video dan storyboard bergambar untuk satu cerita yang sudah ditinjau. Pakai saat pengguna meminta storyboard, naskah video, atau revisi gambar adegan.
argument-hint: "[judul atau nama folder cerita]"
---

# Storyboard: $ARGUMENTS

**Syarat:** `read-aloud.md` cerita itu berstatus `editorial-reviewed`. Bila belum, arahkan ke `/cerita`.

Baca `09-video/README.md`, `09-video/P1-S01-air-di-lembah-kering/gaya.md`, `illustration-guidelines.md`, `short-video-guidelines.md`, dan seluruh folder ceritanya.

1. **Rencana adegan.** Tulis tabel adegan: visual, teks layar, narasi, dan audio. Ambil faktanya dari `read-aloud.md` dan `research.md`. Bila naskah lama di `short-video.md` berbeda dari aturan tokoh terbaru, catat perubahannya.
2. **Periksa naskah** dengan agent `pemeriksa-kisah`, lalu perbaiki. Gambar dibuat setelah naskah lolos, supaya tidak dikerjakan dua kali.
3. **Gambar.** Buat `09-video/{folder-cerita}/sumber/{slug}.py`. Contoh terbaru: `09-video/P4-S02-sepatu-penuh-air/sumber/sepatu.py`. Pakai ulang fungsi di `09-video/_bersama/`. Hewan dan tokoh yang bisa dipakai lagi ditaruh di sana.
4. **Potret** dengan `python3 09-video/_bersama/potret_storyboard.py 09-video/{folder-cerita}`. Lihat sendiri hasilnya.
5. **Periksa gambar.** Kirim tiga agent `pemeriksa-visual` sekaligus, masing-masing empat adegan (1–4, 5–8, 9–12), lalu gabungkan temuannya. Perbaiki, lalu potret ulang. Paling banyak tiga putaran.
6. **BERHENTI.** Kirim `storyboard.png`, sebut hal yang belum pasti, dan minta persetujuan.
7. **Setelah disetujui.** Ubah status di naskah menjadi disetujui beserta tanggalnya, salin naskah ke `short-video.md`, dan catat di `qa-review.md` serta `changelog.md`.

Sebelum merevisi storyboard yang sudah pernah ditunjukkan, simpan versi lamanya di `_simpanan/{tanggal}-storyboard-{n}/`.

Tahap ini adalah batas akhir sebelum persetujuan founder. Jangan membuat gerak atau suara di sini.
