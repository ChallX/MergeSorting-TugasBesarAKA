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