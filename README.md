# Crypto Tracker Pro

Crypto Tracker Pro adalah aplikasi dasbor berbasis web yang dirancang untuk memantau harga dan perkembangan aset kripto (*cryptocurrency*) secara langsung (*real-time*). Aplikasi ini membantu para peminat kripto, analis, dan pelaku pasar dalam menganalisis pergerakan harga pasar dengan tampilan yang modern dan interaktif.

Aplikasi ini mengambil data langsung dari sumber terpercaya (CoinMarketCap) dan menyajikannya secara dinamis guna mempermudah pengambilan keputusan finansial.

---

## Fitur Utama

Aplikasi ini dilengkapi dengan berbagai fitur fungsional untuk memudahkan pemantauan portofolio Anda:

1. **Dasbor Real-Time**: Menyajikan daftar aset kripto teratas lengkap dengan harga terbaru, perubahan persentase, kapitalisasi pasar, dan volume perdagangan dalam 24 jam terakhir.
2. **Konversi Mata Uang Fleksibel**: Mendukung konversi harga langsung ke dalam beberapa pilihan mata uang utama seperti USD, BTC, ETH, serta Rupiah (IDR) menggunakan kurs nilai tukar terbaru yang diperbarui secara otomatis.
3. **Analisis Koin Terbaik & Terburuk (Gainers & Losers)**: Panel khusus yang merangkum 3 aset dengan kenaikan tertinggi dan 3 aset dengan penurunan terdalam dalam 24 jam terakhir.
4. **Peta Pasar Interaktif (Market Heatmap)**: Visualisasi berbentuk grafik peta (treemap) untuk melihat kontribusi kapitalisasi pasar serta performa harga masing-masing aset secara visual melalui degradasi warna.
5. **Kalkulator Konversi**: Alat bantu untuk menghitung nilai konversi aset kripto secara instan berdasarkan nominal yang diinginkan.
6. **Ekspor Data**: Fitur untuk mengunduh data tabel yang sedang aktif ke dalam format CSV agar dapat dianalisis lebih lanjut menggunakan aplikasi spreadsheet.

---

## Keunggulan dan Pembaruan Sistem

Aplikasi ini telah diperbarui agar lebih stabil dan andal dibandingkan versi sebelumnya:

* **Mekanisme Pengambilan Data yang Tangguh**: Menggunakan algoritma pemindaian cerdas yang mampu mendeteksi letak data secara dinamis pada situs penyedia informasi. Hal ini mencegah aplikasi mengalami error atau tidak bisa memuat data apabila terdapat perubahan tata letak halaman web di masa mendatang.
* **Integrasi Nilai Tukar Dinamis**: Fitur konversi ke Rupiah kini terhubung langsung dengan penyedia data kurs global terkini, serta dilengkapi dengan sistem cadangan (*fallback*) otomatis untuk memastikan dasbor tetap berfungsi dengan baik meskipun koneksi ke server kurs terganggu.
* **Tampilan Glassmorphism Premium**: Antarmuka modern yang bersih, menggunakan tipografi yang rapi, efek semi-transparan, serta responsif di berbagai ukuran perangkat.

---

## Panduan Instalasi Lokal

Ikuti langkah-langkah di bawah ini untuk memasang dan menjalankan aplikasi ini di komputer Anda.

### Prasyarat
* **Python** versi 3.9 atau yang lebih baru.
* **Git** terpasang pada komputer Anda.

### Langkah-Langkah

1. **Salin Repositori (Clone):**
   ```bash
   git clone https://github.com/ketsar28/crypto-price-tracker.git
   cd crypto-price-tracker
   ```

2. **Buat Virtual Environment (Sangat Direkomendasikan):**
   * **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Pasang Semua Dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Aplikasi Streamlit:**
   ```bash
   streamlit run master.py
   ```

Setelah menjalankan perintah di atas, aplikasi akan otomatis terbuka pada peramban (browser) Anda di alamat `http://localhost:8501`.

---

## Deployment ke Streamlit Cloud

Aplikasi ini dapat dengan mudah diunggah ke Streamlit Cloud agar dapat diakses secara publik. Setiap perubahan yang diunggah (*push*) ke cabang utama (`main` atau `master`) di GitHub akan memicu pembaruan otomatis pada server Streamlit Cloud dalam waktu singkat.
