from typing import Optional, List, Tuple
from sqlmodel import select
from sqlmodel import Session
from .models import Professional
from datetime import datetime

def create_professional(session: Session, data: dict) -> Professional:
    prof = Professional(**data)
    session.add(prof)
    session.commit()
    session.refresh(prof)
    return prof

def get_professional(session: Session, pid: int) -> Optional[Professional]:
    return session.get(Professional, pid)

def update_professional(session: Session, pid: int, data: dict) -> Optional[Professional]:
    prof = session.get(Professional, pid)
    if not prof:
        return None
    for k,v in data.items():
        if v is not None:
            setattr(prof, k, v)
    prof.updated_at = datetime.utcnow()
    session.add(prof)
    session.commit()
    session.refresh(prof)
    return prof

def delete_professional(session: Session, pid: int) -> bool:
    prof = session.get(Professional, pid)
    if not prof:
        return False
    session.delete(prof)
    session.commit()
    return True

def list_professionals(session: Session, search: Optional[str], specialty: Optional[str], city: Optional[str], page: int, page_size: int):
    stmt = select(Professional)
    if search:
        s = f"%{search.lower()}%"
        from sqlalchemy import or_, func
        stmt = stmt.where(
            or_(
                func.lower(Professional.name).like(s),
                func.lower(Professional.bio).like(s),
                func.lower(Professional.specialties).like(s),
                func.lower(Professional.city).like(s),
                func.lower(Professional.neighborhood).like(s),
            )
        )
    if specialty:
        from sqlalchemy import func
        s = f"%{specialty.lower()}%"
        stmt = stmt.where(func.lower(Professional.specialties).like(s))
    if city:
        from sqlalchemy import func
        c = f"%{city.lower()}%"
        stmt = stmt.where(func.lower(Professional.city).like(c))

    total = session.exec(stmt).all()
    total_count = len(total)

    # pagination
    offset = max(page-1, 0) * page_size
    items = total[offset: offset + page_size]
    return items, total_count
