# Archivelle Listia

**Aplikasi Manajemen Akademik Berbasis Python**

Archivelle Listia adalah aplikasi berbasis terminal untuk membantu pengelolaan informasi akademik mahasiswa. Aplikasi ini dibuat menggunakan Python dan SQLite sebagai penyimpanan data.

---

## Fitur Utama

| Fitur | Keterangan |
|---|---|
| **Manajemen Mahasiswa** | Menambah, melihat, mengubah, dan menghapus data mahasiswa. |
| **Manajemen Jadwal** | Mengelola jadwal mata kuliah, hari, waktu, dan ruangan. |
| **Manajemen Tugas** | Mencatat tugas, tenggat waktu, dan status pengerjaan. |
| **Manajemen Nilai** | Mencatat nilai, mengonversi nilai ke huruf, dan menghitung rata-rata. |
| **Manajemen Kehadiran** | Mencatat kehadiran dan melihat ringkasan absensi. |

## Teknologi

- **Bahasa pemrograman:** Python 3.10+
- **Database:** SQLite
- **Version control:** Git dan GitHub

Proyek ini menggunakan pustaka bawaan Python, sehingga tidak memerlukan instalasi package tambahan.

## Struktur Proyek

```text
Archivelle-Listia/
├── main.py
├── database.py
├── README.md
├── requirements.txt
├── .gitignore
├── database/
│   └── .gitkeep
├── modules/
│   ├── __init__.py
│   ├── common.py
│   ├── students.py
│   ├── schedule.py
│   ├── assignments.py
│   ├── grades.py
│   └── attendance.py
└── tests/
    └── test_grades.py
```

**Keterangan file penting:**
- `main.py` — menjalankan aplikasi dan menampilkan menu utama.
- `database.py` — mengatur koneksi serta pembuatan database SQLite.
- `modules/` — menyimpan kode untuk setiap fitur.
- `tests/` — menyimpan pengujian program.
- `requirements.txt` — mencatat dependensi proyek.

Database akan dibuat otomatis saat aplikasi pertama kali dijalankan.

## Cara Menjalankan

### 1. Persiapan

Pastikan Python versi 3.10 atau lebih baru sudah terpasang. Buka folder proyek melalui Visual Studio Code atau terminal.

### 2. Jalankan aplikasi

Buka terminal pada folder utama proyek, kemudian jalankan:

```bash
python main.py
```

Jika perintah `python` tidak dikenali di Windows, gunakan:

```bash
py main.py
```

## Pembagian Tugas Tim

| Anggota | Tanggung jawab |
|---|---|
| 1 | Pengelola proyek, integrasi program, dan menu utama |
| 2 | Modul Manajemen Mahasiswa |
| 3 | Modul Manajemen Jadwal |
| 4 | Modul Manajemen Tugas |
| 5 | Modul Manajemen Nilai |
| 6 | Modul Manajemen Kehadiran |

## Alur Kontribusi

1. Setiap anggota mengerjakan modul sesuai pembagian tugas.
2. Gunakan branch terpisah untuk setiap fitur.
3. Buat commit dengan pesan yang menjelaskan perubahan.
4. Jalankan pengujian sebelum mengajukan Pull Request.
5. Koordinasikan perubahan pada `main.py` dan `database.py` dengan pengelola proyek.

## Catatan

Archivelle Listia merupakan proyek pembelajaran yang dapat dikembangkan lebih lanjut sesuai kebutuhan dan ketentuan tugas. Gunakan data contoh selama proses pengembangan dan pengujian.

---

*Dikembangkan sebagai proyek kelompok untuk pembelajaran Python, database, dan kolaborasi menggunakan Git.*
