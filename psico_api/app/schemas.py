from typing import Optional
from pydantic import BaseModel, EmailStr, Field as PydField

class ProfessionalCreate(BaseModel):
    name: str
    license: Optional[str] = None
    specialties: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    city: Optional[str] = None
    neighborhood: Optional[str] = None
    address: Optional[str] = None
    modalities: Optional[str] = None
    price: Optional[int] = None
    bio: Optional[str] = None
    rating: Optional[float] = None
    is_active: Optional[bool] = True

class ProfessionalUpdate(BaseModel):
    name: Optional[str] = None
    license: Optional[str] = None
    specialties: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    city: Optional[str] = None
    neighborhood: Optional[str] = None
    address: Optional[str] = None
    modalities: Optional[str] = None
    price: Optional[int] = None
    bio: Optional[str] = None
    rating: Optional[float] = None
    is_active: Optional[bool] = None

class ProfessionalOut(BaseModel):
    id: int
    name: str
    license: Optional[str] = None
    specialties: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    city: Optional[str] = None
    neighborhood: Optional[str] = None
    address: Optional[str] = None
    modalities: Optional[str] = None
    price: Optional[int] = None
    bio: Optional[str] = None
    rating: Optional[float] = None
    is_active: bool
