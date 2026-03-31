# SCsVulLyzer (Smart Contract Vulnerability Analyzer)

**SCsVulLyzer** adalah sebuah sebuah perangkat alat (tool) berbasis Python yang dirancang untuk melakukan ekstraksi parameter/fitur teknis (feature extraction) dari source code *Smart Contract* berbahasa Solidity (`.sol`). 

Tujuan utama dari alat ini adalah mengonversi source code Mentah dari *Smart Contract* menjadi serangkaian fitur numerik atau data terstruktur yang dapat disimpan ke dalam format CSV. Dataset CSV yang dihasilkan ini sangat ideal untuk dimanfaatkan sebagai data latih dan uji dalam pengembangan model **Machine Learning** atau **Deep Learning** pendeteksi kerentanan (vulnerability) pada smart contract.

## Kegunaan dan Fitur Utama
Aplikasi ini, khususnya melalui versi `SCsVulLyzer-V2.0`, akan mengurai (parse) setiap berkas `.sol` dan mengekstraksi berbagai informasi metrik berikut:
1. **Contract Information:** Parameter panjang nama kontrak (*contract name*) dan kontrak dasarnya (*base contract*).
2. **Lines of Code (LoC):** Menghitung baris kode total, baris kode efektif, baris komentar, dan baris kosong.
3. **Solidity Features:** Keberadaan dan jumlah panggilan fungsi eksklusif Solidity (seperti `delegatecall`, `callcode`, `call`, `send`, `transfer`, `selfdestruct`, dan `create`).
4. **Functional Features:** Menghitung fungsi publik, `if`, dan `while`.
5. **Structural & Bytecode Features:** Melakukan ekstraksi untuk AST (Abstract Syntax Tree) Features, ABI Features, Opcode counts, dan kalkulasi kompleksitas (Bytecode Length & Entropy).
6. **Data Labeling:** Mampu mengklasifikasikan hasil ekstraksi menjadi 2 jenis kelas utama, yaitu `1` untuk dataset label Vulnerable, dan `0` untuk label Secure.

## Struktur Folder Secara Singkat
Pada *workspace* ini terdapat beberapa komponen utama file:
- **`SCsVulLyzer-V2.0/main.py`** : Adalah script utama (core engine) milik aplikasi ini untuk mengekstraksi fitur spesifik dari sebuah file `.sol`.
- **`Secure_SourceCodes/`** : Sebuah direktori untuk menampung seluruh *smart contract* `.sol` yang telah tervalidasi Aman (*Secure*).
- **`Vulnerable_SourceCodes/`** : Sebuah direktori untuk menampung seluruh *smart contract* `.sol` yang diyakini Memiliki Kerentanan (*Vulnerable*).
- **`run_all.py`** : Script konverter masal (batch script) untuk memproses semua data dari kedua direktori dengan memanggil core engine untuk masing-masing kontrak. Hasil akhir kompilasinya adalah file CSV `BCCC-VolSCs-2023_Vulnerable.csv` dan `Secure.csv` yang menyimpan seluruh dataset.
- **`run_sample.py`** : Sama seperti di atas, namun dirancang hanya untuk pengujian dengan batasan maksimal `10 data sample` saja agar eksekusinya berjalan cepat saat melakukan uji coba.

## Cara Menggunakan

Pastikan Anda memiliki koneksi internet karena sistem akan memastikan bahwa semua *dependencies/requirements pip* diinstall sebelumnya.

Untuk menguji algoritma ekstraksi dengan 10 sampel data untuk masing-masing kelas:
```bash
python run_sample.py
```
Output dari perintah di atas adalah `Sample_BCCC-VolSCs-2023_Vulnerable.csv` dan `Sample_BCCC-VolSCs-2023_Secure.csv`.

Untuk memproses seluruh dataset secara keseluruhan:
```bash
python run_all.py
```

## Persyaratan (Requirements)
Script secara otomatis akan memastikan instalasi dependencies dari `requirements.txt` ketika salah satu script (contoh: `run_all.py`) dieksekusi, termasuk library analisis data seperti **Pandas**. 
