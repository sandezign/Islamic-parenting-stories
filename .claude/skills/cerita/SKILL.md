---
name: cerita
description: Mengerjakan cerita baru dari riset sampai cerita dibacakan dan tinjauan editorial. Pakai saat pengguna ingin memulai cerita dari katalog atau melanjutkan riset, outline, atau read-aloud.
argument-hint: "[judul atau nama folder cerita]"
---

# Cerita: $ARGUMENTS

Urutan dan gerbang mengikuti `05-production/production-workflow.md`. Lanjutkan dari status di `story-card.md`, jangan mengulang tahap yang sudah selesai. Bila cerita tidak disebut, usulkan satu dari katalog dan minta pilihan.

1. **Mulai.** Pastikan cerita ada di `story-catalog.md` atau `tauhid-curriculum-catalog.md`, tidak ada di daftar yang dikeluarkan, dan tidak tertahan keputusan terbuka. Buat folder dan `story-card.md` dari template.
2. **Riset.** Kirim agent `peneliti-sumber`. Tulis hasilnya ke `research.md` dan `source-index.md`. Bila fakta pokok berlabel PV, berhenti dan laporkan.
3. **Outline.** Tulis `outline.md`, lalu kirim ke `pemeriksa-kisah`. Perbaiki temuannya.
4. **BERHENTI.** Tunjukkan outline secara ringkas dan minta persetujuan. Jangan lanjut tanpa jawaban ya.
5. **Cerita dibacakan.** Tulis `read-aloud.md` dari `storytelling-framework.md` dan `tone-of-voice.md`. Kirim ke `pemeriksa-kisah`.
6. **Perbaiki dan periksa ulang** sampai LOLOS, paling banyak tiga putaran. Bila belum lolos, laporkan sisa temuannya.
7. **Catat.** Isi `qa-review.md` dengan hasil checklist, dan tulis bahwa peninjaunya AI. Baru setelah itu status boleh menjadi `editorial-reviewed`. Perbarui `story-card.md`, `document-registry.md`, dan `changelog.md`.

Jangan menaikkan status ke `scholar-reviewed` atau `approved`.
