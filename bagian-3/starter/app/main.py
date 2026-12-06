from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul
from app.schemas import MatkulIn, MatkulOut

app = FastAPI(title="API Mata Kuliah — Pertemuan 12")
DB = Annotated[Session, Depends(get_db)]

@app.get("/matkul", response_model=list[MatkulOut])
def daftar(db: DB):
    return db.scalars(select(Matkul).order_by(Matkul.id)).all()

@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah(m: MatkulIn, db: DB):
    baru = Matkul(**m.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Kode sudah ada")
    db.refresh(baru)
    return baru