from typing import Optional
from pydantic import BaseModel, Field


class KategoriOut(BaseModel):
    id: int
    nama: str

    model_config = {"from_attributes": True}


class BukuCreate(BaseModel):
    judul: str = Field(..., min_length=1, max_length=255)
    penulis: str = Field(..., min_length=1, max_length=150)
    tahun_terbit: int = Field(..., gt=0)
    status: str = Field(default="dimiliki", min_length=1, max_length=50)
    kategori_id: int = Field(..., gt=0)


class BukuUpdate(BaseModel):
    judul: Optional[str] = Field(default=None, min_length=1, max_length=255)
    penulis: Optional[str] = Field(default=None, min_length=1, max_length=150)
    tahun_terbit: Optional[int] = Field(default=None, gt=0)
    status: Optional[str] = Field(default=None, min_length=1, max_length=50)
    kategori_id: Optional[int] = Field(default=None, gt=0)


class BukuOut(BaseModel):
    id: int
    judul: str
    penulis: str
    tahun_terbit: int
    status: str
    kategori_id: int
    kategori: KategoriOut

    model_config = {"from_attributes": True}