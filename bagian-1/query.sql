INSERT INTO mahasiswa (nim, nama, angkatan)
VALUES ('123140080', 'Dela Puspita Sari', 2023)
RETURNING id, nim, nama;

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, mk.id, 3
FROM mahasiswa m
JOIN matkul mk ON mk.kode IN ('IF25-22014', 'IF25-22017', 'IF25-22021')
WHERE m.nim = '123140080';