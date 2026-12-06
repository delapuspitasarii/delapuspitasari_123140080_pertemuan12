from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=3, max_length=15)
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)
    deskripsi: Optional[str] = None

class MatkulOut(MatkulIn):
    model_config = ConfigDict(from_attributes=True)
    id: int