"""
Warehouse models untuk manajemen gudang logistik
"""
from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.models.base import Base


class Warehouse(Base):
    """Model untuk gudang penyimpanan logistik"""
    __tablename__ = "warehouses"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Basic Info
    name = Column(String(255), nullable=False, unique=True)
    address = Column(Text, nullable=False)
    
    # Location (GPS coordinates)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    
    # Contact
    contact_person = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    
    # Capacity
    capacity_m3 = Column(Float, default=0.0)  # Kapasitas volume (m³)
    
    # Status
    is_active = Column(Integer, default=1)  # 1 = active, 0 = inactive
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    # deliveries = relationship("Delivery", back_populates="warehouse")
    
    def __repr__(self):
        return f"<Warehouse(id={self.id}, name='{self.name}', active={self.is_active})>"
