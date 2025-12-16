# Sistem Rekomendasi Film – MovieLens Dataset

Proyek ini merupakan **Submission Proyek Akhir Machine Learning Terapan – Dicoding Indonesia**. Sistem rekomendasi film dibangun menggunakan dua pendekatan utama, yaitu **Content-Based Filtering** dan **Collaborative Filtering**, dengan dataset MovieLens.

---

## 📌 Deskripsi Proyek

Pertumbuhan platform streaming film menyebabkan pengguna mengalami *information overload*, yaitu kesulitan dalam menemukan film yang sesuai dengan preferensi mereka. Sistem rekomendasi berperan penting dalam membantu pengguna menemukan konten relevan secara efisien.

Proyek ini mengimplementasikan:

* **Content-Based Filtering** berbasis genre film
* **Collaborative Filtering (User-Based)** berbasis pola rating pengguna

Kedua pendekatan dievaluasi menggunakan metrik yang sesuai untuk mengukur performa sistem rekomendasi.

---

## 📂 Struktur Direktori

```
project/
│
├── dataset/
│   ├── movies.csv
│   └── ratings.csv
│
├── movie_recommendation_system.ipynb
├── movie_recommendation_system.py
├── laporan_proyek_akhir_mlt_FINAL.md
└── README.md
```

---

## 📊 Dataset

Dataset yang digunakan adalah **MovieLens Latest Small Dataset**, yang dapat diunduh dari:

[https://grouplens.org/datasets/movielens/](https://grouplens.org/datasets/movielens/)

Dataset terdiri dari:

* `movies.csv` – metadata film (judul dan genre)
* `ratings.csv` – rating film oleh pengguna

---

## ⚙️ Metode yang Digunakan

### 1. Content-Based Filtering

* Ekstraksi fitur genre menggunakan **TF-IDF**
* Perhitungan kemiripan antar film menggunakan **Cosine Similarity**
* Evaluasi menggunakan **Precision@5**

### 2. Collaborative Filtering (User-Based)

* Pembuatan **user-item matrix**
* Perhitungan kemiripan antar user menggunakan **Cosine Similarity**
* Prediksi rating menggunakan weighted average
* Evaluasi menggunakan **RMSE** dan **MAE**

---

## 📈 Hasil Evaluasi

| Model         | Metrik      | Nilai  |
| ------------- | ----------- | ------ |
| Content-Based | Precision@5 | 1.0000 |
| Collaborative | RMSE        | 0.8200 |
| Collaborative | MAE         | 0.6347 |

Hasil ini menunjukkan bahwa sistem rekomendasi yang dibangun memiliki performa yang sangat baik dan konsisten dengan eksperimen pada notebook.

---

## ▶️ Cara Menjalankan Program

1. Pastikan file dataset berada di folder `dataset/`
2. Install library yang dibutuhkan:

```bash
pip install pandas numpy scikit-learn
```

3. Jalankan script Python:

```bash
python movie_recommendation_system.py
```

---

## 📝 Catatan

* File `movie_recommendation_system.ipynb` berisi eksperimen lengkap, visualisasi, dan analisis.
* File `laporan_proyek_akhir_mlt.md` merupakan laporan resmi submission Dicoding.
* Seluruh hasil pada script dan laporan konsisten dengan notebook.

---

## 👤 Author

**Nama:** Septian Hadi Nugroho
**Program:** Machine Learning Terapan – Dicoding Indonesia

---

*Proyek ini dibuat untuk tujuan pembelajaran dan submission akademik.*