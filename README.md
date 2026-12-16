# AI FOOD – Sistem Rekomendasi Makanan Indonesia

Aplikasi web yang merekomendasikan menu masakan berdasarkan kemiripan bahan, cita rasa, kategori, dan kandungan gizi (content-based filtering). Dibangun dengan Python dan Streamlit.

**Demo:** https://ai-food-recomendation-9sfwmpqnqi9nqs9gh7x6wv.streamlit.app/
## Pembagian Tugas

| Nama | Peran | Tugas |
|---|---|---|
| Muhammad Daffa Firmansyah | Project Manager & Integrasi Aplikasi | Mengoordinasikan proyek, mengatur pembagian tugas dan jadwal, memantau progres, serta menggabungkan seluruh komponen (data, model, dan aplikasi web) menjadi satu sistem. |
| Achmad Zidan Firmansyah | AI Model Development | Membangun model rekomendasi *content-based filtering* (TF-IDF dan Cosine Similarity) dan KNN (jarak cosine dan euclidean) berdasarkan kemiripan bahan dan kebutuhan gizi. |
| M Fahrizal Haqq | Dataset & Preprocessing | Mengumpulkan dataset resep dan gizi makanan Indonesia, membersihkan data (duplikat, nilai kosong, penulisan bahan), dan melengkapi kolom kategori, cita rasa, vegetarian, dan alergen. |
| Mochamad Afrizal Santoso | Application Development & Testing | Memastikan pilihan antara dua algoritma dan semua filter (alergi, vegetarian, kalori) berjalan, serta menguji dan mengevaluasi hasil rekomendasi. |

## Latar Belakang

Masakan Indonesia sangat beragam, sehingga memilih menu yang cocok dengan selera, bahan favorit, batas kalori, atau alergi sering membingungkan. Proyek ini membantu pengguna menemukan menu serupa tanpa membutuhkan data riwayat pengguna: rekomendasi dihitung dari kemiripan atribut antar menu.

## Tujuan

- Membangun sistem rekomendasi makanan yang dapat diakses lewat aplikasi web.
- Membandingkan lima konfigurasi model (Cosine Similarity dan KNN) dengan Precision@K, Coverage, dan Diversity.
- Menganalisis pengaruh bobot kandungan gizi terhadap kualitas rekomendasi.

## Fitur

- **Dari menu favorit:** pilih kategori, lalu menu. Aplikasi menampilkan menu paling mirip beserta alasannya (bahan dan rasa yang sama).
- **Dari bahan atau rasa:** ketik, misalnya `pedas ayam santan`.
- **Filter:** hanya vegetarian, batas kalori per porsi, dan hindari alergen.
- **Pilihan algoritma:** Cosine Similarity atau K-Nearest Neighbors (jarak cosine atau euclidean), dengan bobot gizi yang bisa diatur.
- **Evaluasi model:** membandingkan lima konfigurasi dengan Precision@K, Coverage, dan Diversity langsung dari aplikasi.

## Cara kerja 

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

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Keterbatasan

- Label turunan belum divalidasi secara manual.
- Evaluasi hanya berdasarkan kesamaan kategori, belum ada uji ke pengguna.
- Dataset tidak memuat harga, sehingga tidak ada filter anggaran.
  

## Tampilan

![Halaman utama](scrensoot%20hasil/beranda.png.png)
![Hasil rekomendasi](scrensoot%20hasil/hasil.png.png)
![Evaluasi model](scrensoot%20hasil/eval.png.png)


## Penyusun

Muhammad Daffa Firmansyah      		    (25051204219)

Achmad Zidan Firmansyah            		(25051204142)

M. Fahrizal haqq            		      (25051204099)

Mochammad Afrizal Santoso             (25051204233)
