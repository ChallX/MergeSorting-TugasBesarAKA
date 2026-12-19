# ANALISIS PERBANDINGAN MERGE SORT ITERATIVE DAN RECURSIVE PADA AMAZON DELIVERY DATASET

<p align="center">
  <img src="src/graphs/merge_sort_comparison.png" width="850" alt="Grafik Perbandingan Merge Sort Iterative dan Recursive">
</p>

**Tugas Besar Analisis Kompleksitas Algoritma**

## Anggota Kelompok

1. Gley Simon Purba — 103022500066
2. Louis Marchall Jo Heart Cardoso — 103022500003
3. Hirzi Hashfi Almy — 103022530006

---

# 1. Deskripsi Studi Kasus Permasalahan

## 1.1 Latar Belakang

Dalam bidang logistik dan pengiriman, pengelolaan data waktu pengiriman diperlukan untuk membantu proses pengolahan dan analisis informasi pengiriman paket. Salah satu proses yang dapat dilakukan adalah mengurutkan data berdasarkan waktu pengiriman.

Pada tugas ini, digunakan algoritma Merge Sort dengan dua pendekatan, yaitu Iterative (Bottom-Up) dan Recursive (Top-Down). Kedua pendekatan tersebut diimplementasikan untuk mengurutkan data waktu pengiriman dan dibandingkan berdasarkan waktu eksekusinya.

## 1.2 Dataset yang Digunakan

Dataset yang digunakan adalah Amazon Delivery / Logistics Dataset yang diperoleh dari Kaggle.

Dataset ini berisi informasi aktivitas pengiriman paket dengan beberapa atribut, seperti usia kurir, rating kurir, kondisi cuaca, kondisi lalu lintas, jenis kendaraan, wilayah pengiriman, dan waktu pengiriman.

Dataset asli memiliki 43.739 baris data dan 16 kolom. Dalam pengujian ini, atribut `delivery_time` digunakan sebagai data utama yang akan diurutkan.

**Sumber Dataset:**  
https://www.kaggle.com/datasets/sujalsuthar/amazon-delivery-dataset

## 1.3 Permasalahan dan Tujuan

Permasalahan yang diangkat adalah bagaimana mengurutkan data waktu pengiriman paket menggunakan algoritma Merge Sort dengan pendekatan Iterative dan Recursive.

Tujuan pengujian ini adalah:

- Mengimplementasikan Merge Sort Iterative dan Recursive.
- Menganalisis kompleksitas waktu kedua algoritma.
- Membandingkan waktu eksekusi berdasarkan berbagai ukuran dan kondisi input.
- Mengetahui perbedaan performa kedua pendekatan berdasarkan hasil pengujian.

Kedua algoritma memiliki kompleksitas waktu teoritis O(n log n).

# 2. Deskripsi Algoritma

Algoritma yang digunakan dalam penelitian ini adalah Merge Sort dengan dua pendekatan, yaitu Iterative (Bottom-Up) dan Recursive (Top-Down). Keduanya menggunakan metode *divide and conquer*, yaitu membagi data menjadi beberapa bagian, mengurutkan setiap bagian, kemudian menggabungkannya kembali hingga seluruh data terurut.

## 2.1 Merge Sort Iterative (Bottom-Up)

Merge Sort Iterative mengurutkan data tanpa menggunakan pemanggilan fungsi secara rekursif. Proses pengurutan dimulai dari bagian data berukuran satu elemen, kemudian menggabungkan dua bagian yang berdekatan secara bertahap.

Pada implementasinya, variabel `width` digunakan untuk menentukan ukuran bagian yang akan digabungkan. Nilai `width` dimulai dari 1 dan terus dikalikan dua hingga seluruh data berhasil digabungkan. Proses penggabungan dilakukan menggunakan fungsi `merge()` dengan bantuan array sementara.

### Analisis Kompleksitas

- Ukuran input: n, yaitu jumlah data yang akan diurutkan.
- Operasi dasar: perbandingan elemen dan pemindahan elemen saat proses penggabungan.
- Jumlah tahapan penggabungan: ukuran bagian selalu dikalikan dua, sehingga terdapat sekitar log₂(n) tahapan.
- Pada setiap tahapan, seluruh elemen diproses dalam proses penggabungan, sehingga membutuhkan waktu O(n).

Dengan demikian, kompleksitas waktunya adalah:

T(n) = O(n) × O(log n)

T(n) = O(n log n)

## 2.2 Merge Sort Recursive (Top-Down)

Merge Sort Recursive menggunakan pemanggilan fungsi secara berulang untuk membagi data menjadi dua bagian hingga setiap bagian hanya memiliki satu elemen. Setelah mencapai kondisi tersebut, proses penggabungan dilakukan secara bertahap hingga seluruh data kembali menjadi satu bagian yang terurut.

Pada implementasinya, fungsi `divide()` membagi rentang data menjadi dua bagian menggunakan titik tengah (`mid`). Fungsi tersebut memanggil dirinya sendiri untuk mengurutkan kedua bagian, kemudian menggunakan fungsi `merge()` untuk menggabungkan hasilnya.

### Analisis Kompleksitas

- Ukuran input: n, yaitu jumlah data yang akan diurutkan.
- Operasi dasar: perbandingan elemen dan pemindahan elemen saat proses penggabungan.
- Pembagian data: setiap pemanggilan membagi ukuran data menjadi dua bagian, sehingga terdapat dua pemanggilan rekursif dengan ukuran sekitar n/2.
- Penggabungan: proses menggabungkan kembali seluruh elemen membutuhkan waktu O(n).

Relasi rekurensi kompleksitas waktu dapat dituliskan sebagai:

T(n) = 2T(n/2) + O(n)

Dengan kondisi awal T(1) = O(1), penyelesaian relasi tersebut menghasilkan:

T(n) = O(n log n)

## 2.3 Perbandingan Kompleksitas Teoritis

Berdasarkan analisis kedua algoritma, Merge Sort Iterative dan Merge Sort Recursive memiliki kompleksitas waktu yang sama, yaitu O(n log n). Perbedaannya terletak pada cara pembagian data. Pendekatan Iterative menggunakan perulangan untuk memperbesar ukuran bagian yang digabungkan, sedangkan pendekatan Recursive menggunakan pemanggilan fungsi untuk membagi data menjadi dua bagian.

Dari sisi penggunaan memori, keduanya membutuhkan array sementara dengan kompleksitas ruang O(n). Namun, pendekatan Recursive juga menggunakan ruang tambahan untuk pemanggilan fungsi rekursif dengan kompleksitas O(log n), sedangkan pendekatan Iterative tidak menggunakan tumpukan pemanggilan rekursif.

# 3. Grafik Perbandingan Running Time

Pengujian dilakukan untuk membandingkan waktu eksekusi Merge Sort Iterative dan Merge Sort Recursive berdasarkan jumlah data dan kondisi susunan input. Setiap pengujian dilakukan sebanyak lima kali untuk memperoleh hasil yang lebih konsisten.

## 3.1 Pengujian Menggunakan Data Acak

Pengujian pertama menggunakan data dari kolom `delivery_time` pada Amazon Delivery Dataset. Jumlah data yang diuji bervariasi, mulai dari 100 hingga 43.739 elemen. Kedua algoritma dijalankan pada ukuran input yang sama dan waktu eksekusinya dihitung berdasarkan rata-rata dari lima pengujian.

Berdasarkan hasil pengujian, waktu eksekusi kedua algoritma meningkat seiring bertambahnya jumlah data. Pada ukuran input 43.739 elemen, Merge Sort Iterative membutuhkan waktu rata-rata sekitar 75,62 ms, sedangkan Merge Sort Recursive membutuhkan sekitar 78,34 ms.

### 3.1 Grafik Perbandingan Running Time pada Dataset Amazon Delivery

<p align="center">
  <img src="src/graphs/merge_sort_comparison.png" width="850" alt="Grafik Perbandingan Running Time pada Dataset Amazon Delivery">
</p>

## 3.2 Pengujian Berdasarkan Kondisi Input

Pengujian kedua dilakukan untuk mengetahui performa kedua algoritma pada tiga kondisi susunan data, yaitu:

1. Best Case (Sorted): data sudah tersusun secara berurutan.
2. Average Case (Random): data disusun secara acak.
3. Worst Case (Reverse Sorted): data disusun secara terbalik.

Pengujian menggunakan ukuran input yang bervariasi, mulai dari 100 hingga 43.739 elemen. Setiap pengujian dilakukan sebanyak lima kali, kemudian nilai median waktu eksekusi digunakan sebagai hasil pengukuran.

### 3.2 Grafik Perbandingan Running Time pada Best Case (Sorted)

<p align="center">
  <img src="src/graphs/Best_Case_Sorted.png" width="850" alt="Grafik Best Case Sorted">
</p>

### 3.3 Grafik Perbandingan Running Time pada Average Case (Random)

<p align="center">
  <img src="src/graphs/Average_Case_Random.png" width="850" alt="Grafik Average Case Random">
</p>

### 3.4 Grafik Perbandingan Running Time pada Worst Case (Reverse Sorted)

<p align="center">
  <img src="src/graphs/Worst_Case_Reverse_Sorted.png" width="850" alt="Grafik Worst Case Reverse Sorted">
</p>

## 3.3 Ringkasan Hasil Pengujian

Pada ukuran input terbesar, yaitu 43.739 elemen, diperoleh hasil sebagai berikut:

| Kondisi Input | Iterative (ms) | Recursive (ms) |
|---|---:|---:|
| Dataset Amazon | 75,62 | 78,34 |
| Best Case (Sorted) | 63,66 | 64,91 |
| Average Case (Random) | 75,68 | 77,93 |
| Worst Case (Reverse Sorted) | 66,90 | 69,40 |

Hasil pengujian menunjukkan bahwa waktu eksekusi kedua algoritma relatif berdekatan pada seluruh kondisi input. Merge Sort Iterative memperoleh waktu eksekusi lebih rendah pada ukuran input terbesar dalam keempat pengujian tersebut.

# 4. Analisis Perbandingan Kedua Algoritma

Berdasarkan hasil pengujian, Merge Sort Iterative dan Merge Sort Recursive menunjukkan pola peningkatan waktu eksekusi yang relatif serupa. Semakin besar jumlah data yang diurutkan, semakin lama waktu yang dibutuhkan oleh kedua algoritma.

## 4.1 Perbandingan Waktu Eksekusi

Pada pengujian menggunakan Amazon Delivery Dataset dengan 43.739 elemen, Merge Sort Iterative membutuhkan waktu 75,62 ms, sedangkan Merge Sort Recursive membutuhkan waktu 78,34 ms. Hasil tersebut menunjukkan bahwa pendekatan Iterative memiliki waktu eksekusi lebih rendah sekitar 3,47% dibandingkan pendekatan Recursive.

Hasil serupa juga terlihat pada pengujian tiga kondisi input. Pada ukuran input terbesar, Merge Sort Iterative menghasilkan waktu eksekusi lebih rendah dibandingkan Recursive pada kondisi Sorted, Random, maupun Reverse Sorted.

Perbedaan waktu eksekusi antara kedua algoritma relatif kecil. Hal ini menunjukkan bahwa keduanya memiliki performa yang cukup berdekatan dalam mengurutkan data pada berbagai kondisi input.

## 4.2 Analisis Berdasarkan Kompleksitas Teoritis

Berdasarkan analisis pada bagian sebelumnya, kedua algoritma memiliki kompleksitas waktu O(n log n). Hasil pengujian menunjukkan bahwa waktu eksekusi meningkat seiring bertambahnya jumlah data, sesuai dengan karakteristik kompleksitas tersebut.

Pada Merge Sort Iterative, proses pengurutan dilakukan melalui tahapan penggabungan yang ukuran bagiannya terus meningkat. Sementara itu, Merge Sort Recursive membagi data menjadi dua bagian melalui pemanggilan fungsi secara berulang sebelum menggabungkan hasilnya.

Walaupun memiliki pendekatan yang berbeda, keduanya tetap memproses seluruh elemen pada setiap tahapan penggabungan. Oleh karena itu, keduanya memiliki pertumbuhan kompleksitas waktu yang sama.

## 4.3 Kesimpulan Perbandingan

Berdasarkan hasil implementasi dan pengujian, Merge Sort Iterative memperoleh waktu eksekusi yang sedikit lebih rendah pada ukuran input terbesar dalam seluruh skenario pengujian. Namun, selisih waktu tersebut relatif kecil sehingga belum menunjukkan perbedaan performa yang signifikan.

Dengan demikian, kedua pendekatan memiliki kemampuan pengurutan dan kompleksitas waktu yang setara secara teoritis. Merge Sort Iterative menunjukkan hasil waktu eksekusi yang sedikit lebih baik pada pengujian yang dilakukan, sedangkan Merge Sort Recursive memiliki pendekatan pembagian data yang lebih langsung melalui pemanggilan fungsi rekursif.

# 5. Referensi

Suthar, S. (2024). *Amazon Delivery Dataset*. Kaggle.  
https://www.kaggle.com/datasets/sujalsuthar/amazon-delivery-dataset
