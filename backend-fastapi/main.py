import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field


# ==========================================
# 1. KONFIGURASI APLIKASI
# ==========================================

app = FastAPI(
    title="API Dashboard Inventaris",
    description=(
        "REST API untuk mengelola data barang inventaris "
        "menggunakan FastAPI dan Pydantic."
    ),
    version="1.0.0",
)


# ==========================================
# 2. KONFIGURASI CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 3. SKEMA DATA PYDANTIC
# ==========================================

class BarangCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    nama: str = Field(min_length=1)
    kategori: str = Field(min_length=1)
    jumlah_stok: int = Field(strict=True, ge=0)
    lokasi_gudang: str = Field(min_length=1)


class BarangOut(BaseModel):
    id: int
    nama: str
    kategori: str
    jumlah_stok: int
    lokasi_gudang: str


# ==========================================
# 4. MEMUAT DATA DARI FILE JSON
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "inventaris.json"


def muat_data_awal():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Format data inventaris harus berupa list.")

    return [
        BarangOut.model_validate(item).model_dump()
        for item in data
    ]


barang_db = muat_data_awal()

id_berikutnya = max(
    (barang["id"] for barang in barang_db),
    default=0
) + 1


# ==========================================
# 5. ENDPOINT ROOT
# ==========================================

@app.get("/", tags=["Root"])
def baca_root():
    return {
        "pesan": "API Dashboard Inventaris berjalan"
    }


# ==========================================
# 6. GET - MENGAMBIL SEMUA BARANG
# ==========================================

@app.get(
    "/barang",
    tags=["Barang"],
    response_model=list[BarangOut],
    summary="Ambil semua barang",
    description="Mengembalikan seluruh data barang inventaris."
)
def baca_semua_barang():
    return barang_db


# ==========================================
# 7. POST - MENAMBAHKAN BARANG
# ==========================================

@app.post(
    "/barang",
    tags=["Barang"],
    response_model=BarangOut,
    status_code=201,
    summary="Tambah barang baru",
    description="Menambahkan barang baru setelah validasi data."
)
def tambah_barang(barang: BarangCreate):
    global id_berikutnya

    barang_baru = {
        "id": id_berikutnya,
        **barang.model_dump()
    }

    barang_db.append(barang_baru)
    id_berikutnya += 1

    return barang_baru


# ==========================================
# 8. DELETE - MENGHAPUS BARANG
# ==========================================

@app.delete(
    "/barang/{barang_id}",
    tags=["Barang"],
    response_model=BarangOut,
    summary="Hapus barang",
    description="Menghapus barang berdasarkan ID."
)
def hapus_barang(barang_id: int):

    for index, barang in enumerate(barang_db):

        if barang["id"] == barang_id:
            barang_dihapus = barang_db.pop(index)
            return barang_dihapus

    raise HTTPException(
        status_code=404,
        detail="Barang tidak ditemukan."
    )