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

## 2.2 Binary Search Recursive

Binary Search Recursive menggunakan pemanggilan fungsi secara berulang untuk melakukan proses pencarian.

Pada setiap pemanggilan, algoritma menentukan posisi tengah dan membandingkan nilainya dengan target. Jika target belum ditemukan, fungsi akan dipanggil kembali pada setengah bagian array yang sesuai.

Proses rekursi berlanjut hingga target ditemukan atau batas bawah pencarian melebihi batas atas, yang menandakan target tidak terdapat dalam array.

# 3. Analisis Kompleksitas Algoritma

Analisis kompleksitas dilakukan untuk mengetahui efisiensi Binary Search Iterative dan Binary Search Recursive berdasarkan ukuran input yang digunakan. Analisis mencakup Best Case, Average Case, dan Worst Case dengan memperhatikan jumlah operasi atau perbandingan yang dilakukan selama proses pencarian.

## 3.1 Analisis Binary Search Iterative

### a. Best Case

Best Case terjadi ketika elemen yang dicari langsung ditemukan pada posisi tengah saat pemeriksaan pertama. Pada kondisi ini, algoritma hanya melakukan satu kali perbandingan sebelum mengembalikan indeks elemen yang ditemukan.

Jumlah perbandingan:

C(n) = 1

Karena jumlah operasi tidak bergantung pada ukuran input, kompleksitas waktunya adalah:

T(n) = O(1)

### b. Average Case

Average Case terjadi ketika elemen yang dicari ditemukan setelah beberapa kali proses pembagian ruang pencarian. Pada setiap iterasi, ukuran ruang pencarian berkurang menjadi sekitar setengah dari ukuran sebelumnya.

Dengan demikian, ukuran ruang pencarian akan berkurang dengan pola:

n, n/2, n/4, n/8, ...

Hal tersebut menunjukkan bahwa jumlah iterasi bertambah secara logaritmik terhadap ukuran input.

Kompleksitas waktu Average Case adalah:

T(n) = O(log n)

### c. Worst Case

Worst Case terjadi ketika pencarian membutuhkan jumlah iterasi paling banyak, yaitu ketika ruang pencarian terus dibagi menjadi dua hingga target ditemukan pada tahap terakhir atau ruang pencarian menjadi kosong.

Misalkan ukuran input awal adalah n, maka ukuran ruang pencarian pada setiap iterasi adalah:
- Iterasi 1 = n
- Iterasi 2 = n/2
- Iterasi 3 = n/4
- Iterasi 4 = n/8
- ...
- Iterasi ke-k = n/2^(k-1)
Untuk menentukan jumlah iterasi, kita mencari kondisi ketika ukuran ruang pencarian mencapai satu elemen atau kurang.

n / 2^k ≤ 1

Sehingga:

n ≤ 2^k

Dengan mengambil logaritma basis 2:

log₂(n) ≤ k

Jumlah iterasi bertambah secara logaritmik terhadap ukuran input.

Dengan demikian, kompleksitas waktu Worst Case adalah:

T(n) = O(log n)

Dalam benchmark, Worst Case diuji menggunakan target min(arr) - 1, yaitu nilai yang lebih kecil dari seluruh elemen array sehingga target tidak ditemukan dan pencarian berlangsung hingga ruang pencarian habis. Target ini merupakan skenario pencarian gagal, tetapi tidak selalu menjamin jumlah perbandingan maksimum untuk setiap ukuran array.

## 3.2 Analisis Binary Search Recursive

### a. Best Case
Best Case terjadi ketika elemen yang dicari langsung ditemukan pada posisi tengah dalam pemanggilan fungsi pertama. Algoritma tidak perlu melakukan pemanggilan rekursif berikutnya karena target sudah ditemukan.

Jumlah perbandingan:

C(n) = 1

Karena jumlah operasi bersifat konstan dan tidak bergantung pada ukuran input, kompleksitas waktunya adalah:

T(n) = O(1)

### b. Average Case
Average Case terjadi ketika elemen yang dicari ditemukan setelah beberapa pemanggilan rekursif. Setiap pemanggilan membagi ruang pencarian menjadi sekitar setengah dari ukuran sebelumnya.

Oleh karena itu, jumlah pemanggilan rekursif secara rata-rata bertumbuh secara logaritmik terhadap ukuran input.

Kompleksitas waktu Average Case adalah:

T(n) = O(log n)

### c. Worst Case

Worst Case terjadi ketika proses pencarian membutuhkan pemanggilan rekursif paling banyak hingga target ditemukan atau kondisi penghentian rekursi terpenuhi.

Setiap pemanggilan rekursif membagi ukuran ruang pencarian menjadi sekitar setengah. Oleh karena itu, relasi rekurens yang diperoleh adalah:

T(n) = T(n/2) + c

Keterangan:
- T(n) merupakan waktu penyelesaian untuk ukuran input n.
- T(n/2) merupakan waktu penyelesaian untuk setengah ukuran input sebelumnya.
- c merupakan konstanta yang mewakili operasi pada setiap pemanggilan fungsi.
Langkah 1: Mengembangkan persamaan

Persamaan awal:

T(n) = T(n/2) + c

Substitusi T(n/2):

T(n) = T(n/4) + c + c

T(n) = T(n/4) + 2c

Kembangkan kembali:

T(n) = T(n/8) + 3c

Kembangkan sekali lagi:

T(n) = T(n/16) + 4c

Langkah 2: Menentukan pola persamaan

Dari hasil pengembangan tersebut, diperoleh pola:

T(n) = T(n/2^k) + kc

Langkah 3: Menentukan kondisi penghentian rekursi

Proses rekursi berhenti ketika ukuran ruang pencarian mencapai satu elemen.

n/2^k = 1

Sehingga:

n = 2^k

Dengan mengambil logaritma basis 2:

k = log₂(n)

Langkah 4: Substitusi nilai k

Masukkan nilai k ke persamaan sebelumnya:

T(n) = T(1) + c log₂(n)

Karena T(1) dan c merupakan konstanta, kompleksitas waktunya adalah:

T(n) = O(log n)

## 3.3 Ringkasan Kompleksitas

Berdasarkan analisis kedua implementasi, diperoleh ringkasan kompleksitas waktu sebagai berikut:

<table>
    <thead>
        <tr>
            <th>Kondisi</th>
            <th>Binary Search Iterative</th>
            <th>Binary Search Recursive</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Best Case</td>
            <td>O(1)</td>
            <td>O(1)</td>
        </tr>
        <tr>
            <td>Average Case</td>
            <td>O(log n)</td>
            <td>O(log n)</td>
        </tr>
        <tr>
            <td>Worst Case</td>
            <td>O(log n)</td>
            <td>O(log n)</td>
        </tr>
    </tbody>
</table>

Kedua implementasi memiliki kelas kompleksitas waktu yang sama karena menggunakan prinsip pencarian dengan membagi ruang pencarian menjadi dua pada setiap tahap. Perbedaan keduanya terletak pada mekanisme implementasi, yaitu penggunaan perulangan pada versi Iterative dan pemanggilan fungsi secara berulang pada versi Recursive.

# 4. Grafik Perbandingan Running Time

Pengujian dilakukan untuk membandingkan waktu eksekusi Binary Search Iterative dan Binary Search Recursive berdasarkan ukuran dataset dan skenario pencarian.

Ukuran dataset yang diuji dimulai dari 100 data hingga keseluruhan dataset yang berjumlah 17.660 data. Hasil benchmark disimpan dalam file results/benchmark_results.csv dan digunakan sebagai sumber data visualisasi.

## 4.1 Pengujian Berdasarkan Ukuran Dataset

Pengujian dilakukan pada berbagai ukuran dataset untuk mengetahui pengaruh jumlah data terhadap waktu eksekusi kedua algoritma.

### Best Case

<p align="center">
  <img src="results/best_case.png" width="850" alt="Grafik Best Case">
</p>
Best Case menggunakan elemen tengah array sebagai target pencarian. Pada kondisi ini, target ditemukan pada pemeriksaan pertama.

### Average Case

<p align="center">
  <img src="results/average_case.png" width="850" alt="Grafik Average Case">
</p>
Average Case menggunakan 100 target yang diambil secara acak tanpa pengulangan dari nilai dalam array. Waktu eksekusi yang ditampilkan merupakan rata-rata waktu pencarian dari target-target tersebut.

### Worst Case

<p align="center">
  <img src="results/worst_case.png" width="850" alt="Grafik Worst Case">
</p>
Worst Case menggunakan target min(arr) - 1, yaitu nilai yang lebih kecil dari seluruh elemen array. Target tidak ditemukan sehingga pencarian berlanjut sampai ruang pencarian habis.

## 4.2 Ringkasan Hasil Pengujian

Pengujian dilakukan dengan membandingkan waktu eksekusi Binary Search Iterative dan Recursive pada ukuran dataset yang sama.

Hasil benchmark disimpan dalam file results/benchmark_results.csv dan digunakan sebagai sumber data visualisasi.

Berdasarkan hasil pengujian, waktu eksekusi Binary Search Iterative dan Recursive dapat berbeda meskipun keduanya memiliki kompleksitas waktu teoritis yang sama. Perbedaan tersebut dapat dipengaruhi oleh overhead pemanggilan fungsi rekursif dan kondisi pengukuran waktu.

# 5. Analisis Perbandingan Kedua Algoritma

Binary Search Iterative dan Recursive memiliki kompleksitas waktu teoritis yang sama, yaitu O(1) pada Best Case dan O(log n) pada Average Case serta Worst Case. Hal ini disebabkan keduanya menggunakan prinsip pembagian ruang pencarian menjadi dua bagian pada setiap tahap.

Perbedaan utama terletak pada mekanisme implementasi. Binary Search Iterative menggunakan perulangan untuk mengatur proses pencarian, sedangkan Binary Search Recursive menggunakan pemanggilan fungsi secara berulang.

Pada pendekatan Recursive, setiap pemanggilan fungsi membutuhkan penggunaan stack untuk menyimpan informasi pemanggilan. Hal tersebut dapat menimbulkan overhead tambahan dibandingkan pendekatan Iterative. Sementara itu, pendekatan Iterative menggunakan variabel batas pencarian yang diperbarui pada setiap iterasi.

Hasil benchmark digunakan untuk melihat perbedaan waktu eksekusi aktual kedua pendekatan pada berbagai ukuran dataset. Waktu eksekusi dapat berubah tergantung lingkungan pengujian, sehingga hasil eksperimen merupakan pengukuran empiris dan bukan pengganti analisis kompleksitas teoritis.

# 6. Implementasi Aplikasi Web

Kedua algoritma diimplementasikan dalam aplikasi berbasis web menggunakan Streamlit. Aplikasi menyediakan fitur pencarian pemain berdasarkan Overall Rating serta halaman analisis benchmark.

Pada fitur Player Search, pengguna dapat memilih algoritma Binary Search Iterative atau Recursive, memasukkan nilai Overall Rating, dan melihat data pemain yang ditemukan beserta waktu eksekusi pencarian.

Pada fitur Benchmark Analysis, pengguna dapat memilih skenario Best Case, Average Case, atau Worst Case. Aplikasi menampilkan grafik perbandingan waktu eksekusi kedua algoritma berdasarkan ukuran dataset dan tabel hasil benchmark.

# 7. Referensi

- Dataset FIFA 23 Official Data: https://www.kaggle.com/datasets/bryanb/fifa-player-stats-database
- Python Documentation: https://docs.python.org/3/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Streamlit Documentation: https://docs.streamlit.io/