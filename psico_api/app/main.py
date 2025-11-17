from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session
from typing import Optional, List
from .config import settings
from .db import init_db, get_session
from .models import Professional
from .schemas import ProfessionalCreate, ProfessionalUpdate, ProfessionalOut
from .crud import create_professional, get_professional, update_professional, delete_professional, list_professionals
from .importer import router as import_router

app = FastAPI(title="Psicologos API", version="0.1.0")

# CORS
origins = [o.strip() for o in settings.cors_origins.split(",")] if settings.cors_origins else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/professionals", response_model=List[ProfessionalOut])
def get_list(
    search: Optional[str] = Query(None, description="texto libre"),
    specialty: Optional[str] = None,
    city: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
    session: Session = Depends(get_session),
):
    items, total = list_professionals(session, search, specialty, city, page, page_size)
    # En el mundo real, devolveríamos {items, pagination:{total,...}}. Para simplicidad, solo items.
    return [ProfessionalOut(
        id=i.id, name=i.name, license=i.license, specialties=i.specialties, phone=i.phone,
        email=i.email, city=i.city, neighborhood=i.neighborhood, address=i.address,
        modalities=i.modalities, price=i.price, bio=i.bio, rating=i.rating, is_active=i.is_active
    ) for i in items]

@app.post("/professionals", response_model=ProfessionalOut, status_code=201)
def create(p: ProfessionalCreate, session: Session = Depends(get_session)):
    obj = create_professional(session, p.model_dump())
    return ProfessionalOut(
        id=obj.id, name=obj.name, license=obj.license, specialties=obj.specialties, phone=obj.phone,
        email=obj.email, city=obj.city, neighborhood=obj.neighborhood, address=obj.address,
        modalities=obj.modalities, price=obj.price, bio=obj.bio, rating=obj.rating, is_active=obj.is_active
    )

@app.get("/professionals/{pid}", response_model=ProfessionalOut)
def detail(pid: int, session: Session = Depends(get_session)):
    obj = get_professional(session, pid)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return ProfessionalOut(
        id=obj.id, name=obj.name, license=obj.license, specialties=obj.specialties, phone=obj.phone,
        email=obj.email, city=obj.city, neighborhood=obj.neighborhood, address=obj.address,
        modalities=obj.modalities, price=obj.price, bio=obj.bio, rating=obj.rating, is_active=obj.is_active
    )

@app.put("/professionals/{pid}", response_model=ProfessionalOut)
def update(pid: int, p: ProfessionalUpdate, session: Session = Depends(get_session)):
    obj = update_professional(session, pid, p.model_dump())
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return ProfessionalOut(
        id=obj.id, name=obj.name, license=obj.license, specialties=obj.specialties, phone=obj.phone,
        email=obj.email, city=obj.city, neighborhood=obj.neighborhood, address=obj.address,
        modalities=obj.modalities, price=obj.price, bio=obj.bio, rating=obj.rating, is_active=obj.is_active
    )

@app.delete("/professionals/{pid}", status_code=204)
def delete(pid: int, session: Session = Depends(get_session)):
    ok = delete_professional(session, pid)
    if not ok:
        raise HTTPException(status_code=404, detail="Not found")
    return

# CSV import
app.include_router(import_router, prefix="")
