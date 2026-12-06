from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    baru = Matkul(kode="IF25-21030", nama="Kecerdasan Artifisial Lanjut", sks=3)
    db.add(baru)
    db.commit()
    db.refresh(baru)
    print("Berhasil menambah matkul dengan id:", baru.id)

    q = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for m in db.scalars(q):
        print(m.kode, m.nama)