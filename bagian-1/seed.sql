INSERT INTO mahasiswa (nim, nama, angkatan) VALUES
    ('123140001', 'Budi Santoso', 2023),
    ('123140002', 'Siti Aminah', 2023),
    ('123140003', 'Andi Pratama', 2023);

INSERT INTO matkul (kode, nama, sks) VALUES
    ('IF25-22014', 'Pengembangan Aplikasi Web', 3),
    ('IF25-22017', 'Pemrograman Berorientasi Objek', 3),
    ('IF25-22021', 'Basis Data', 4),
    ('IF25-22025', 'Jaringan Komputer', 3),
    ('IF25-22028', 'Kecerdasan Buatan', 3);

INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
    (1, 1, 3),
    (1, 2, 3),
    (1, 3, 3),
    (2, 1, 3),
    (2, 4, 3),
    (3, 5, 3);