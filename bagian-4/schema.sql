CREATE TABLE kategori (
    id SERIAL PRIMARY KEY,
    nama VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE buku (
    id SERIAL PRIMARY KEY,
    judul VARCHAR(255) NOT NULL,
    penulis VARCHAR(150) NOT NULL,
    tahun_terbit INTEGER NOT NULL CHECK (tahun_terbit > 0),
    status VARCHAR(50) NOT NULL DEFAULT 'dimiliki',
    kategori_id INTEGER NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT
);