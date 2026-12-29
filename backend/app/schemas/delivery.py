"""
Pydantic schemas untuk Delivery endpoints
Request/Response validation
"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime
from app.models.delivery import DeliveryStatus, StopStatus


# ============= DELIVERY SCHEMAS =============

class DeliveryItemBase(BaseModel):
    """Schema untuk item dalam delivery stop"""
    item_name: str
    qty: float
    unit: str


class DeliveryStopCreate(BaseModel):
    """Schema untuk membuat delivery stop"""
    disaster_id: int
    stop_order: int = Field(ge=1, description="Urutan kunjungan (1, 2, 3, ...)")
    items: List[DeliveryItemBase]
    notes: Optional[str] = None


class DeliveryCreate(BaseModel):
    """Schema untuk membuat delivery baru"""
    warehouse_id: int
    driver_id: int
    vehicle_number: Optional[str] = None
    vehicle_type: Optional[str] = None
    scheduled_at: datetime
    stops: List[DeliveryStopCreate] = Field(min_length=1, description="Minimal 1 stop")
    notes: Optional[str] = None
    
    @field_validator('stops')
    @classmethod
    def validate_stop_orders(cls, v):
        """Validasi bahwa stop_order unik dan berurutan"""
        orders = [stop.stop_order for stop in v]
        if len(orders) != len(set(orders)):
            raise ValueError("stop_order harus unik untuk setiap stop")
        if sorted(orders) != list(range(1, len(orders) + 1)):
            raise ValueError("stop_order harus berurutan mulai dari 1")
        return v


class DeliveryUpdate(BaseModel):
    """Schema untuk update delivery"""
    driver_id: Optional[int] = None
    vehicle_number: Optional[str] = None
    vehicle_type: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    status: Optional[DeliveryStatus] = None
    notes: Optional[str] = None


class DeliveryStopResponse(BaseModel):
    """Schema response untuk delivery stop"""
    id: int
    delivery_id: int
    disaster_id: int
    stop_order: int
    items: Optional[str] = None  # JSON string
    status: StopStatus
    arrived_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    received_by_name: Optional[str] = None
    received_by_phone: Optional[str] = None
    actual_latitude: Optional[float] = None
    actual_longitude: Optional[float] = None
    notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class DeliveryResponse(BaseModel):
    """Schema response untuk delivery"""
    id: int
    delivery_code: str
    warehouse_id: int
    driver_id: int
    vehicle_number: Optional[str] = None
    vehicle_type: Optional[str] = None
    is_optimized_route: int
    estimated_distance_km: float
    estimated_duration_minutes: int
    status: DeliveryStatus
    scheduled_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_by: int
    notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    # Include stops in response
    stops: List[DeliveryStopResponse] = []
    
    class Config:
        from_attributes = True


# ============= DELIVERY STOP ACTIONS =============

class StopArrivalUpdate(BaseModel):
    """Schema untuk update ketika tiba di stop"""
    actual_latitude: float
    actual_longitude: float


class StopCompletionUpdate(BaseModel):
    """Schema untuk menyelesaikan stop (serah terima)"""
    received_by_name: str
    received_by_phone: Optional[str] = None
    notes: Optional[str] = None


# ============= DELIVERY PHOTO SCHEMAS =============

class DeliveryPhotoCreate(BaseModel):
    """Schema untuk upload photo delivery"""
    stop_id: Optional[int] = None
    photo_url: str
    photo_type: Optional[str] = None
    caption: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class DeliveryPhotoResponse(BaseModel):
    """Schema response untuk delivery photo"""
    id: int
    delivery_id: int
    stop_id: Optional[int] = None
    photo_url: str
    photo_type: Optional[str] = None
    caption: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    uploaded_by: int
    uploaded_at: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============= GPS TRACK SCHEMAS =============

class GPSTrackCreate(BaseModel):
    """Schema untuk mengirim GPS tracking point"""
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    speed_kmh: Optional[float] = Field(None, ge=0)
    accuracy_meters: Optional[float] = Field(None, ge=0)
    battery_level: Optional[int] = Field(None, ge=0, le=100)
    recorded_at: datetime


class GPSTrackResponse(BaseModel):
    """Schema response untuk GPS track"""
    id: int
    delivery_id: int
    latitude: float
    longitude: float
    speed_kmh: Optional[float] = None
    accuracy_meters: Optional[float] = None
    battery_level: Optional[int] = None
    recorded_at: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============= START/COMPLETE DELIVERY =============

class DeliveryStartRequest(BaseModel):
    """Schema untuk memulai delivery (driver berangkat)"""
    actual_latitude: float
    actual_longitude: float


class DeliveryCompleteRequest(BaseModel):
    """Schema untuk menyelesaikan delivery (semua stops selesai)"""
    notes: Optional[str] = None
