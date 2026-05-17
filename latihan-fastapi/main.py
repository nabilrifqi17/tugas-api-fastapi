from fastapi import FastAPI
from pydantic import BaseModel

# Inisialisasi aplikasi FastAPI
app = FastAPI(title="Praktikum Web API", version="1.0.0")

# Endpoint GET sederhana
@app.get("/")
def read_root():
    return {"message": "Selamat datang di Praktikum FastAPI!"}

# Menggunakan Path Parameter
@app.get("/mahasiswa/{nim}")
def get_mahasiswa(nim: str):
    return {"nim": nim, "message": f"Ini adalah data mahasiswa dengan NIM {nim}"}

# Menggunakan Query Parameter (Opsional)
@app.get("/search/")
def search_data(keyword: str, limit: int = 10):
    return {
        "keyword": keyword,
        "limit": limit,
        "message": f"Mencari '{keyword}' dengan batas {limit} hasil"
    }

# Mendefinisikan model data (Schema)
class Mahasiswa(BaseModel):
    nim: str
    nama: str
    jurusan: str
    angkatan: int

# Simulasi database sederhana menggunakan List
db_mahasiswa = []

# Endpoint POST untuk menambah data
@app.post("/mahasiswa/")
def tambah_mahasiswa(mhs: Mahasiswa):
    # mhs.model_dump() digunakan untuk mengubah objek pydantic menjadi dictionary (dict)
    db_mahasiswa.append(mhs.model_dump())
    return {
        "status": "sukses",
        "message": "Data mahasiswa berhasil ditambahkan",
        "data": mhs
    }

# Endpoint GET untuk melihat semua data
@app.get("/mahasiswa/")
def list_mahasiswa():
    return {"total": len(db_mahasiswa), "data": db_mahasiswa}
