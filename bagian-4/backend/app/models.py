from sqlalchemy import CheckConstraint, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nama: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    buku_list: Mapped[list["Buku"]] = relationship(back_populates="kategori")


class Buku(Base):
    __tablename__ = "buku"
    __table_args__ = (
        CheckConstraint("tahun_terbit > 0", name="check_tahun_terbit_positif"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    judul: Mapped[str] = mapped_column(String(255), nullable=False)
    penulis: Mapped[str] = mapped_column(String(150), nullable=False)
    tahun_terbit: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(
        String(50), nullable=False, default="dimiliki"
    )
    kategori_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False
    )

    kategori: Mapped["Kategori"] = relationship(back_populates="buku_list")