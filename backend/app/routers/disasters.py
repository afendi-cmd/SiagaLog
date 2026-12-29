"""
Disaster API Router
Endpoints untuk disaster management + AI priority scoring
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.disaster import (
    DisasterCreate,
    DisasterUpdate,
    DisasterVerify,
    DisasterResponse,
    DisasterDetailResponse,
    DisasterListParams,
    DisasterListResponse,
    DisasterAssessmentCreate,
    DisasterAssessmentUpdate,
    DisasterAssessmentResponse,
    DisasterPhotoCreate,
    DisasterPhotoResponse,
    PriorityScoreResponse,
)
from app.services.disaster_service import (
    DisasterService,
    DisasterAssessmentService,
    DisasterPhotoService,
)
from app.services.ai_priority_service import PriorityScorer

router = APIRouter()

# ==================== Disaster Endpoints ====================

@router.post("/", response_model=DisasterDetailResponse, status_code=status.HTTP_201_CREATED)
def create_disaster(
    disaster_data: DisasterCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create new disaster report (semua role bisa)
    Auto-calculate AI priority score
    """
    disaster = DisasterService.create_disaster(db, disaster_data, current_user.id)
    return disaster


@router.get("/", response_model=DisasterListResponse)
def list_disasters(
    type: str = Query(None),
    severity: str = Query(None),
    status: str = Query(None),
    is_verified: int = Query(None),
    min_priority: float = Query(None),
    location: str = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    List disasters dengan filtering dan pagination
    Sorted by priority_score (descending) dan reported_at (descending)
    """
    params = DisasterListParams(
        type=type,
        severity=severity,
        status=status,
        is_verified=is_verified,
        min_priority=min_priority,
        location=location,
        page=page,
        per_page=per_page,
    )
    
    disasters, total = DisasterService.list_disasters(db, params)
    
    total_pages = (total + per_page - 1) // per_page
    
    return DisasterListResponse(
        total=total,
        page=page,
        per_page=per_page,
        total_pages=total_pages,
        data=disasters
    )


@router.get("/{disaster_id}", response_model=DisasterDetailResponse)
def get_disaster(
    disaster_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get disaster detail by ID (dengan assessments & photos)"""
    disaster = DisasterService.get_disaster_by_id(db, disaster_id)
    if not disaster:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
        )
    return disaster


@router.put("/{disaster_id}", response_model=DisasterResponse)
def update_disaster(
    disaster_id: int,
    disaster_data: DisasterUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update disaster data
    Reporter hanya bisa update disaster miliknya sendiri
    Coordinator/Super Admin bisa update semua disaster
    """
    disaster = DisasterService.get_disaster_by_id(db, disaster_id)
    if not disaster:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
        )
    
    # Check permission
    if current_user.role == "reporter" and disaster.reported_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Anda hanya bisa update disaster yang Anda laporkan"
        )
    
    disaster = DisasterService.update_disaster(db, disaster_id, disaster_data, current_user.id)
    return disaster


@router.post("/{disaster_id}/verify", response_model=DisasterResponse)
def verify_disaster(
    disaster_id: int,
    verify_data: DisasterVerify,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["coordinator", "super_admin"]))
):
    """
    Verify disaster (coordinator/super_admin only)
    Update status ke TERVERIFIKASI
    """
    disaster = DisasterService.verify_disaster(
        db, disaster_id, verify_data.is_verified, current_user.id
    )
    return disaster


@router.delete("/{disaster_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_disaster(
    disaster_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["coordinator", "super_admin"]))
):
    """Delete disaster (coordinator/super_admin only)"""
    DisasterService.delete_disaster(db, disaster_id)
    return None


# ==================== Assessment Endpoints ====================

@router.post("/{disaster_id}/assessments", response_model=DisasterAssessmentResponse, status_code=status.HTTP_201_CREATED)
def create_assessment(
    disaster_id: int,
    assessment_data: DisasterAssessmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["coordinator", "super_admin"]))
):
    """Create disaster assessment (coordinator only)"""
    # Override disaster_id from path
    assessment_data.disaster_id = disaster_id
    assessment = DisasterAssessmentService.create_assessment(db, assessment_data, current_user.id)
    return assessment


@router.get("/{disaster_id}/assessments", response_model=List[DisasterAssessmentResponse])
def list_assessments(
    disaster_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all assessments untuk disaster tertentu"""
    assessments = DisasterAssessmentService.get_assessment_by_disaster(db, disaster_id)
    return assessments


@router.put("/assessments/{assessment_id}", response_model=DisasterAssessmentResponse)
def update_assessment(
    assessment_id: int,
    assessment_data: DisasterAssessmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["coordinator", "super_admin"]))
):
    """Update disaster assessment (coordinator only)"""
    assessment = DisasterAssessmentService.update_assessment(db, assessment_id, assessment_data)
    return assessment


# ==================== Photo Endpoints ====================

@router.post("/{disaster_id}/photos", response_model=DisasterPhotoResponse, status_code=status.HTTP_201_CREATED)
def upload_photo(
    disaster_id: int,
    photo_data: DisasterPhotoCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload disaster photo (semua role bisa)"""
    # Override disaster_id from path
    photo_data.disaster_id = disaster_id
    photo = DisasterPhotoService.create_photo(db, photo_data, current_user.id)
    return photo


@router.get("/{disaster_id}/photos", response_model=List[DisasterPhotoResponse])
def list_photos(
    disaster_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all photos untuk disaster tertentu"""
    photos = DisasterPhotoService.get_photos_by_disaster(db, disaster_id)
    return photos


@router.delete("/photos/{photo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_photo(
    photo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete disaster photo"""
    DisasterPhotoService.delete_photo(db, photo_id)
    return None


# ==================== AI Priority Scoring Endpoint ====================

@router.post("/{disaster_id}/calculate-priority", response_model=PriorityScoreResponse)
def calculate_priority_score(
    disaster_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Recalculate AI priority score untuk disaster
    Useful untuk refresh score setelah waktu berlalu (urgency berubah)
    """
    disaster = DisasterService.get_disaster_by_id(db, disaster_id)
    if not disaster:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
        )
    
    # Calculate priority
    priority_score, breakdown = PriorityScorer.calculate_priority(disaster)
    
    # Update disaster
    disaster.priority_score = priority_score
    db.commit()
    
    # Generate explanation
    explanation = PriorityScorer.get_priority_explanation(breakdown)
    
    return PriorityScoreResponse(
        disaster_id=disaster.id,
        priority_score=breakdown["priority_score"],
        severity_score=breakdown["severity_score"],
        impact_score=breakdown["impact_score"],
        urgency_score=breakdown["urgency_score"],
        explanation=explanation
    )


@router.get("/{disaster_id}/priority-score", response_model=PriorityScoreResponse)
def get_priority_score(
    disaster_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get current priority score untuk disaster (tanpa recalculate)
    """
    disaster = DisasterService.get_disaster_by_id(db, disaster_id)
    if not disaster:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
        )
    
    # Get breakdown (recalculate for explanation, tapi tidak save)
    _, breakdown = PriorityScorer.calculate_priority(disaster)
    explanation = PriorityScorer.get_priority_explanation(breakdown)
    
    return PriorityScoreResponse(
        disaster_id=disaster.id,
        priority_score=disaster.priority_score,
        severity_score=breakdown["severity_score"],
        impact_score=breakdown["impact_score"],
        urgency_score=breakdown["urgency_score"],
        explanation=explanation
    )
