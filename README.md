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

text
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
