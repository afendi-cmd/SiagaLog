"""
Pydantic schemas untuk Warehouse API
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class WarehouseBase(BaseModel):
    """Base schema untuk Warehouse"""
    name: str = Field(..., min_length=3, max_length=255)
    address: str = Field(..., min_length=5)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    contact_person: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    capacity_m3: float = Field(default=0.0, ge=0)


class WarehouseCreate(WarehouseBase):
    """Schema untuk create warehouse"""
    pass


class WarehouseUpdate(BaseModel):
    """Schema untuk update warehouse (all optional)"""
    name: Optional[str] = Field(None, min_length=3, max_length=255)
    address: Optional[str] = Field(None, min_length=5)
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)
    contact_person: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    capacity_m3: Optional[float] = Field(None, ge=0)
    is_active: Optional[int] = Field(None, ge=0, le=1)


class WarehouseResponse(WarehouseBase):
    """Schema untuk response warehouse"""
    id: int
    is_active: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class WarehouseListResponse(BaseModel):
    """Response untuk list warehouses"""
    total: int
    data: list[WarehouseResponse]
