import { useCallback, useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API_BASE = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

function formatDariApi(buku) {
  return {
    id: buku.id,
    judul: buku.judul,
    penulis: buku.penulis,
    tahunTerbit: buku.tahun_terbit,
    status: buku.status,
    kategoriId: buku.kategori_id,
    kategori: buku.kategori?.nama || 'Teknologi',
  }
}

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [kategoriList, setKategoriList] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const muatData = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const [resKat, resBuku] = await Promise.all([
        fetch(`${API_BASE}/api/kategori`),
        fetch(`${API_BASE}/api/buku`),
      ])
      if (!resKat.ok || !resBuku.ok) {
        throw new Error('Gagal memuat data dari server API')
      }
      const dataKat = await resKat.json()
      const dataBuku = await resBuku.json()
      setKategoriList(dataKat)
      setItems(dataBuku.map(formatDariApi))
    } catch (err) {
      setError(err.message || 'Gagal terhubung ke API FastAPI')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    muatData()
  }, [muatData])

  const tambah = async (newItem) => {
    const cocokKat = kategoriList.find(
      (k) => k.nama.toLowerCase() === String(newItem.kategori || '').toLowerCase()
    )
    const kategori_id = cocokKat ? cocokKat.id : (kategoriList[0]?.id || 1)

    const payload = {
      judul: newItem.judul,
      penulis: newItem.penulis || 'Anonim',
      tahun_terbit: Number(newItem.tahunTerbit) || 2026,
      status: newItem.status || 'dimiliki',
      kategori_id,
    }

    const res = await fetch(`${API_BASE}/api/buku`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })

    if (!res.ok) {
      throw new Error('Gagal menambah buku ke database')
    }

    const created = await res.json()
    setItems((prev) => [formatDariApi(created), ...prev])
  }

  const ubahItem = async (targetId, updatedFields) => {
    const cocokKat = updatedFields.kategori
      ? kategoriList.find(
          (k) => k.nama.toLowerCase() === String(updatedFields.kategori).toLowerCase()
        )
      : null

    const payload = {
      ...(updatedFields.judul !== undefined && { judul: updatedFields.judul }),
      ...(updatedFields.penulis !== undefined && { penulis: updatedFields.penulis }),
      ...(updatedFields.tahunTerbit !== undefined && {
        tahun_terbit: Number(updatedFields.tahunTerbit),
      }),
      ...(updatedFields.status !== undefined && { status: updatedFields.status }),
      ...(cocokKat && { kategori_id: cocokKat.id }),
    }

    const res = await fetch(`${API_BASE}/api/buku/${targetId}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })

    if (!res.ok) {
      throw new Error('Gagal memperbarui buku')
    }

    const updated = await res.json()
    setItems((prev) =>
      prev.map((item) => (String(item.id) === String(targetId) ? formatDariApi(updated) : item))
    )
  }

  const hapus = async (targetId) => {
    const res = await fetch(`${API_BASE}/api/buku/${targetId}`, {
      method: 'DELETE',
    })

    if (!res.ok && res.status !== 204) {
      throw new Error('Gagal menghapus buku dari database')
    }

    setItems((prev) => prev.filter((i) => String(i.id) !== String(targetId)))
  }

  return (
    <KoleksiContext.Provider
      value={{ items, kategoriList, loading, error, tambah, ubahItem, hapus, muatData }}
    >
      {children}
    </KoleksiContext.Provider>
  )
}