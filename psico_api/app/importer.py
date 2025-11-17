import csv, os
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlmodel import Session
from .db import get_session
from .crud import create_professional
from .models import Professional

router = APIRouter()

@router.post("/import/csv")
async def import_csv(file: UploadFile = File(...), session: Session = Depends(get_session)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Debe ser un CSV")
    data = (await file.read()).decode("utf-8", errors="replace").splitlines()
    reader = csv.DictReader(data)
    created = 0
    for row in reader:
        payload = {
            "name": row.get("name") or row.get("nombre") or row.get("Name"),
            "license": row.get("license") or row.get("matricula"),
            "specialties": row.get("specialties") or row.get("especialidades"),
            "phone": row.get("phone") or row.get("telefono"),
            "email": row.get("email"),
            "city": row.get("city") or row.get("ciudad"),
            "neighborhood": row.get("neighborhood") or row.get("barrio"),
            "address": row.get("address") or row.get("direccion"),
            "modalities": row.get("modalities") or row.get("modalidad"),
            "price": int(row.get("price") or 0) if (row.get("price") or "").strip().isdigit() else None,
            "bio": row.get("bio") or row.get("descripcion"),
            "rating": float(row.get("rating") or 0) if (row.get("rating") or "").strip() else None,
            "is_active": (row.get("is_active") or "true").strip().lower() in ("1","true","yes","si"),
        }
        if not payload["name"]:
            continue
        create_professional(session, payload)
        created += 1
    return {"ok": True, "created": created}
