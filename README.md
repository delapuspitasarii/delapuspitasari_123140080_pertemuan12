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
├── bagian-1/
│   ├── bukti/
│   │   ├── 1-init-db.png
│   │   ├── 2-insert-krs.png
│   │   ├── 3-join-krs.png
│   │   └── 4-group-having.png
│   ├── schema.sql
│   ├── seed.sql
│   └── query.sql
├── bagian-2/
│   ├── bukti/
│   │   ├── 1-select-matkul.png
│   │   ├── 2-insert-commit.png
│   │   └── 3-tanpa-commit.png
│   └── starter/
│       ├── app/
│       │   ├── __init__.py
│       │   ├── database.py
│       │   └── models.py
│       └── coba.py
├── bagian-3/
│   ├── bukti/
│   │   ├── 1-alembic-init.png
│   │   ├── 2-migrasi-deskripsi.png
│   │   ├── 3-api-get-post.png
│   │   └── 4-uji-persistensi.png
│   └── starter/
│       ├── alembic/
│       │   ├── versions/
│       │   │   ├── 8281c090a038_tabel_matkul.py
│       │   │   └── e2aadda65552_tambah_kolom_deskripsi.py
│       │   └── env.py
│       ├── app/
│       │   ├── __init__.py
│       │   ├── database.py
│       │   ├── main.py
│       │   ├── models.py
│       │   └── schemas.py
│       └── alembic.ini
└── bagian-4/
    ├── backend/
    │   ├── alembic/
    │   │   ├── versions/
    │   │   │   └── 0b59fac55ff4_create_kategori_and_buku_tables.py
    │   │   └── env.py
    │   ├── app/
    │   │   ├── __init__.py
    │   │   ├── database.py
    │   │   ├── main.py
    │   │   ├── models.py
    │   │   ├── schemas.py
    │   │   └── seed.py
    │   ├── alembic.ini
    │   └── requirements.txt
    ├── bukti/
    │   ├── 1-skema-tabel.png
    │   ├── 2-api-crud-docs.png
    │   ├── 3-frontend-terhubung-api.png
    │   └── 4-uji-restart-server.png
    ├── frontend/
    │   ├── public/
    │   ├── src/
    │   │   ├── components/
    │   │   ├── context/
    │   │   │   ├── koleksiContext.js
    │   │   │   └── KoleksiProvider.jsx
    │   │   ├── hooks/
    │   │   ├── pages/
    │   │   ├── App.jsx
    │   │   └── main.jsx
    │   ├── index.html
    │   ├── package.json
    │   └── vite.config.js
    └── schema.sql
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

---
## Bagian 2 — SQLAlchemy: Tabel Menjadi Class

### 1. Koneksi Database & Model `Matkul`
Menghubungkan PostgreSQL lewat `create_engine` di `database.py` (kredensial disimpan di `.env` dan di-ignore Git), lalu memetakan tabel `matkul` menjadi class `Matkul` di `models.py`.

**File:** `bagian-2/starter/app/database.py`, `bagian-2/starter/app/models.py`

---

### 2. Query Mata Kuliah SKS 3 Urut Nama
Menampilkan mata kuliah dengan bobot 3 SKS yang diurutkan berdasarkan nama menggunakan `select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)`.

**File:** `bagian-2/starter/coba.py`
**Bukti Eksekusi:**

![Select Matkul SKS 3](bagian-2/bukti/1-select-matkul.png)

---

### 3. Tambah Data dengan `db.commit()` & Uji Dua Kali
Menambahkan mata kuliah baru (`IF25-21030`) dengan `db.commit()`. Eksekusi pertama berhasil menyimpan data permanen (`id: 6`), sedangkan eksekusi kedua memunculkan error `UniqueViolation` karena kode mata kuliah sudah tersimpan di database.

**File:** `bagian-2/starter/coba.py`
**Bukti Eksekusi:**

![Insert Commit Dua Kali](bagian-2/bukti/2-insert-commit.png)

---

### 4. Hapus `db.commit()` (Perilaku Rollback)
Menambahkan mata kuliah `IF25-21031` tanpa `db.commit()`. Data sempat muncul sementara saat `SELECT` di session yang sama, tetapi otomatis di-*rollback* ketika session ditutup sehingga tidak tersimpan di PostgreSQL.

**File:** `bagian-2/starter/coba.py`
**Bukti Eksekusi:**

![Tanpa Commit Rollback](bagian-2/bukti/3-tanpa-commit.png)

---

## Bagian 3 — Alembic dan Akses PostgreSQL dari FastAPI

### 1. Inisialisasi Alembic & Migrasi Awal Tabel `matkul`
Menginisialisasi Alembic (`alembic init alembic`), menghubungkan `alembic/env.py` dengan `DATABASE_URL` dari `.env` serta `Base.metadata` dari `app.models`, membuat revisi awal (`8281c090a038_tabel_matkul.py`), lalu menandainya sebagai baseline dengan `alembic stamp head`.

- **File:** `bagian-3/starter/alembic.ini`, `bagian-3/starter/alembic/env.py`, `bagian-3/starter/alembic/versions/8281c090a038_tabel_matkul.py`
- **Bukti Eksekusi:**

![Inisialisasi Alembic](bagian-3/bukti/1-alembic-init.png)

---

### 2. Penambahan Kolom `deskripsi` & Migrasi Alembic (`upgrade head`)
Menambahkan kolom opsional `deskripsi` (`Text`, `nullable=True`) pada model `Matkul`, membuat skrip migrasi otomatis (`e2aadda65552_tambah_kolom_deskripsi.py`), membersihkan perintah `drop_table` tabel lain yang ikut terdeteksi, lalu menjalankan `alembic upgrade head`.

- **File:** `bagian-3/starter/app/models.py`, `bagian-3/starter/alembic/versions/e2aadda65552_tambah_kolom_deskripsi.py`
- **Bukti Eksekusi:**

![Migrasi Kolom Deskripsi](bagian-3/bukti/2-migrasi-deskripsi.png)

---

### 3. Integrasi Endpoint `GET /matkul` & `POST /matkul` ke PostgreSQL
Mengganti penyimpanan *in-memory* list menjadi koneksi langsung ke PostgreSQL menggunakan SQLAlchemy `Session` (`Depends(get_db)`) pada endpoint `GET /matkul` dan `POST /matkul`.

- **File:** `bagian-3/starter/app/main.py`, `bagian-3/starter/app/schemas.py`
- **Bukti Eksekusi:**

![Endpoint GET dan POST Matkul](bagian-3/bukti/3-api-get-post.png)

---

### 4. Uji Tambah Data & Persistensi Lewat Swagger `/docs`
Menambahkan data mata kuliah baru (`IF25-22030` — *Kecerdasan Buatan*) lengkap dengan kolom `deskripsi` melalui `POST /matkul` (`201 Created`), lalu mematikan dan menyalakan ulang server FastAPI untuk membuktikan data tetap tersimpan permanen di PostgreSQL (`id: 9`) saat diakses lewat `GET /matkul`.

- **Bukti Eksekusi:**

![Uji Persistensi Data](bagian-3/bukti/4-uji-persistensi.png)


---

## Bagian 4 — Basis Data untuk Website UTS (Rak Buku Pribadi)

### 1. Perancangan Skema Database & Migrasi Alembic (`uts_buku`)
Merancang dua tabel berelasi satu-ke-banyak (*one-to-many*) pada database PostgreSQL `uts_buku`, yaitu tabel `kategori` dan `buku` (dengan *foreign key* `kategori_id` dan aturan `ON DELETE RESTRICT`), memetakannya ke model SQLAlchemy, serta menjalankan migrasi Alembic (`alembic upgrade head`).

- **File:** `bagian-4/schema.sql`, `bagian-4/backend/app/database.py`, `bagian-4/backend/app/models.py`, `bagian-4/backend/alembic/versions/0b59fac55ff4_create_kategori_and_buku_tables.py`
- **Bukti Eksekusi:**

![Skema Tabel UTS](bagian-4/bukti/1-skema-tabel.png)

---

### 2. Pengisian Data Awal (`seed.py`) & API CRUD FastAPI
Mengisi data awal 4 kategori dan 6 buku koleksi UTS melalui skrip idempoten `app/seed.py`, serta membangun *endpoint* REST API lengkap (`GET`, `POST`, `PUT`, `DELETE` untuk `/api/buku` dan `/api/kategori`) lengkap dengan validasi Pydantic dan konfigurasi CORS untuk frontend React.

- **File:** `bagian-4/backend/app/seed.py`, `bagian-4/backend/app/schemas.py`, `bagian-4/backend/app/main.py`
- **Bukti Eksekusi:**

![API CRUD Docs](bagian-4/bukti/2-api-crud-docs.png)

---

### 3. Integrasi Frontend React UTS ke Backend FastAPI
Mengganti mekanisme penyimpanan `localStorage` pada `KoleksiProvider.jsx` menjadi pemanggilan `fetch` ke API FastAPI (`http://127.0.0.1:8000/api/buku` dan `/api/kategori`), lalu menguji penambahan buku baru (*Si Buta dari Gua Hantu*) langsung dari antarmuka website UTS.

- **File:** `bagian-4/frontend/src/context/KoleksiProvider.jsx`
- **Bukti Eksekusi:**

![Frontend Terhubung ke API](bagian-4/bukti/3-frontend-terhubung-api.png)

---

### 4. Uji Persistensi Data Setelah Server Backend di-Restart
Mematikan dan menyalakan ulang server backend `uvicorn` (`Shutting down` hingga `Application startup complete`), memastikan `localStorage` pada browser (`http://localhost:5173`) dalam keadaan kosong, lalu melakukan *refresh* halaman Koleksi untuk membuktikan data buku tetap tersimpan permanen di PostgreSQL.

- **Bukti Eksekusi:**

![Uji Persistensi Restart Server](bagian-4/bukti/4-uji-restart-server.png)