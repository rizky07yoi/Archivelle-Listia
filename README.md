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
| Wycliffe Rizky Ismaya| Membuat menu utama, mengintegrasikan seluruh modul, dan dokumentasi | main.py, README.md |
| Ida Bagus Daniel| Mengembangkan Kehadiran serta pengujian | modules/attendance.py |
| Andrew Aurellio Gabriel Kaluase| Mengembangkan fitur Manajemen Mahasiswa | modules/students.py |
| Greatly Debora Moniung| Mengembangkan fitur Manajemen Jadwal | modules/schedule.py |
| Dixifrio Injilio Putera Mantiri| Mengembangkan fitur Manajemen Tugas | modules/assignments.py |
| Andrew Ricardo Gunawan| Mengembangkan fitur Manajemen Nilai | modules/grades.py,  modules/attendance.py, tests/test_grades.py |

Setiap anggota bertanggung jawab terhadap bagian masing-masing dan wajib melakukan commit menggunakan akun GitHub pribadi.

---

## Cara Menjalankan

Pastikan Python versi 3.10 atau lebih baru sudah terpasang.

Jalankan aplikasi melalui terminal:

```bash
python main.py
```

Jika menggunakan Windows dan perintah `python` tidak dikenali:

```bash
py main.py
```


---

## Aturan Kolaborasi GitHub

Setiap anggota wajib:

1. Menggunakan akun GitHub masing-masing.
2. Mengerjakan fitur sesuai pembagian tugas.
3. Membuat branch sendiri untuk setiap fitur.
4. Melakukan commit setelah menyelesaikan perubahan.
5. Melakukan push ke repository GitHub.
6. Mengajukan Pull Request untuk menggabungkan kode.

### Pembagian Branch

| Anggota | Nama Branch |
|---|---|
| 1 | feature/menu-utama |
| 2 | feature/database |
| 3 | feature/manajemen-mahasiswa |
| 4 | feature/manajemen-jadwal |
| 5 | feature/manajemen-tugas |
| 6 | feature/nilai-kehadiran |

### Contoh Perintah Git

Clone repository:

```bash
git clone URL_REPOSITORY
cd Archivelle-Listia
```

Membuat branch:

```bash
git checkout -b feature/nama-fitur
```

Menambahkan perubahan:

```bash
git add .
```

Melakukan commit:

```bash
git commit -m "feat: menambahkan fitur mahasiswa"
```

Mengirim perubahan ke GitHub:

```bash
git push -u origin feature/nama-fitur
```

Setelah itu, buat Pull Request melalui GitHub.

### Contoh Commit Setiap Anggota

- Anggota 1: `feat: create main menu`
- Anggota 2: `feat: implement database connection`
- Anggota 3: `feat: implement student management`
- Anggota 4: `feat: implement schedule management`
- Anggota 5: `feat: implement assignment management`
- Anggota 6: `feat: implement grade and attendance management`

---

## Alur Integrasi

1. Anggota 1 membuat repository GitHub dan mengundang lima anggota lainnya.
2. Semua anggota melakukan clone repository.
3. Setiap anggota mengerjakan bagian masing-masing pada branch terpisah.
4. Setiap anggota melakukan commit dan push.
5. Anggota mengajukan Pull Request.
6. Anggota 1 memeriksa dan menggabungkan perubahan.
7. Semua anggota mengambil pembaruan terbaru dari branch utama.

*Catatan:* Setiap anggota harus benar-benar mengerjakan dan mengirim perubahan sendiri agar riwayat kontribusi GitHub mencerminkan pekerjaan masing-masing.

---

## Catatan

Archivelle Listia merupakan proyek pembelajaran yang dapat dikembangkan lebih lanjut sesuai kebutuhan dan ketentuan tugas. Gunakan data contoh selama proses pengembangan dan pengujian.

---

Dikembangkan sebagai proyek kelompok untuk pembelajaran Python, database, dan kolaborasi menggunakan Git.
