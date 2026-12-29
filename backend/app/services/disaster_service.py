"""
Disaster Service - Business logic untuk Disaster management
CRUD operations + AI priority scoring integration
"""
from typing import List, Optional, Tuple
from datetime import datetime, timezone
from sqlalchemy import or_, and_
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status

from app.models.disaster import Disaster, DisasterAssessment, DisasterPhoto, DisasterStatus
from app.schemas.disaster import (
    DisasterCreate,
    DisasterUpdate,
    DisasterListParams,
    DisasterAssessmentCreate,
    DisasterAssessmentUpdate,
    DisasterPhotoCreate,
)
from app.services.ai_priority_service import calculate_and_update_priority, PriorityScorer


class DisasterService:
    """Service untuk Disaster CRUD operations"""
    
    @staticmethod
    def generate_disaster_code(db: Session, disaster_type: str) -> str:
        """
        Generate unique disaster code
        Format: TYPE-YYYY-XXX (e.g., GEMPA-2024-001)
        """
        year = datetime.now().year
        type_upper = disaster_type.upper()
        
        # Count disasters dengan type dan year yang sama
        count = db.query(Disaster).filter(
            Disaster.type == disaster_type,
            Disaster.disaster_code.like(f"{type_upper}-{year}-%")
        ).count()
        
        # Next number (pad dengan 3 digit)
        next_number = str(count + 1).zfill(3)
        
        return f"{type_upper}-{year}-{next_number}"
    
    @staticmethod
    def create_disaster(
        db: Session,
        disaster_data: DisasterCreate,
        reporter_id: int
    ) -> Disaster:
        """
        Create new disaster report
        Auto-calculate priority score
        """
        # Generate disaster code
        disaster_code = DisasterService.generate_disaster_code(db, disaster_data.type)
        
        # Create disaster object
        disaster = Disaster(
            disaster_code=disaster_code,
            type=disaster_data.type,
            title=disaster_data.title,
            description=disaster_data.description,
            location=disaster_data.location,
            latitude=disaster_data.latitude,
            longitude=disaster_data.longitude,
            severity=disaster_data.severity,
            affected_people=disaster_data.affected_people,
            casualties=disaster_data.casualties,
            damaged_buildings=disaster_data.damaged_buildings,
            occurred_at=disaster_data.occurred_at,
            reported_by=reporter_id,
            status=DisasterStatus.DILAPORKAN,
            is_verified=0,
        )
        
        # Add to session
        db.add(disaster)
        db.flush()  # Flush to get disaster.id
        
        # Calculate AI priority score
        disaster = calculate_and_update_priority(db, disaster)
        
        return disaster
    
    @staticmethod
    def get_disaster_by_id(db: Session, disaster_id: int) -> Optional[Disaster]:
        """Get disaster by ID dengan eager loading relasi"""
        return db.query(Disaster).options(
            joinedload(Disaster.assessments),
            joinedload(Disaster.photos),
        ).filter(Disaster.id == disaster_id).first()
    
    @staticmethod
    def get_disaster_by_code(db: Session, disaster_code: str) -> Optional[Disaster]:
        """Get disaster by disaster_code"""
        return db.query(Disaster).filter(Disaster.disaster_code == disaster_code).first()
    
    @staticmethod
    def list_disasters(
        db: Session,
        params: DisasterListParams
    ) -> Tuple[List[Disaster], int]:
        """
        List disasters dengan filtering dan pagination
        Returns: (disasters, total_count)
        """
        query = db.query(Disaster)
        
        # Filters
        if params.type:
            query = query.filter(Disaster.type == params.type)
        if params.severity:
            query = query.filter(Disaster.severity == params.severity)
        if params.status:
            query = query.filter(Disaster.status == params.status)
        if params.is_verified is not None:
            query = query.filter(Disaster.is_verified == params.is_verified)
        if params.min_priority is not None:
            query = query.filter(Disaster.priority_score >= params.min_priority)
        if params.location:
            query = query.filter(Disaster.location.ilike(f"%{params.location}%"))
        
        # Count total
        total = query.count()
        
        # Pagination & ordering
        offset = (params.page - 1) * params.per_page
        disasters = query.order_by(
            Disaster.priority_score.desc(),
            Disaster.reported_at.desc()
        ).offset(offset).limit(params.per_page).all()
        
        return disasters, total
    
    @staticmethod
    def update_disaster(
        db: Session,
        disaster_id: int,
        disaster_data: DisasterUpdate,
        user_id: int
    ) -> Disaster:
        """
        Update disaster data
        Recalculate priority jika ada perubahan pada severity/impact
        """
        disaster = db.query(Disaster).filter(Disaster.id == disaster_id).first()
        if not disaster:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
            )
        
        # Update fields yang di-provide
        update_data = disaster_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(disaster, field, value)
        
        # Recalculate priority jika ada perubahan pada severity atau impact
        if any(key in update_data for key in ['severity', 'affected_people', 'casualties', 'damaged_buildings', 'occurred_at']):
            disaster = calculate_and_update_priority(db, disaster)
        else:
            db.commit()
            db.refresh(disaster)
        
        return disaster
    
    @staticmethod
    def verify_disaster(
        db: Session,
        disaster_id: int,
        is_verified: int,
        verifier_id: int
    ) -> Disaster:
        """
        Verify disaster (coordinator only)
        Update status ke TERVERIFIKASI
        """
        disaster = db.query(Disaster).filter(Disaster.id == disaster_id).first()
        if not disaster:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
            )
        
        disaster.is_verified = is_verified
        disaster.verified_by = verifier_id
        disaster.verified_at = datetime.now(timezone.utc)
        
        if is_verified == 1:
            disaster.status = DisasterStatus.TERVERIFIKASI
        
        db.commit()
        db.refresh(disaster)
        
        return disaster
    
    @staticmethod
    def delete_disaster(db: Session, disaster_id: int) -> bool:
        """Delete disaster (cascade delete assessments & photos)"""
        disaster = db.query(Disaster).filter(Disaster.id == disaster_id).first()
        if not disaster:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Disaster dengan ID {disaster_id} tidak ditemukan"
            )
        
        db.delete(disaster)
        db.commit()
        return True


class DisasterAssessmentService:
    """Service untuk Disaster Assessment operations"""
    
    @staticmethod
    def create_assessment(
        db: Session,
        assessment_data: DisasterAssessmentCreate,
        assessor_id: int
    ) -> DisasterAssessment:
        """Create disaster assessment (coordinator)"""
        # Check disaster exists
        disaster = db.query(Disaster).filter(Disaster.id == assessment_data.disaster_id).first()
        if not disaster:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Disaster dengan ID {assessment_data.disaster_id} tidak ditemukan"
            )
        
        assessment = DisasterAssessment(
            disaster_id=assessment_data.disaster_id,
            food_needed=assessment_data.food_needed,
            water_needed=assessment_data.water_needed,
            medicine_needed=assessment_data.medicine_needed,
            tents_needed=assessment_data.tents_needed,
            blankets_needed=assessment_data.blankets_needed,
            infrastructure_damage=assessment_data.infrastructure_damage,
            access_road_condition=assessment_data.access_road_condition,
            estimated_recovery_days=assessment_data.estimated_recovery_days,
            notes=assessment_data.notes,
            assessed_by=assessor_id,
        )
        
        db.add(assessment)
        db.commit()
        db.refresh(assessment)
        
        return assessment
    
    @staticmethod
    def update_assessment(
        db: Session,
        assessment_id: int,
        assessment_data: DisasterAssessmentUpdate
    ) -> DisasterAssessment:
        """Update disaster assessment"""
        assessment = db.query(DisasterAssessment).filter(DisasterAssessment.id == assessment_id).first()
        if not assessment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Assessment dengan ID {assessment_id} tidak ditemukan"
            )
        
        update_data = assessment_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(assessment, field, value)
        
        db.commit()
        db.refresh(assessment)
        
        return assessment
    
    @staticmethod
    def get_assessment_by_disaster(db: Session, disaster_id: int) -> List[DisasterAssessment]:
        """Get all assessments untuk disaster tertentu"""
        return db.query(DisasterAssessment).filter(
            DisasterAssessment.disaster_id == disaster_id
        ).order_by(DisasterAssessment.assessed_at.desc()).all()


class DisasterPhotoService:
    """Service untuk Disaster Photo operations"""
    
    @staticmethod
    def create_photo(
        db: Session,
        photo_data: DisasterPhotoCreate,
        uploader_id: int
    ) -> DisasterPhoto:
        """Upload disaster photo"""
        # Check disaster exists
        disaster = db.query(Disaster).filter(Disaster.id == photo_data.disaster_id).first()
        if not disaster:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Disaster dengan ID {photo_data.disaster_id} tidak ditemukan"
            )
        
        photo = DisasterPhoto(
            disaster_id=photo_data.disaster_id,
            photo_url=photo_data.photo_url,
            caption=photo_data.caption,
            uploaded_by=uploader_id,
        )
        
        db.add(photo)
        db.commit()
        db.refresh(photo)
        
        return photo
    
    @staticmethod
    def delete_photo(db: Session, photo_id: int) -> bool:
        """Delete disaster photo"""
        photo = db.query(DisasterPhoto).filter(DisasterPhoto.id == photo_id).first()
        if not photo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Photo dengan ID {photo_id} tidak ditemukan"
            )
        
        db.delete(photo)
        db.commit()
        return True
    
    @staticmethod
    def get_photos_by_disaster(db: Session, disaster_id: int) -> List[DisasterPhoto]:
        """Get all photos untuk disaster tertentu"""
        return db.query(DisasterPhoto).filter(
            DisasterPhoto.disaster_id == disaster_id
        ).order_by(DisasterPhoto.uploaded_at.desc()).all()
