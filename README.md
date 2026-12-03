# manajemen-tugas-mahasiswa
## Fitur Aplikasi
- Menampilkan daftar produk kue.
- Menampilkan harga produk.
- Memudahkan pelanggan melihat pilihan kue.
## Cara Menjalankan Aplikasi
1. Install Python.
2. Install dependensi dengan `pip install -r requirements.txt`.
3. Jalankan aplikasi dengan `python app.py`.
4. Buka `http://127.0.0.1:5000` di browser.

# Sweet Order – Website Pemesanan Kue

## Deskripsi
Sweet Order adalah aplikasi web sederhana untuk menampilkan produk kue dan melakukan pemesanan secara online. Aplikasi ini dibangun menggunakan Python Flask, HTML, CSS, dan JavaScript.

## Fitur Aplikasi
- Menampilkan daftar produk kue.
- Menampilkan harga dan gambar produk.
- Menambahkan produk ke keranjang.
- Menghapus produk dari keranjang.
- Menghitung total harga pesanan.
- Melakukan checkout.
- Menyimpan data pesanan sementara.

## Teknologi yang Digunakan
- Python
- Flask
- HTML
- CSS
- JavaScript
- REST API
- Git dan GitHub

## Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/produk` | Menampilkan daftar produk |
| GET | `/api/pesanan` | Menampilkan daftar pesanan |
| POST | `/api/pesanan` | Membuat pesanan baru |

## Cara Menjalankan Aplikasi

1. Pastikan Python sudah terinstal.
2. Buka folder proyek melalui VS Code.
3. Install dependensi:

   `pip install -r requirements.txt`

4. Jalankan aplikasi:

   `python app.py`

5. Buka browser:

   `http://127.0.0.1:5000`

## Struktur Folder

```text
Sweet Order/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Pengembang
Proyek ini dibuat sebagai tugas praktikum pemrograman, API, dan pengelolaan kode menggunakan GitHub.

Docker

Docker merupakan platform yang digunakan untuk mengemas aplikasi beserta dependensinya ke dalam container agar aplikasi dapat dijalankan secara konsisten di berbagai lingkungan.

Pada proyek Sweet Order, Docker direncanakan untuk digunakan dalam proses containerization aplikasi Flask.

Namun, implementasi dan pengujian Docker belum dapat dilakukan pada perangkat pengembang karena keterbatasan kompatibilitas lingkungan sistem operasi dan perangkat.
