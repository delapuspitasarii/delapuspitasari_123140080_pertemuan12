from typing import Optional
from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Buku, Kategori
from app.schemas import BukuCreate, BukuOut, BukuUpdate, KategoriOut

app = FastAPI(title="API Rak Buku Pribadiku - Dela")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/kategori", response_model=list[KategoriOut])
def list_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori).order_by(Kategori.id)).all()


@app.get("/api/buku", response_model=list[BukuOut])
def list_buku(
    q: Optional[str] = Query(default=None),
    kategori_id: Optional[int] = Query(default=None),
    db: Session = Depends(get_db),
):
    stmt = select(Buku).options(joinedload(Buku.kategori)).order_by(Buku.id.desc())
    if q:
        stmt = stmt.where(Buku.judul.ilike(f"%{q}%"))
    if kategori_id:
        stmt = stmt.where(Buku.kategori_id == kategori_id)
    return db.scalars(stmt).unique().all()


@app.get("/api/buku/{buku_id}", response_model=BukuOut)
def get_buku(buku_id: int, db: Session = Depends(get_db)):
    stmt = select(Buku).options(joinedload(Buku.kategori)).where(Buku.id == buku_id)
    buku = db.scalar(stmt)
    if not buku:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    return buku


@app.post("/api/buku", response_model=BukuOut, status_code=status.HTTP_201_CREATED)
def create_buku(payload: BukuCreate, db: Session = Depends(get_db)):
    kategori = db.get(Kategori, payload.kategori_id)
    if not kategori:
        raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")

    buku = Buku(**payload.model_dump())
    db.add(buku)
    db.commit()
    db.refresh(buku)
    return get_buku(buku.id, db)


@app.put("/api/buku/{buku_id}", response_model=BukuOut)
def update_buku(buku_id: int, payload: BukuUpdate, db: Session = Depends(get_db)):
    buku = db.get(Buku, buku_id)
    if not buku:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")

    data = payload.model_dump(exclude_unset=True)
    if "kategori_id" in data:
        kategori = db.get(Kategori, data["kategori_id"])
        if not kategori:
            raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")

    for key, value in data.items():
        setattr(buku, key, value)

    db.commit()
    db.refresh(buku)
    return get_buku(buku.id, db)


@app.delete("/api/buku/{buku_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_buku(buku_id: int, db: Session = Depends(get_db)):
    buku = db.get(Buku, buku_id)
    if not buku:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")

    db.delete(buku)
    db.commit()
    return None