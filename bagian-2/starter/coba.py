from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    tanpa_commit = Matkul(kode="IF25-21031", nama="Sistem Terdistribusi", sks=3)
    db.add(tanpa_commit)

    q = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for m in db.scalars(q):
        print(m.kode, m.nama)