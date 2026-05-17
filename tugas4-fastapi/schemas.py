from pydantic import BaseModel

class FakultasBase(BaseModel):
    nama: str

class FakultasCreate(FakultasBase):
    id: str

class FakultasUpdate(FakultasBase):
    pass

class UserAuth(BaseModel):
    username: str
    password: str

class ProdiCreate(BaseModel):
    id: str
    nama: str
    fakultas: str

class ProdiUpdate(BaseModel):
    nama: str
    fakultas: str
