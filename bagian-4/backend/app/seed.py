from sqlalchemy import select
from app.database import SessionLocal
from app.models import Buku, Kategori


def run_seed():
    db = SessionLocal()
    try:
        nama_kategori = ["Teknologi", "Novel", "Sejarah", "Komik"]
        kategori_map = {}

        for nama in nama_kategori:
            kat = db.scalar(select(Kategori).where(Kategori.nama == nama))
            if not kat:
                kat = Kategori(nama=nama)
                db.add(kat)
                db.flush()
            kategori_map[nama] = kat.id

        if not db.scalar(select(Buku.id)):
            buku_awal = [
                Buku(
                    judul="Teori Dasar Analisis dan Perancangan Sistem Informasi",
                    penulis="Jogiyanto HM",
                    tahun_terbit=2020,
                    status="dimiliki",
                    kategori_id=kategori_map["Teknologi"],
                ),
                Buku(
                    judul="Dompet Ayah Sepatu Ibu",
                    penulis="J.S. Khairen",
                    tahun_terbit=2023,
                    status="dimiliki",
                    kategori_id=kategori_map["Novel"],
                ),
                Buku(
                    judul="Dasar Backend Web Development dengan Php dan Laravel",
                    penulis="Budi Raharjo",
                    tahun_terbit=2022,
                    status="sedang dibaca",
                    kategori_id=kategori_map["Teknologi"],
                ),
                Buku(
                    judul="Laut Bercerita",
                    penulis="Leila S. Chudori",
                    tahun_terbit=2017,
                    status="selesai",
                    kategori_id=kategori_map["Novel"],
                ),
                Buku(
                    judul="Bumi Manusia",
                    penulis="Pramoedya Ananta Toer",
                    tahun_terbit=1980,
                    status="dimiliki",
                    kategori_id=kategori_map["Sejarah"],
                ),
                Buku(
                    judul="Doraemon 7",
                    penulis="Fujiko F. Fujio",
                    tahun_terbit=2015,
                    status="selesai",
                    kategori_id=kategori_map["Komik"],
                ),
            ]
            db.add_all(buku_awal)

        db.commit()
        print("Seed data kategori dan buku berhasil dijalankan!")
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()