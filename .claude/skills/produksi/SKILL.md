---
name: produksi
description: Membuat video bergerak dan bersuara dari storyboard cerita yang sudah disetujui untuk produksi.
argument-hint: "[judul atau nama folder cerita]"
disable-model-invocation: true
---

# Produksi: $ARGUMENTS

## Gerbang

Periksa sebelum melakukan apa pun:

1. `lifecycle` di `story-card.md` adalah `approved`.
2. `scholar_review` di `story-card.md` berisi nama peninjau dan tanggal.
3. Storyboard di `naskah.md` ditandai disetujui founder.

Bila salah satu belum terpenuhi, **berhenti**. Sebutkan yang kurang. Jangan mengubah status supaya gerbang terbuka, dan jangan menawarkan versi draf (DEC-026).

## Langkah

1. Baca `09-video/README.md`, `gaya.md`, dan `audio-guidelines.md`. Ubah status cerita ke `in-production`.
2. Pakai skill `motion-format` untuk gerak, subtitle, dan render. Contoh: `09-video/P1-S01-air-di-lembah-kering/sumber/utuh4.py` dan `utuh4.js`.
3. Suara narator: Aya (ElevenLabs), sama untuk seluruh seri. Sebutkan jumlah karakter sebelum membuat suara, karena memakai kredit.
4. Audio latar tanpa alat musik, atau suara alam.
5. Ambil potret tiap adegan. Kirim tiga agent `pemeriksa-visual` sekaligus, masing-masing empat adegan (1–4, 5–8, 9–12), lalu gabungkan temuannya. Perbaiki temuannya.
6. Simpan MP4 di `hasil/`. Versi lama masuk `_simpanan/`.
7. **BERHENTI.** Kirim videonya dan minta pengguna mendengarkan audionya.
8. Setelah disetujui, isi `05-production/publishing-checklist.md` untuk cerita itu. Pengunggahan dilakukan pengguna.
