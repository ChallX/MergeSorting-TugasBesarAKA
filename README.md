<h1>Analisis dan Perbandingan Algoritma Merge Sort Iterative dan Recursive pada Amazon Delivery Dataset</h1>

<h3>1. Deskripsi Proyek </h3>
<p>Proyek ini merupakan implementasi dan analisis algoritma Merge Sort menggunakan dua pendekatan, yaitu Iterative (Bottom-Up) dan Recursive (Top-Down). Pengujian dilakukan untuk membandingkan performa kedua algoritma berdasarkan ukuran input, dataset nyata, dan kondisi input yang berbeda.

Studi kasus yang digunakan adalah Amazon Delivery Dataset, dengan fokus pengurutan data berdasarkan atribut delivery_time.

Proyek ini dikembangkan sebagai bagian dari tugas mata kuliah Analisis Kompleksitas Algoritma (AKA).</p>

<h3>2. Latar Belakang</h3>
<p>Pengurutan data merupakan salah satu operasi penting dalam pengolahan informasi. Pada sistem logistik dan pengiriman, data waktu pengiriman dapat diurutkan untuk membantu proses analisis dan pengelolaan informasi pengiriman.

Merge Sort merupakan algoritma pengurutan berbasis pendekatan Divide and Conquer. Algoritma ini membagi data menjadi bagian yang lebih kecil, mengurutkan setiap bagian, kemudian menggabungkannya kembali hingga seluruh data terurut.

Merge Sort dapat diimplementasikan menggunakan pendekatan rekursif maupun iteratif. Meskipun keduanya memiliki kompleksitas waktu yang sama secara teoritis, perbedaan mekanisme implementasi dapat memengaruhi waktu eksekusi aktual.

Oleh karena itu, proyek ini bertujuan untuk mengimplementasikan dan membandingkan kedua pendekatan Merge Sort melalui pengujian eksperimental.</p>

<h3>3. Tujuan</h3>
<p>Tujuan dari proyek ini adalah:</p>
<ul>
<li>Mengimplementasikan Merge Sort Iterative dan Recursive.</li>
<li>Memahami mekanisme pengurutan menggunakan pendekatan Divide and Conquer.</li>
<li>Mengukur running time kedua algoritma pada berbagai ukuran input.</li>
<li>Membandingkan performa algoritma menggunakan Amazon Delivery Dataset.</li>
<li>Menguji performa algoritma pada kondisi input terurut, acak, dan terurut terbalik.</li>
<li>Menganalisis kompleksitas waktu algoritma secara teoritis dan eksperimental.</li>
<li>Menyediakan aplikasi berbasis web untuk menampilkan hasil sorting, benchmark, dan visualisasi grafik.</li>
</ul>

<h3>4. Dataset</h3>
<p>Dataset yang digunakan adalah Amazon Delivery Dataset.</p>
<table>
  <tr>
    <th>Informasi</th>
    <th>Keterangan</th>
  </tr>
  <tr>
    <td>Nama Dataset</td>
    <td>Amazon Delivery Dataset</td>
  </tr>
  <tr>
    <td>Jumlah Data</td>
    <td>43.739 baris</td>
  </tr>
  <tr>
    <td>Jumlah Atribut</td>
    <td>16 Kolom</td>
  </tr>
  <tr>
    <td>Atribut Pengukuran</td>
    <td>delivery_time</td>
  </tr>
</table>

<h3>5. Algoritma </h3>
<h4>5.1 Merge Sort Iterative</h4>
<p>Merge Sort Iterative menggunakan pendekatan Bottom-Up. Algoritma memulai pengurutan dari bagian data berukuran kecil, kemudian menggabungkan bagian-bagian tersebut secara bertahap hingga seluruh data terurut.</p>
<p>Proses dimulai dengan ukuran subarray 1, kemudian meningkat menjadi 2, 4, 8, dan seterusnya.</p>
<p>Tahapan:</p>
<ol>
  <li>Membagi data menjadi subarray berukuran kecil.</li>
  <li>Menggabungkan dua subarray yang telah terurut.</li>
  <li>Meningkatkan ukuran subarray pada iterasi berikutnya.</li>
  <li>Mengulangi proses hingga seluruh data terurut.</li>
</ol>

<h4>5.2 Merge Sort Recursive</h4>
<p>Merge Sort Recursive menggunakan pendekatan Top-Down dengan memanfaatkan rekursi.</p>
<p>Tahapan:</p>
<ol>
  <li>Membagi array menjadi dua bagian.</li>
  <li>Memanggil fungsi rekursif untuk mengurutkan bagian kiri.</li>
  <li>Memanggil fungsi rekursif untuk mengurutkan bagian kanan.</li>
  <li>Menggabungkan kedua bagian yang telah terurut.</li>
  <li>Mengulangi proses hingga array terurut sepenuhnya.</li>
</ol>

<h3>6. Implementasi</h3>
<p>Proyek dikembangkan menggunakan Python dengan algoritma Merge Sort yang diimplementasikan secara manual</p>
<p>Teknologi yang digunakan</p>
<ul>
  <li>Python</li>
  <li>Pandas</li>
  <li>Streamlit</li>
  <li>Matploblib</li>
  <li>OpenPyXL</li>
  <li>Git dan Github</li>
</ul>

<h3>7. Pengujian</h3>
<p>Pengujian dilakukan untuk mengamati performa kedua algoritma pada beberapa skenario.</p>
<h4>7.1 Benchmark Ukuran Input</h4>
<p>Pengujian dilakukan pada berbagai ukuran input:</p>
<ul>
  <li>100 data</li>
  <li>500 data</li>
  <li>1000 data</li>
  <li>5000 data</li>
  <li>10000 data</li>
  <li>20000 data</li>
  <li>30000 data</li>
  <li>40000 data</li>
  <li>43739 data</li>
</ul>
