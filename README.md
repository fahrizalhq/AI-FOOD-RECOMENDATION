# AI FOOD – Sistem Rekomendasi Makanan Indonesia

Aplikasi web yang merekomendasikan menu masakan Indonesia berdasarkan **kemiripan bahan, cita rasa, kategori, dan kandungan gizi** (*content-based filtering*). Dibangun dengan Python dan Streamlit.

**Demo:** [isi alamat aplikasi di sini, misalnya https://namaapp.streamlit.app]

## Fitur

- **Dari menu favorit:** pilih kategori, lalu menu. Aplikasi menampilkan menu paling mirip beserta alasannya (bahan dan rasa yang sama).
- **Dari bahan atau rasa:** ketik, misalnya `pedas ayam santan`.
- **Filter:** hanya vegetarian, batas kalori per porsi, dan hindari alergen.
- **Pilihan algoritma:** Cosine Similarity atau K-Nearest Neighbors (jarak cosine atau euclidean), dengan bobot gizi yang bisa diatur.
- **Evaluasi model:** membandingkan lima konfigurasi dengan Precision@K, Coverage, dan Diversity langsung dari aplikasi.

## Cara kerja singkat

1. Bahan, cita rasa, dan kategori setiap menu diubah menjadi vektor dengan **TF-IDF**.
2. Kalori, protein, lemak, dan karbohidrat dinormalisasi **Min-Max**, diberi bobot, lalu digabung dengan vektor teks.
3. Kemiripan antar menu dihitung dengan **cosine similarity** atau **KNN**.
4. Hasil disaring dengan filter vegetarian, kalori, dan alergi.

## Dataset

415 menu dalam 12 kategori, hasil pembersihan 1.400 resep dari:

> Purwanto, D. D., Wibawa, A. P., & Devi, M. (2026). *Nutritional analysis and macro-micro nutrient profiling of Indonesian culinary recipes* [Data set]. Mendeley Data. https://doi.org/10.17632/8b4ztns76h

Nilai gizi dihitung per porsi dari Tabel Komposisi Pangan Indonesia (TKPI). Kategori, cita rasa, label vegetarian, dan alergen diturunkan otomatis dengan aturan kata kunci, sehingga bersifat **perkiraan**.

## Hasil evaluasi (K = 5)

| Ukuran | Nilai |
|---|---|
| Precision@5 | sekitar 0,43 |
| Coverage | sekitar 0,85 |
| Diversity | sekitar 0,39 |

Relevan berarti kategori sama dengan menu acuan. Perbedaan antar kelima konfigurasi sangat kecil (selisih Precision@5 tidak lebih dari 0,003).

## Struktur proyek

```
app.py                  aplikasi Streamlit (file utama)
recommender.py          model rekomendasi (TF-IDF, cosine, KNN, filter)
evaluate.py             evaluasi model (Precision, Coverage, Diversity)
config.py               pengaturan model dan nama folder gambar
ui.py                   tampilan (CSS, kartu hasil, banner)
convert_dataset.py      mengolah data mentah JSON menjadi data/makanan.csv
validasi_sampel.py      membuat sampel untuk validasi label manual
data/makanan.csv        dataset hasil olahan
gambar kategori/        foto tiap kategori (nama file = nama kategori)
logo ai.jpeg, latar.jpeg
requirements.txt
```

## Menjalankan di komputer (opsional)

Aplikasi sudah dapat dibuka lewat alamat demo di atas. Bagian ini hanya untuk yang ingin menjalankannya sendiri (butuh Python 3.9 atau lebih baru):

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Keterbatasan

- Label turunan belum divalidasi secara manual.
- Evaluasi hanya berdasarkan kesamaan kategori, belum ada uji ke pengguna.
- Dataset tidak memuat harga, sehingga tidak ada filter anggaran.

## Penyusun

[Nama] · [NIM] · [Mata kuliah] · [Institusi]
