"""
Pydantic schemas untuk Disaster API
Request/Response models
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from app.models.disaster import DisasterType, SeverityLevel, DisasterStatus

# ==================== Base Schemas ====================

class DisasterPhotoBase(BaseModel):
    """Base schema untuk DisasterPhoto"""
    photo_url: str
    caption: Optional[str] = None

class DisasterPhotoCreate(DisasterPhotoBase):
    """Schema untuk create photo"""
    disaster_id: int

class DisasterPhotoResponse(DisasterPhotoBase):
    """Schema untuk response photo"""
    id: int
    disaster_id: int
    uploaded_by: int
    uploaded_at: datetime
    
    class Config:
        from_attributes = True


class DisasterAssessmentBase(BaseModel):
    """Base schema untuk DisasterAssessment"""
    food_needed: int = 0
    water_needed: int = 0
    medicine_needed: int = 0
    tents_needed: int = 0
    blankets_needed: int = 0
    infrastructure_damage: Optional[str] = None
    access_road_condition: Optional[str] = None
    estimated_recovery_days: Optional[int] = None
    notes: Optional[str] = None

class DisasterAssessmentCreate(DisasterAssessmentBase):
    """Schema untuk create assessment"""
    disaster_id: int

class DisasterAssessmentUpdate(BaseModel):
    """Schema untuk update assessment (semua field optional)"""
    food_needed: Optional[int] = None
    water_needed: Optional[int] = None
    medicine_needed: Optional[int] = None
    tents_needed: Optional[int] = None
    blankets_needed: Optional[int] = None
    infrastructure_damage: Optional[str] = None
    access_road_condition: Optional[str] = None
    estimated_recovery_days: Optional[int] = None
    notes: Optional[str] = None

class DisasterAssessmentResponse(DisasterAssessmentBase):
    """Schema untuk response assessment"""
    id: int
    disaster_id: int
    assessed_by: int
    assessed_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Disaster Schemas ====================

class DisasterBase(BaseModel):
    """Base schema untuk Disaster"""
    type: DisasterType
    title: str = Field(..., min_length=5, max_length=255)
    description: str = Field(..., min_length=10)
    location: str = Field(..., min_length=3, max_length=255)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    severity: SeverityLevel
    affected_people: int = Field(default=0, ge=0)
    casualties: int = Field(default=0, ge=0)
    damaged_buildings: int = Field(default=0, ge=0)
    occurred_at: datetime

class DisasterCreate(DisasterBase):
    """Schema untuk create disaster (reporter)"""
    pass

class DisasterUpdate(BaseModel):
    """Schema untuk update disaster (semua field optional)"""
    type: Optional[DisasterType] = None
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    description: Optional[str] = Field(None, min_length=10)
    location: Optional[str] = Field(None, min_length=3, max_length=255)
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)
    severity: Optional[SeverityLevel] = None
    affected_people: Optional[int] = Field(None, ge=0)
    casualties: Optional[int] = Field(None, ge=0)
    damaged_buildings: Optional[int] = Field(None, ge=0)
    occurred_at: Optional[datetime] = None
    status: Optional[DisasterStatus] = None

class DisasterVerify(BaseModel):
    """Schema untuk verifikasi disaster (coordinator)"""
    is_verified: int = Field(..., ge=0, le=1)
    notes: Optional[str] = None

class DisasterResponse(DisasterBase):
    """Schema untuk response disaster"""
    id: int
    disaster_code: str
    status: DisasterStatus
    priority_score: float
    is_verified: int
    reported_by: int
    verified_by: Optional[int] = None
    reported_at: datetime
    verified_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class DisasterDetailResponse(DisasterResponse):
    """Schema untuk response disaster dengan relasi lengkap"""
    assessments: List[DisasterAssessmentResponse] = []
    photos: List[DisasterPhotoResponse] = []
    
    class Config:
        from_attributes = True


# ==================== List & Filter Schemas ====================

class DisasterListParams(BaseModel):
    """Query parameters untuk list disasters"""
    type: Optional[DisasterType] = None
    severity: Optional[SeverityLevel] = None
    status: Optional[DisasterStatus] = None
    is_verified: Optional[int] = Field(None, ge=0, le=1)
    min_priority: Optional[float] = Field(None, ge=0, le=100)
    location: Optional[str] = None
    page: int = Field(default=1, ge=1)
    per_page: int = Field(default=20, ge=1, le=100)

class DisasterListResponse(BaseModel):
    """Response untuk list disasters dengan pagination"""
    total: int
    page: int
    per_page: int
    total_pages: int
    data: List[DisasterResponse]


# ==================== AI Priority Schemas ====================

class PriorityScoreRequest(BaseModel):
    """Request untuk calculate priority score"""
    disaster_id: int

class PriorityScoreResponse(BaseModel):
    """Response AI priority scoring"""
    disaster_id: int
    priority_score: float
    severity_score: float
    impact_score: float
    urgency_score: float
    explanation: str
