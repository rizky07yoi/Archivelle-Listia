# Archivelle Listia

*Aplikasi Manajemen Akademik Berbasis Python*

Archivelle Listia adalah aplikasi berbasis terminal untuk membantu pengelolaan informasi akademik mahasiswa. Aplikasi ini dibuat menggunakan Python dan SQLite.

---

## Fitur Utama

| Fitur | Keterangan |
|---|---|
| Manajemen Mahasiswa | Menambah, melihat, mengubah, dan menghapus data mahasiswa. |
| Manajemen Jadwal | Mengelola jadwal mata kuliah, hari, waktu, dan ruangan. |
| Manajemen Tugas | Mencatat tugas, tenggat waktu, dan status pengerjaan. |
| Manajemen Nilai | Mencatat nilai, mengonversi nilai ke huruf, dan menghitung rata-rata. |
| Manajemen Kehadiran | Mencatat kehadiran dan melihat ringkasan absensi. |

## Teknologi

- Bahasa pemrograman: Python 3.10+
- Database: SQLite
- Version control: Git dan GitHub

Proyek ini menggunakan pustaka bawaan Python sehingga tidak memerlukan instalasi package tambahan.

---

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


## Pembagian Tugas 6 Anggota

| Anggota | Tanggung Jawab | File |
|---|---|---|
| Anggota 1 | Membuat menu utama, mengintegrasikan seluruh modul, dan dokumentasi | main.py, README.md |
| Anggota 2 | Mengembangkan database dan fungsi umum | database.py, modules/common.py |
| Anggota 3 | Mengembangkan fitur Manajemen Mahasiswa | modules/students.py |
| Anggota 4 | Mengembangkan fitur Manajemen Jadwal | modules/schedule.py |
| Anggota 5 | Mengembangkan fitur Manajemen Tugas | modules/assignments.py |
| Anggota 6 | Mengembangkan fitur Manajemen Nilai dan Kehadiran serta pengujian | modules/grades.py, modules/attendance.py, tests/test_grades.py |

Setiap anggota bertanggung jawab terhadap bagian masing-masing dan wajib melakukan commit menggunakan akun GitHub pribadi.

---

## Cara Menjalankan

Pastikan Python versi 3.10 atau lebih baru sudah terpasang.

Jalankan aplikasi melalui terminal:

bash
python main.py


Jika menggunakan Windows dan perintah python tidak dikenali:

bash
py main.py


---
