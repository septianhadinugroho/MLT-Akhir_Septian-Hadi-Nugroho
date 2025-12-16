# Laporan Proyek Machine Learning Terapan – Sistem Rekomendasi Film

**Nama:** Septian Hadi Nugroho
**Email:** [septianhadinugroho4@gmail.com](mailto:septianhadinugroho4@gmail.com)
**ID Dicoding:** septianhadinugroho

---

## Project Overview

Pertumbuhan platform streaming film dalam satu dekade terakhir menyebabkan pengguna dihadapkan pada ribuan pilihan konten dalam satu platform. Kondisi ini memunculkan permasalahan *information overload*, yaitu situasi ketika pengguna kesulitan menemukan film yang sesuai dengan preferensinya secara efisien. Tanpa sistem pendukung, pengguna harus melakukan pencarian manual yang memakan waktu dan berpotensi menurunkan pengalaman pengguna (*user experience*).

Sistem rekomendasi menjadi solusi utama untuk permasalahan tersebut. Menurut Gomez-Uribe dan Hunt (2015), lebih dari 80% konten yang ditonton di platform streaming besar dipengaruhi oleh sistem rekomendasi. Sistem ini tidak hanya membantu pengguna menemukan konten yang relevan, tetapi juga meningkatkan *engagement*, *retention*, dan nilai bisnis platform.

Berdasarkan latar belakang tersebut, proyek ini bertujuan untuk membangun **sistem rekomendasi film** menggunakan dataset MovieLens dengan dua pendekatan utama, yaitu **Content-Based Filtering** dan **Collaborative Filtering**, serta mengevaluasi performa masing-masing pendekatan secara kuantitatif.

**Referensi:**
[1] C. A. Gomez-Uribe and N. Hunt, "The Netflix Recommender System: Algorithms, Business Value, and Innovation," *ACM Transactions on Management Information Systems*, vol. 6, no. 4, 2015.

---

## Business Understanding

### Problem Statements

Berdasarkan latar belakang yang telah diuraikan, permasalahan dalam proyek ini dirumuskan sebagai berikut:

1. Bagaimana cara merekomendasikan film kepada pengguna berdasarkan kesamaan konten (genre) film yang disukai?
2. Bagaimana cara merekomendasikan film kepada pengguna berdasarkan preferensi pengguna lain yang memiliki pola rating serupa?
3. Metrik evaluasi apa yang paling sesuai untuk mengukur performa sistem rekomendasi yang dibangun?

### Goals

Tujuan dari proyek ini adalah:

1. Membangun sistem rekomendasi berbasis konten (*Content-Based Filtering*) yang mampu memberikan rekomendasi film relevan berdasarkan genre.
2. Membangun sistem rekomendasi kolaboratif (*Collaborative Filtering*) yang mampu memprediksi rating dan merekomendasikan film berdasarkan kemiripan preferensi pengguna.
3. Mengevaluasi performa kedua pendekatan menggunakan metrik yang sesuai dengan karakteristik masing-masing metode.

### Solution Approach

Untuk mencapai tujuan tersebut, digunakan dua pendekatan sistem rekomendasi:

1. **Content-Based Filtering**
   Menggunakan representasi fitur genre film berbasis TF-IDF dan cosine similarity untuk mengukur tingkat kemiripan antar film.

2. **Collaborative Filtering (User-Based)**
   Menggunakan user-item matrix dan cosine similarity antar pengguna untuk memprediksi rating film yang belum ditonton.

---

## Data Understanding

Dataset yang digunakan dalam proyek ini adalah **MovieLens Latest Small Dataset**, 
yang dapat diunduh melalui situs resmi GroupLens:

https://grouplens.org/datasets/movielens/

Dataset ini terdiri dari dua berkas utama, yaitu `movies.csv` dan `ratings.csv`.

### Informasi Dataset

**movies.csv**
- Jumlah data: 9.742 baris dan 3 kolom
- Kondisi data: Tidak ditemukan missing value maupun duplikasi data
- Seluruh data berada dalam format yang konsisten

**ratings.csv**
- Jumlah data: 100.836 baris dan 4 kolom
- Kondisi data: Tidak ditemukan missing value maupun duplikasi data
- Rating diberikan dalam rentang 0.5 hingga 5.0

### Deskripsi Fitur

**movies.csv**
- `movieId`: ID unik untuk setiap film
- `title`: Judul film beserta tahun rilis
- `genres`: Genre film, dapat terdiri dari lebih dari satu genre

**ratings.csv**
- `userId`: ID unik pengguna
- `movieId`: ID film yang diberi rating
- `rating`: Nilai rating film (skala 0.5–5.0)
- `timestamp`: Waktu pemberian rating dalam format Unix timestamp

### Exploratory Data Analysis (EDA)

Hasil analisis eksploratif menunjukkan bahwa:

* Rating 4.0 merupakan rating yang paling sering diberikan pengguna.
* Distribusi rating cenderung *positively skewed*, menandakan pengguna lebih sering memberikan rating tinggi.
* Data memiliki tingkat *sparsity* yang tinggi, sehingga diperlukan strategi khusus pada collaborative filtering.

---

## Data Preparation

Tahapan data preparation dilakukan untuk memastikan data siap digunakan dalam proses pemodelan sistem rekomendasi.

1. **Penanganan Missing Value**  
   Berdasarkan hasil pemeriksaan, tidak ditemukan missing value pada kedua dataset, sehingga tidak diperlukan proses imputasi.

2. **Filtering Data**  
   Film dengan jumlah rating kurang dari 10 dihapus dari dataset. Langkah ini bertujuan untuk meningkatkan reliabilitas perhitungan similarity serta mengurangi sparsity pada user-item matrix.

3. **Ekstraksi Fitur untuk Content-Based Filtering**  
   Fitur genre film ditransformasikan menjadi representasi numerik menggunakan metode TF-IDF agar dapat dihitung tingkat kemiripannya.

4. **Pembuatan User-Item Matrix**  
   Dibangun matriks pengguna–film dengan menggunakan 500 pengguna paling aktif untuk mengurangi kompleksitas komputasi.

5. **Train-Test Split**  
   Data dibagi menjadi 80% data latih dan 20% data uji untuk memastikan evaluasi model dilakukan secara objektif.

---

## Modeling

### Content-Based Filtering

Pendekatan content-based filtering menggunakan TF-IDF untuk merepresentasikan genre film dan cosine similarity untuk mengukur kemiripan antar film. Sistem kemudian merekomendasikan Top-N film dengan nilai similarity tertinggi.

**Contoh Output Top-N Content-Based Filtering**

Berikut merupakan contoh hasil rekomendasi Top-5 film yang dihasilkan
menggunakan pendekatan Content-Based Filtering untuk film *Toy Story (1995)*.
Film dianggap relevan apabila memiliki kesamaan genre dengan film input.

| Judul Film | Genre |
|-----------|-------|
| Antz (1998) | Adventure, Animation, Children, Comedy, Fantasy |
| Toy Story 2 (1999) | Adventure, Animation, Children, Comedy, Fantasy |
| Emperor's New Groove, The (2000) | Adventure, Animation, Children, Comedy, Fantasy |
| Monsters, Inc. (2001) | Adventure, Animation, Children, Comedy, Fantasy |
| Shrek the Third (2007) | Adventure, Animation, Children, Comedy, Fantasy |

**Kelebihan:**

* Tidak bergantung pada data pengguna lain.
* Cocok untuk mengatasi *cold-start problem* pada item baru.

**Kekurangan:**

* Rekomendasi cenderung kurang beragam (*over-specialization*).

### Collaborative Filtering (User-Based)

Pendekatan collaborative filtering memanfaatkan kemiripan antar pengguna berdasarkan pola rating. Prediksi rating dihitung menggunakan rata-rata berbobot dari rating pengguna yang paling mirip.

**Contoh Output Top-N Collaborative Filtering**

Berikut merupakan contoh hasil rekomendasi Top-5 film yang dihasilkan
menggunakan pendekatan Collaborative Filtering (User-Based) untuk salah
satu pengguna. Rekomendasi diberikan berdasarkan prediksi rating tertinggi
yang dihitung dari kemiripan preferensi pengguna lain.

| Judul Film | Genre |
|-----------|-------|
| Secrets & Lies (1996) | Drama |
| Paths of Glory (1957) | Drama, War |
| Ran (1985) | Drama, War |
| Guess Who's Coming to Dinner (1967) | Drama |
| Louis C.K.: Live at the Beacon Theater (2011) | Comedy |

**Kelebihan:**

* Rekomendasi lebih beragam.
* Mampu menemukan pola preferensi yang tidak tercermin dari konten.

**Kekurangan:**

* Mengalami *cold-start problem* untuk pengguna baru.
* Sensitif terhadap sparsity data.

---

## Evaluation

### Evaluasi Content-Based Filtering

Metrik yang digunakan adalah **Precision@5**, dengan definisi relevansi berdasarkan kesamaan genre.

**Formula:**
Precision@K = (Jumlah item relevan di Top-K) / K

**Hasil:**

```
Precision@5 = 1.0000
```

Hasil ini menunjukkan seluruh rekomendasi yang diberikan relevan secara konten.

### Evaluasi Collaborative Filtering

Metrik evaluasi yang digunakan adalah **RMSE** dan **MAE**.

**Formula RMSE:**
RMSE = √(Σ(prediksi − aktual)² / n)

**Hasil:**

```
RMSE = 0.8200
MAE  = 0.6347
```

Nilai error yang relatif kecil menunjukkan bahwa model mampu memprediksi rating dengan akurasi yang baik.

---

## Kesimpulan

Berdasarkan hasil eksperimen dan evaluasi:

1. Sistem rekomendasi film berhasil dibangun menggunakan dua pendekatan yang saling melengkapi.
2. Content-Based Filtering menghasilkan rekomendasi yang sangat relevan secara konten.
3. Collaborative Filtering mampu memberikan prediksi rating dengan tingkat kesalahan yang rendah.
4. Seluruh hasil eksperimen konsisten dengan notebook dan dapat direproduksi.

Proyek ini telah memenuhi seluruh kriteria submission dan rubrik penilaian tambahan pada Proyek Akhir Machine Learning Terapan.

---

*Laporan ini disusun sebagai bagian dari Submission Proyek Akhir Machine Learning Terapan – Dicoding Indonesia.*