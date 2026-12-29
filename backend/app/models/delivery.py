"""
Delivery models untuk manajemen pengiriman bantuan logistik
Includes: Delivery, DeliveryStop, DeliveryPhoto, GPSTrack
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Enum as SQLEnum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.models.base import Base
import enum


class DeliveryStatus(str, enum.Enum):
    """Enum untuk status pengiriman"""
    PENDING = "pending"  # Baru dibuat, belum berangkat
    IN_TRANSIT = "in_transit"  # Dalam perjalanan
    DELIVERED = "delivered"  # Sudah sampai dan diterima
    CANCELLED = "cancelled"  # Dibatalkan


class StopStatus(str, enum.Enum):
    """Enum untuk status titik pemberhentian"""
    PENDING = "pending"  # Belum dikunjungi
    ARRIVED = "arrived"  # Sudah tiba
    COMPLETED = "completed"  # Sudah selesai serah terima
    SKIPPED = "skipped"  # Dilewati (misal tidak ada yang terima)


class Delivery(Base):
    """Model utama untuk pengiriman bantuan"""
    __tablename__ = "deliveries"
    
    id = Column(Integer, primary_key=True, index=True)
    delivery_code = Column(String(50), unique=True, nullable=False, index=True)  # e.g., "DEL-2024-001"
    
    # Warehouse Origin
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=False)
    
    # Driver/Relawan
    driver_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # Role: driver/relawan
    
    # Vehicle Info
    vehicle_number = Column(String(20), nullable=True)  # Plat nomor
    vehicle_type = Column(String(50), nullable=True)  # Truck, Pickup, Motor, dll
    
    # Route Info (AI-generated or manual)
    is_optimized_route = Column(Integer, default=0)  # 0 = manual, 1 = AI optimized
    estimated_distance_km = Column(Float, default=0.0)
    estimated_duration_minutes = Column(Integer, default=0)
    
    # Status & Progress
    status = Column(SQLEnum(DeliveryStatus), default=DeliveryStatus.PENDING)
    
    # Timestamps
    scheduled_at = Column(DateTime, nullable=False)  # Jadwal keberangkatan
    started_at = Column(DateTime, nullable=True)  # Actual waktu mulai
    completed_at = Column(DateTime, nullable=True)  # Actual waktu selesai semua stops
    
    # Metadata
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)  # Coordinator yang buat
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    warehouse = relationship("Warehouse", foreign_keys=[warehouse_id])
    driver = relationship("User", foreign_keys=[driver_id])
    creator = relationship("User", foreign_keys=[created_by])
    stops = relationship("DeliveryStop", back_populates="delivery", cascade="all, delete-orphan")
    photos = relationship("DeliveryPhoto", back_populates="delivery", cascade="all, delete-orphan")
    gps_tracks = relationship("GPSTrack", back_populates="delivery", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Delivery(id={self.id}, code='{self.delivery_code}', status='{self.status}')>"


class DeliveryStop(Base):
    """Model untuk titik pemberhentian dalam satu delivery (multiple stops)"""
    __tablename__ = "delivery_stops"
    
    id = Column(Integer, primary_key=True, index=True)
    delivery_id = Column(Integer, ForeignKey("deliveries.id", ondelete="CASCADE"), nullable=False)
    
    # Destination (Disaster Location)
    disaster_id = Column(Integer, ForeignKey("disasters.id"), nullable=False)
    
    # Stop Order (urutan kunjungan dalam route)
    stop_order = Column(Integer, nullable=False, default=1)  # 1, 2, 3, ...
    
    # Items untuk stop ini
    items = Column(Text, nullable=True)  # JSON string: [{"item_name": "Beras", "qty": 100, "unit": "kg"}, ...]
    
    # Status
    status = Column(SQLEnum(StopStatus), default=StopStatus.PENDING)
    
    # Actual Data (filled when arrived)
    arrived_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    
    # Recipient Info
    received_by_name = Column(String(255), nullable=True)  # Nama penerima di lokasi
    received_by_phone = Column(String(20), nullable=True)
    
    # Location Verification
    actual_latitude = Column(Float, nullable=True)  # GPS saat tiba
    actual_longitude = Column(Float, nullable=True)
    
    # Notes
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    delivery = relationship("Delivery", back_populates="stops")
    disaster = relationship("Disaster")
    
    def __repr__(self):
        return f"<DeliveryStop(id={self.id}, delivery_id={self.delivery_id}, order={self.stop_order}, status='{self.status}')>"


class DeliveryPhoto(Base):
    """Model untuk foto dokumentasi pengiriman (bukti terima, kondisi barang, dll)"""
    __tablename__ = "delivery_photos"
    
    id = Column(Integer, primary_key=True, index=True)
    delivery_id = Column(Integer, ForeignKey("deliveries.id", ondelete="CASCADE"), nullable=False)
    
    # Optional: Link to specific stop
    stop_id = Column(Integer, ForeignKey("delivery_stops.id", ondelete="SET NULL"), nullable=True)
    
    # Photo Info
    photo_url = Column(String(500), nullable=False)
    photo_type = Column(String(50), nullable=True)  # "proof_delivery", "damage", "receipt", dll
    caption = Column(String(255), nullable=True)
    
    # Location when photo taken
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    
    # Metadata
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    uploaded_at = Column(DateTime, server_default=func.now())
    
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    delivery = relationship("Delivery", back_populates="photos")
    stop = relationship("DeliveryStop")
    uploader = relationship("User")
    
    def __repr__(self):
        return f"<DeliveryPhoto(id={self.id}, delivery_id={self.delivery_id}, type='{self.photo_type}')>"


class GPSTrack(Base):
    """Model untuk tracking GPS realtime selama pengiriman"""
    __tablename__ = "gps_tracks"
    
    id = Column(Integer, primary_key=True, index=True)
    delivery_id = Column(Integer, ForeignKey("deliveries.id", ondelete="CASCADE"), nullable=False)
    
    # GPS Coordinates
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    
    # Speed & Accuracy
    speed_kmh = Column(Float, nullable=True)  # Kecepatan dalam km/jam
    accuracy_meters = Column(Float, nullable=True)  # Akurasi GPS dalam meter
    
    # Additional Info
    battery_level = Column(Integer, nullable=True)  # Battery % driver's phone
    
    # Timestamp
    recorded_at = Column(DateTime, nullable=False)  # Waktu GPS point ini direkam
    
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    delivery = relationship("Delivery", back_populates="gps_tracks")
    
    def __repr__(self):
        return f"<GPSTrack(id={self.id}, delivery_id={self.delivery_id}, lat={self.latitude}, lng={self.longitude})>"
