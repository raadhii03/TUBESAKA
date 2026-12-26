# Analisis Perbandingan Kompleksitas Insertion Sort dan Merge Sort pada Pengurutan Data Gaji Lowongan Kerja LinkedIn

## 1. Identitas

| Keterangan | Informasi |
|---|---|
| Nama | Raadhii Dhiyaa Ulhaq Zhafir Maulana |
| NIM | 103022400054 |
| Jenis Pengerjaan | Individu |

## 2. Deskripsi Studi Kasus

Pengurutan data merupakan salah satu proses penting dalam pengolahan data, terutama ketika jumlah data yang digunakan cukup besar. Salah satu contoh penerapannya adalah pengurutan informasi gaji pada lowongan pekerjaan.

Pada proyek ini, studi kasus yang digunakan adalah pengurutan data gaji lowongan pekerjaan berdasarkan dataset LinkedIn Job Postings 2023–2024. Data gaji diambil dari kolom `normalized_salary` yang berisi nilai gaji yang telah dinormalisasi.

Permasalahan yang diangkat adalah bagaimana memilih algoritma pengurutan yang lebih efisien ketika digunakan untuk mengurutkan data gaji dengan ukuran dan kondisi data yang berbeda.

Untuk menyelesaikan permasalahan tersebut, dilakukan implementasi dan perbandingan dua algoritma, yaitu Insertion Sort dan Merge Sort. Perbandingan dilakukan berdasarkan waktu eksekusi dan jumlah perbandingan elemen.

## 3. Algoritma yang Digunakan

### 3.1 Insertion Sort

Insertion Sort merupakan algoritma pengurutan yang bekerja dengan mengambil elemen satu per satu, kemudian menyisipkannya ke posisi yang sesuai pada bagian data yang telah terurut.

Algoritma ini memiliki cara kerja sederhana dan cocok digunakan pada data berukuran kecil atau data yang hampir terurut.

**Alasan pemilihan:**

Insertion Sort dipilih sebagai algoritma pembanding karena memiliki implementasi yang sederhana dan dapat menunjukkan bagaimana pertumbuhan jumlah operasi memengaruhi waktu pengurutan ketika ukuran data bertambah.

### 3.2 Merge Sort

Merge Sort merupakan algoritma pengurutan yang menggunakan pendekatan Divide and Conquer. Algoritma ini membagi data menjadi beberapa bagian kecil, mengurutkan setiap bagian, kemudian menggabungkannya kembali menjadi satu kumpulan data yang terurut.

**Alasan pemilihan:**

Merge Sort dipilih karena memiliki kompleksitas waktu yang lebih stabil pada berbagai kondisi data. Algoritma ini relevan untuk pengurutan data gaji dalam jumlah besar sehingga dapat dibandingkan dengan Insertion Sort.

Kedua algoritma diimplementasikan secara manual menggunakan Python tanpa memanfaatkan fungsi pengurutan bawaan sebagai algoritma utama.

## 4. Cara Menjalankan Aplikasi

### 4.1 Persyaratan

- Python 3
- pip
- Library Pandas
- Library Matplotlib
- Library NumPy
- Tkinter (tersedia pada instalasi Python yang mendukung Tkinter)

### 4.2 Instalasi

Clone repository GitHub:

```bash
git clone https://github.com/raadhii03/TUBESAKA.git
```

Masuk ke direktori proyek:

```bash
cd TUBESAKA
```

Buat virtual environment:

```bash
python -m venv venv
```

Aktifkan virtual environment pada Windows:

```powershell
venv\Scripts\activate
```

Instal library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

Unduh dataset LinkedIn Job Postings 2023–2024 dari Kaggle:

https://www.kaggle.com/datasets/arshkon/linkedin-job-postings

Ekstrak dataset ke dalam folder `archive/` sehingga file `postings.csv` berada pada lokasi yang sesuai dengan konfigurasi program.

### 4.3 Menjalankan Aplikasi

Jalankan aplikasi desktop:

```bash
python src/app.py
```

Untuk menjalankan eksperimen:

```bash
python -m src.utils.benchmark
```

Untuk menghasilkan grafik:

```bash
python -m src.utils.plot_results
```

## 5. Screenshot Aplikasi

Screenshot berikut digunakan untuk memperlihatkan tampilan dan fitur aplikasi ketika dijalankan.

### 5.1 Halaman Dasbor

![Tampilan Dasbor](screenshots/dashboard.png)

Halaman Dasbor menampilkan ringkasan aplikasi, jumlah algoritma yang digunakan, ukuran data pengujian, dan informasi hasil eksperimen.

### 5.2 Halaman Algoritma

![Tampilan Algoritma](screenshots/algoritma.png)

Halaman Algoritma memberikan penjelasan mengenai cara kerja Insertion Sort dan Merge Sort beserta kompleksitas teoritis masing-masing algoritma.

### 5.3 Halaman Eksperimen

![Tampilan Eksperimen](screenshots/eksperimen.png)

Halaman Eksperimen menampilkan hasil pengujian dalam bentuk tabel. Pengguna dapat menerapkan filter berdasarkan algoritma, ukuran data, dan kondisi pengujian, serta memuat ulang hasil terbaru.

### 5.4 Halaman Analisis

![Tampilan Analisis](screenshots/analisis.png)

Halaman Analisis menampilkan visualisasi perbandingan waktu eksekusi, jumlah perbandingan, dan pertumbuhan kompleksitas algoritma.

## 6. Grafik Perbandingan Running Time

Grafik berikut menunjukkan perbandingan waktu eksekusi Insertion Sort dan Merge Sort berdasarkan hasil eksperimen.

![Grafik Perbandingan Running Time](results/graphs/execution_time.png)

Grafik digunakan untuk mengamati perubahan waktu eksekusi kedua algoritma ketika ukuran data bertambah.

Selain grafik waktu eksekusi, aplikasi juga menghasilkan visualisasi jumlah perbandingan elemen dan pertumbuhan kompleksitas.

### 6.1 Grafik Jumlah Perbandingan

![Grafik Jumlah Perbandingan](results/graphs/comparison_count.png)

### 6.2 Grafik Pertumbuhan Kompleksitas

![Grafik Pertumbuhan Kompleksitas](results/graphs/complexity_growth.png)

## 7. Analisis Kelas Kompleksitas Algoritma

Berikut merupakan rangkuman kompleksitas teoritis kedua algoritma.

| Algoritma | Best Case | Average Case | Worst Case | Space Complexity |
|---|---|---|---|---|
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |

Keterangan:

- Best Case merupakan kondisi ketika algoritma menghadapi kondisi data yang paling menguntungkan.
- Average Case merupakan kondisi ketika algoritma menghadapi kondisi data secara umum.
- Worst Case merupakan kondisi ketika algoritma menghadapi kondisi data yang paling tidak menguntungkan.

## 8. Analisis Perbandingan Kedua Algoritma

Berdasarkan hasil eksperimen, Insertion Sort menunjukkan kinerja yang baik pada kondisi data yang sudah terurut. Hal ini sesuai dengan kompleksitas best case Insertion Sort, yaitu O(n).

Namun, ketika data berada dalam kondisi acak maupun terurut secara terbalik, jumlah perbandingan dan waktu eksekusi Insertion Sort meningkat seiring bertambahnya ukuran data. Kondisi tersebut sesuai dengan kompleksitas average case dan worst case sebesar O(n²).

Sementara itu, Merge Sort memiliki pertumbuhan kompleksitas waktu O(n log n) pada kondisi terbaik, rata-rata, maupun terburuk. Hal ini membuat performanya relatif lebih stabil ketika ukuran data bertambah.

Dari hasil perbandingan tersebut, Merge Sort lebih sesuai digunakan untuk pengurutan data berukuran besar, sedangkan Insertion Sort dapat digunakan pada data berukuran kecil atau sudah hampir terurut.

Hasil eksperimen juga perlu dipahami dengan mempertimbangkan bahwa waktu eksekusi dapat dipengaruhi oleh spesifikasi perangkat, kondisi sistem, dan proses pengukuran. Oleh karena itu, jumlah perbandingan digunakan sebagai indikator tambahan untuk mendukung analisis kompleksitas algoritma.

## 9. Kesimpulan

Berdasarkan implementasi dan pengujian yang dilakukan, dapat disimpulkan bahwa Insertion Sort dan Merge Sort memiliki karakteristik serta tingkat efisiensi yang berbeda.

Insertion Sort lebih sederhana dan memiliki performa yang baik pada data berukuran kecil atau sudah terurut. Sebaliknya, Merge Sort memiliki kompleksitas waktu yang lebih efisien untuk ukuran data yang lebih besar.

Dengan demikian, pemilihan algoritma pengurutan perlu disesuaikan dengan ukuran dan kondisi data yang akan diproses.

## 10. Referensi

1. Arshkon. (2023). *LinkedIn Job Postings 2023–2024*. Kaggle. https://www.kaggle.com/datasets/arshkon/linkedin-job-postings

2. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.

3. Python Software Foundation. *Python Documentation*. https://docs.python.org/3/

4. Matplotlib Development Team. *Matplotlib Documentation*. https://matplotlib.org/stable/

5. pandas Development Team. *pandas Documentation*. https://pandas.pydata.org/docs/