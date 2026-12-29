"""
Disaster models untuk manajemen data bencana
Includes: Disaster, DisasterAssessment, DisasterPhoto
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Enum as SQLEnum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.models.base import Base
import enum

class DisasterType(str, enum.Enum):
    """Enum untuk tipe bencana"""
    GEMPA = "gempa"
    BANJIR = "banjir"
    LONGSOR = "longsor"
    KEBAKARAN = "kebakaran"
    ANGIN_PUTING_BELIUNG = "angin_puting_beliung"
    TSUNAMI = "tsunami"
    ERUPSI = "erupsi"
    LAINNYA = "lainnya"

class SeverityLevel(str, enum.Enum):
    """Enum untuk tingkat keparahan"""
    RINGAN = "ringan"
    SEDANG = "sedang"
    BERAT = "berat"
    SANGAT_BERAT = "sangat_berat"

class DisasterStatus(str, enum.Enum):
    """Enum untuk status disaster"""
    DILAPORKAN = "dilaporkan"
    TERVERIFIKASI = "terverifikasi"
    DALAM_PENANGANAN = "dalam_penanganan"
    SELESAI = "selesai"

class Disaster(Base):
    """Model utama untuk data bencana"""
    __tablename__ = "disasters"
    
    id = Column(Integer, primary_key=True, index=True)
    disaster_code = Column(String(50), unique=True, nullable=False, index=True)  # e.g., "GEMPA-2024-001"
    
    # Basic Info
    type = Column(SQLEnum(DisasterType), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    
    # Location
    location = Column(String(255), nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    
    # Impact Assessment
    severity = Column(SQLEnum(SeverityLevel), nullable=False)
    affected_people = Column(Integer, default=0)
    casualties = Column(Integer, default=0)
    damaged_buildings = Column(Integer, default=0)
    
    # Status & Priority
    status = Column(SQLEnum(DisasterStatus), default=DisasterStatus.DILAPORKAN)
    priority_score = Column(Float, default=0.0)  # AI-calculated priority (0-100)
    is_verified = Column(Integer, default=0)  # 0 = belum, 1 = sudah
    
    # Metadata
    reported_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    verified_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    occurred_at = Column(DateTime, nullable=False)
    reported_at = Column(DateTime, server_default=func.now())
    verified_at = Column(DateTime, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    reporter = relationship("User", foreign_keys=[reported_by])
    verifier = relationship("User", foreign_keys=[verified_by])
    assessments = relationship("DisasterAssessment", back_populates="disaster", cascade="all, delete-orphan")
    photos = relationship("DisasterPhoto", back_populates="disaster", cascade="all, delete-orphan")
    # deliveries = relationship("Delivery", back_populates="disaster")
    
    def __repr__(self):
        return f"<Disaster(id={self.id}, code='{self.disaster_code}', type='{self.type}', severity='{self.severity}')>"


class DisasterAssessment(Base):
    """Model untuk assessment detail bencana oleh coordinator"""
    __tablename__ = "disaster_assessments"
    
    id = Column(Integer, primary_key=True, index=True)
    disaster_id = Column(Integer, ForeignKey("disasters.id", ondelete="CASCADE"), nullable=False)
    
    # Kebutuhan Logistik
    food_needed = Column(Integer, default=0)
    water_needed = Column(Integer, default=0)
    medicine_needed = Column(Integer, default=0)
    tents_needed = Column(Integer, default=0)
    blankets_needed = Column(Integer, default=0)
    
    # Detail Assessment
    infrastructure_damage = Column(Text, nullable=True)  # Deskripsi kerusakan infrastruktur
    access_road_condition = Column(String(100), nullable=True)  # baik, rusak ringan, rusak berat, terputus
    estimated_recovery_days = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    
    # Metadata
    assessed_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assessed_at = Column(DateTime, server_default=func.now())
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    disaster = relationship("Disaster", back_populates="assessments")
    assessor = relationship("User")
    
    def __repr__(self):
        return f"<DisasterAssessment(id={self.id}, disaster_id={self.disaster_id})>"


class DisasterPhoto(Base):
    """Model untuk foto-foto dokumentasi bencana"""
    __tablename__ = "disaster_photos"
    
    id = Column(Integer, primary_key=True, index=True)
    disaster_id = Column(Integer, ForeignKey("disasters.id", ondelete="CASCADE"), nullable=False)
    
    # Photo Info
    photo_url = Column(String(500), nullable=False)
    caption = Column(String(255), nullable=True)
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    uploaded_at = Column(DateTime, server_default=func.now())
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    disaster = relationship("Disaster", back_populates="photos")
    uploader = relationship("User")
    
    def __repr__(self):
        return f"<DisasterPhoto(id={self.id}, disaster_id={self.disaster_id})>"
