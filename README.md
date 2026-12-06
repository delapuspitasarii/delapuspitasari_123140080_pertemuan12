# Tugas Pertemuan 12 — Pengembangan Aplikasi Web (PAW)

- **Nama:** Dela Puspita Sari
- **NIM:** 123140080
- **Mata Kuliah:** Pengembangan Aplikasi Web (RB)

---

## Struktur Repository

```text
delapuspitasari_123140080_pertemuan12/
├── .gitignore
├── README.md
└── bagian-1/
    ├── bukti/
    │   ├── 1-init-db.png
    │   ├── 2-insert-krs.png
    │   ├── 3-join-krs.png
    │   └── 4-having-sks.png
    ├── query.sql
    ├── schema.sql
    └── seed.sql
```

---

## Bagian 1 — Dasar PostgreSQL & Relasi Tabel (KRS)

### 1. Inisialisasi Database, Schema, dan Seed Data
Membuat database `krs_123140080`, mendefinisikan tiga tabel relasional (`mahasiswa`, `matkul`, dan `krs`) pada `schema.sql`, serta mengisi data awal melalui `seed.sql`.

- **File:** `bagian-1/schema.sql`, `bagian-1/seed.sql`
- **Bukti Eksekusi:**

![Init Database](bagian-1/bukti/1-init-db.png)

---

### 2. Penambahan Data Mahasiswa & Pengambilan Mata Kuliah (`INSERT`)
Menambahkan data mahasiswa (`123140080` - Dela Puspita Sari) ke tabel `mahasiswa` dan mengambil 3 mata kuliah semester 3 ke tabel `krs`.

- **Query (`bagian-1/query.sql`):**
  ```sql
  INSERT INTO mahasiswa (nim, nama, angkatan)
  VALUES ('123140080', 'Dela Puspita Sari', 2023)
  RETURNING id, nim, nama;

  INSERT INTO krs (mahasiswa_id, matkul_id, semester)
  SELECT m.id, mk.id, 3
  FROM mahasiswa m
  JOIN matkul mk ON mk.kode IN ('IF25-22014', 'IF25-22017', 'IF25-22021')
  WHERE m.nim = '123140080';
  ```
- **Bukti Eksekusi:**

![Insert KRS](bagian-1/bukti/2-insert-krs.png)

---

### 3. Query KRS Lengkap Semester 3 (`JOIN` Tiga Tabel)
Menampilkan data lengkap pengambilan KRS pada semester 3 dengan menggabungkan tabel `krs`, `mahasiswa`, dan `matkul`.

- **Query (`bagian-1/query.sql`):**
  ```sql
  SELECT m.nim, m.nama AS nama_mahasiswa, mk.kode, mk.nama AS nama_matkul, mk.sks, k.semester
  FROM krs k
  JOIN mahasiswa m ON m.id = k.mahasiswa_id
  JOIN matkul mk   ON mk.id = k.matkul_id
  WHERE k.semester = 3
  ORDER BY m.nim, mk.kode;
  ```
- **Bukti Eksekusi:**

![Join KRS](bagian-1/bukti/3-join-krs.png)

---

### 4. Query Total SKS per Mahasiswa > 6 (`GROUP BY` & `HAVING`)
Menghitung akumulasi SKS yang diambil setiap mahasiswa pada semester 3 menggunakan fungsi agregat `SUM(mk.sks)` dan memfilter mahasiswa dengan total SKS di atas 6.

- **Query (`bagian-1/query.sql`):**
  ```sql
  SELECT m.nim, m.nama, SUM(mk.sks) AS total_sks
  FROM krs k
  JOIN mahasiswa m ON m.id = k.mahasiswa_id
  JOIN matkul mk   ON mk.id = k.matkul_id
  WHERE k.semester = 3
  GROUP BY m.id, m.nim, m.nama
  HAVING SUM(mk.sks) > 6
  ORDER BY total_sks DESC;
  ```
- **Bukti Eksekusi:**

![Having SKS](bagian-1/bukti/4-having-sks.png)