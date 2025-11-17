from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class Professional(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    license: Optional[str] = None
    specialties: Optional[str] = None  # coma-separada
    phone: Optional[str] = None
    email: Optional[str] = None
    city: Optional[str] = None
    neighborhood: Optional[str] = None
    address: Optional[str] = None
    modalities: Optional[str] = None   # 'online,presencial'
    price: Optional[int] = None
    bio: Optional[str] = None
    rating: Optional[float] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
