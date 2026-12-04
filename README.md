# GudangKu — Dashboard Manajemen Inventaris

Aplikasi mini dashboard full-stack untuk mengelola data inventaris gudang. Project ini dibuat untuk memenuhi Ujian Tengah Semester (UTS) mata kuliah Web Application Development.

## Teknologi

**Frontend**
- Vue.js 3
- Composition API
- Vite
- JavaScript (ES6+)
- CSS Responsive

**Backend**
- Python
- FastAPI
- Pydantic
- Uvicorn

**Penyimpanan Data**
- JSON sebagai data awal (seed).
- List Python in-memory untuk pengelolaan data selama server berjalan.

## Fitur Aplikasi

1. Menampilkan daftar barang inventaris.
2. Mencari barang berdasarkan nama atau kategori.
3. Mengurutkan barang A-Z dan Z-A.
4. Menampilkan status stok secara otomatis.
5. Menambahkan barang baru.
6. Menghapus barang berdasarkan ID.
7. Menampilkan empat statistik dashboard:
   - Total Barang.
   - Stok Menipis + Habis.
   - Jumlah Kategori.
   - Total Unit.
8. Tampilan responsif untuk desktop, tablet, dan mobile.

## Struktur Project

```text
UTS-WAD07/
├── backend-fastapi/
│   ├── data/
│   │   └── inventaris.json
│   ├── main.py
│   ├── requirements.txt
│   └── venv/
│
├── dashboard-vue/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## Aturan Status Stok

Status stok ditentukan berdasarkan jumlah persediaan barang:

| Jumlah Stok | Status |
|---|---|
| 0 | Habis |
| 1–5 | Menipis |
| 6 atau lebih | Aman |

## Cara Menjalankan Backend

Buka terminal di folder utama project, kemudian jalankan:

```powershell
cd backend-fastapi
```

Buat virtual environment:

```powershell
py -m venv venv
```

Aktifkan virtual environment:

```powershell
venv\Scripts\Activate.ps1
```

Instal dependencies:

```powershell
pip install -r requirements.txt
```

Jalankan server FastAPI:

```powershell
uvicorn main:app --reload
```

Backend berjalan di:

http://127.0.0.1:8000

Dokumentasi API Swagger:

http://127.0.0.1:8000/docs

## Cara Menjalankan Frontend

Buka terminal baru, kemudian masuk ke folder frontend:

```powershell
cd dashboard-vue
```

Instal dependencies:

```powershell
npm install
```

Jalankan development server:

```powershell
npm run dev
```

Frontend berjalan di:

http://localhost:5173

## REST API Endpoints

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /barang | Mengambil seluruh data barang |
| POST | /barang | Menambahkan barang baru |
| DELETE | /barang/{barang_id} | Menghapus barang berdasarkan ID |

## Validasi Data

Validasi request menggunakan Pydantic:
- Nama, kategori, dan lokasi gudang wajib diisi.
- Jumlah stok harus berupa integer.
- Jumlah stok tidak boleh negatif.
- ID barang dibuat otomatis oleh backend.

## Catatan Penyimpanan Data

Data awal dibaca dari file `inventaris.json` ketika backend dijalankan. Selanjutnya, data dikelola menggunakan list Python di memori.

Perubahan melalui operasi tambah dan hapus berlaku selama server berjalan. Ketika server dimulai ulang, data akan kembali ke kondisi awal dari file JSON.

## Identitas Project

- Mata Kuliah: Web Application Development
- Jenis Tugas: Ujian Tengah Semester (UTS)
- Project: Dashboard Inventaris
- Frontend: Vue.js 3
- Backend: FastAPI