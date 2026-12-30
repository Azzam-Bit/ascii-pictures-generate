# Konverter Foto ke ASCII Art Monochrome

Program Python sederhana untuk mengubah foto menjadi ASCII Art Monochrome (seni gambar menggunakan karakter hitam-putih) menggunakan library Pillow.

## Fitur

- Konversi foto ke ASCII Art Monochrome
- Tingkat kejelasan dapat disesuaikan (1% - 100%, semakin tinggi semakin tidak jelas)
- Proporsi gambar tetap terjaga (tidak terlihat gepeng)
- Simpan hasil dalam format PNG atau JPG
- Input nama file hasil secara bebas
- Pengulangan konversi tanpa perlu restart program
- Penanganan kesalahan input tanpa crash
- Pembuatan folder `photos/` dan `results/` otomatis
- Handling Ctrl+C dengan pesan yang ramah

## Persyaratan

- Python 3.x
- Pillow (`pip install Pillow`)

## Cara Penggunaan

1. Clone repository ini:
   ```bash
   git clone <repository-url>
   cd ascii-art-converter
   ```

2. Install dependensi:
   ```bash
   pip install Pillow
   ```

3. Masukkan foto yang ingin dikonversi ke folder `photos/` (format yang didukung: JPG, JPEG, PNG, WEBP)

4. Jalankan program:
   ```bash
   python ascii_art.py
   ```

5. Ikuti petunjuk di terminal:
   - Pilih nomor foto dari daftar
   - Masukkan level kejelasan (1-100)
   - Pilih format output (PNG atau JPG)
   - Masukkan nama file hasil
   - Hasil disimpan di folder `results/`

## Struktur Folder

```
ascii-art-converter/
├── ascii_art.py      # Program utama
├── LICENSE           # Lisensi MIT
├── README.md         # Dokumentasi ini
├── .gitignore        # Pengaturan Git
├── photos/           # Folder untuk foto input (kosong, isi dengan foto Anda)
└── results/          # Folder untuk hasil konversi (dibuat otomatis)
```

## Lisensi

Distribusikan di bawah [MIT License](LICENSE).

## Peringatan

Program ini hanya ditujukan untuk penggunaan pribadi. Jangan menambahkan fitur di luar kebutuhan dasar yang dijelaskan.
