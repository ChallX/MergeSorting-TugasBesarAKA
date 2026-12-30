# ANALISIS PERBANDINGAN BINARY SEARCH ITERATIVE DAN RECURSIVE PADA FIFA 23 DATASET

<p align="center">
  <img src="results/best_case.png" width="850" alt="Grafik Binary Search Best Case">
</p>

**Tugas Besar Analisis Kompleksitas Algoritma**

## Anggota Kelompok

1. Gley Simon Purba — 103022500066
2. Louis Marchall Jo Heart Cardoso — 103022500003
3. Hirzi Hashfi Almy — 103022530006

---

# 1. Deskripsi Studi Kasus Permasalahan

## 1.1 Latar Belakang

Dalam permainan sepak bola FIFA 23, setiap pemain memiliki atribut yang digunakan untuk menggambarkan kemampuan pemain, salah satunya adalah Overall Rating. Overall Rating merupakan nilai yang menunjukkan tingkat kemampuan pemain secara keseluruhan.

Pencarian data pemain berdasarkan nilai Overall Rating dapat dilakukan menggunakan algoritma pencarian. Pada tugas ini, digunakan algoritma Binary Search dengan dua pendekatan, yaitu Iterative dan Recursive.

Kedua pendekatan tersebut diimplementasikan untuk mencari nilai Overall Rating pada dataset FIFA 23 dan dibandingkan berdasarkan waktu eksekusinya.

## 1.2 Dataset yang Digunakan

Dataset yang digunakan adalah FIFA 23 Official Data yang berisi informasi pemain sepak bola beserta atributnya.

Dataset memiliki 17.660 baris data dan 29 kolom. Atribut yang digunakan dalam implementasi Binary Search adalah overall.

Data telah diurutkan secara ascending berdasarkan atribut overall sebelum digunakan dalam proses pencarian.

**Sumber Dataset:**
https://www.kaggle.com/datasets/bryanb/fifa-player-stats-database

## 1.3 Permasalahan dan Tujuan

Permasalahan yang diangkat adalah bagaimana mencari data pemain berdasarkan Overall Rating menggunakan algoritma Binary Search dengan pendekatan Iterative dan Recursive.

Tujuan pengujian ini adalah:

- Mengimplementasikan Binary Search Iterative dan Recursive.
- Menganalisis kompleksitas waktu kedua algoritma.
- Membandingkan waktu eksekusi berdasarkan berbagai ukuran dataset.
- Mengetahui perbedaan performa kedua pendekatan berdasarkan hasil pengujian.
- Mengimplementasikan kedua algoritma dalam aplikasi berbasis web.

Kedua algoritma memiliki kompleksitas waktu teoritis O(log n) pada Average Case dan Worst Case, serta O(1) pada Best Case.

# 2. Deskripsi Algoritma

Algoritma yang digunakan dalam penelitian ini adalah Binary Search dengan dua pendekatan, yaitu Iterative dan Recursive.

Binary Search merupakan algoritma pencarian yang bekerja pada data terurut dengan membandingkan nilai target terhadap elemen tengah. Jika target tidak ditemukan, ruang pencarian dibagi menjadi dua bagian dan pencarian dilanjutkan pada bagian yang sesuai.

## 2.1 Binary Search Iterative

Binary Search Iterative menggunakan perulangan untuk melakukan proses pencarian.

Pada implementasinya, variabel low digunakan untuk menentukan batas bawah pencarian, high untuk menentukan batas atas, dan mid untuk menentukan posisi tengah.

Jika nilai pada posisi tengah sama dengan target, pencarian berhasil. Jika nilai tengah lebih kecil dari target, pencarian dilanjutkan pada bagian kanan. Sebaliknya, jika nilai tengah lebih besar dari target, pencarian dilanjutkan pada bagian kiri.

Proses tersebut dilakukan hingga target ditemukan atau ruang pencarian sudah tidak tersedia.

### Analisis Kompleksitas

- Ukuran input: n, yaitu jumlah data yang dicari.
- Operasi dasar: perbandingan nilai target dengan elemen tengah.
- Setiap iterasi mengurangi ruang pencarian menjadi sekitar setengah ukuran sebelumnya.
- Jumlah iterasi maksimum bertumbuh secara logaritmik terhadap ukuran dataset.

# 3. Grafik Perbandingan Running Time

Pengujian dilakukan untuk membandingkan waktu eksekusi Binary Search Iterative dan Binary Search Recursive berdasarkan ukuran dataset dan skenario pencarian.

Ukuran dataset yang diuji dimulai dari 100 data hingga keseluruhan dataset yang berjumlah 17.660 data.

## 3.1 Pengujian Berdasarkan Ukuran Dataset

Pengujian dilakukan pada berbagai ukuran dataset untuk mengetahui pengaruh jumlah data terhadap waktu eksekusi kedua algoritma.

Grafik Perbandingan Running Time

<p align="center">   <img src="results/best_case.png" width="850" alt="Grafik Best Case"> </p>

<p align="center">   <img src="results/average_case.png" width="850" alt="Grafik Average Case"> </p>

<p align="center">   <img src="results/worst_case.png" width="850" alt="Grafik Worst Case"> </p>

## 3.2 Ringkasan Hasil Pengujian

Pengujian dilakukan dengan membandingkan waktu eksekusi Binary Search Iterative dan Recursive pada ukuran dataset yang sama.

Hasil benchmark disimpan dalam file results/benchmark_results.csv dan digunakan sebagai sumber data visualisasi.

Berdasarkan hasil pengujian, Binary Search Iterative memiliki waktu eksekusi yang lebih rendah dibandingkan Binary Search Recursive pada beberapa hasil pengukuran.

Namun, perbedaan waktu eksekusi tersebut perlu dianalisis dengan mempertimbangkan karakteristik kedua algoritma dan kompleksitas teoritisnya.

# 4. Analisis Perbandingan Kedua Algoritma

