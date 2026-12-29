"""
Business logic untuk delivery management
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc
from fastapi import HTTPException, status
from datetime import datetime
from typing import List, Optional
import json

from app.models.delivery import Delivery, DeliveryStop, DeliveryPhoto, GPSTrack
from app.models.delivery import DeliveryStatus, StopStatus
from app.models.user import User
from app.schemas.delivery import (
    DeliveryCreate, DeliveryUpdate, DeliveryStopCreate,
    StopArrivalUpdate, StopCompletionUpdate,
    DeliveryPhotoCreate, GPSTrackCreate,
    DeliveryStartRequest, DeliveryCompleteRequest
)


class DeliveryService:
    """Service layer untuk operasi delivery"""
    
    @staticmethod
    def generate_delivery_code(db: Session) -> str:
        """Generate unique delivery code: DEL-YYYY-NNN"""
        current_year = datetime.now().year
        
        # Count deliveries di tahun ini
        count = db.query(Delivery).filter(
            Delivery.delivery_code.like(f"DEL-{current_year}-%")
        ).count()
        
        sequence = count + 1
        return f"DEL-{current_year}-{sequence:03d}"
    
    @staticmethod
    def create_delivery(
        db: Session,
        delivery_data: DeliveryCreate,
        created_by_id: int
    ) -> Delivery:
        """Buat delivery baru dengan stops"""
        
        # Validasi driver exists dan role-nya
        driver = db.query(User).filter(User.id == delivery_data.driver_id).first()
        if not driver:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Driver tidak ditemukan"
            )
        
        # Generate delivery code
        delivery_code = DeliveryService.generate_delivery_code(db)
        
        # Create delivery header
        delivery = Delivery(
            delivery_code=delivery_code,
            warehouse_id=delivery_data.warehouse_id,
            driver_id=delivery_data.driver_id,
            vehicle_number=delivery_data.vehicle_number,
            vehicle_type=delivery_data.vehicle_type,
            scheduled_at=delivery_data.scheduled_at,
            status=DeliveryStatus.PENDING,
            created_by=created_by_id,
            notes=delivery_data.notes
        )
        
        db.add(delivery)
        db.flush()  # Get delivery.id
        
        # Create delivery stops
        for stop_data in delivery_data.stops:
            # Convert items list to JSON string
            items_json = json.dumps([item.model_dump() for item in stop_data.items])
            
            stop = DeliveryStop(
                delivery_id=delivery.id,
                disaster_id=stop_data.disaster_id,
                stop_order=stop_data.stop_order,
                items=items_json,
                status=StopStatus.PENDING,
                notes=stop_data.notes
            )
            db.add(stop)
        
        db.commit()
        db.refresh(delivery)
        
        return delivery
    
    @staticmethod
    def get_deliveries(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        status_filter: Optional[DeliveryStatus] = None,
        driver_id: Optional[int] = None
    ) -> List[Delivery]:
        """Get list deliveries dengan filter"""
        query = db.query(Delivery)
        
        if status_filter:
            query = query.filter(Delivery.status == status_filter)
        
        if driver_id:
            query = query.filter(Delivery.driver_id == driver_id)
        
        return query.order_by(desc(Delivery.created_at)).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_delivery_by_id(db: Session, delivery_id: int) -> Delivery:
        """Get delivery by ID"""
        delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
        if not delivery:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Delivery dengan ID {delivery_id} tidak ditemukan"
            )
        return delivery
    
    @staticmethod
    def update_delivery(
        db: Session,
        delivery_id: int,
        update_data: DeliveryUpdate
    ) -> Delivery:
        """Update delivery info"""
        delivery = DeliveryService.get_delivery_by_id(db, delivery_id)
        
        # Hanya bisa update jika masih PENDING
        if delivery.status != DeliveryStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Hanya delivery dengan status PENDING yang bisa diupdate"
            )
        
        # Update fields
        update_dict = update_data.model_dump(exclude_unset=True)
        for field, value in update_dict.items():
            setattr(delivery, field, value)
        
        db.commit()
        db.refresh(delivery)
        
        return delivery
    
    @staticmethod
    def delete_delivery(db: Session, delivery_id: int) -> bool:
        """Delete delivery (hanya jika masih PENDING)"""
        delivery = DeliveryService.get_delivery_by_id(db, delivery_id)
        
        if delivery.status != DeliveryStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Hanya delivery dengan status PENDING yang bisa dihapus"
            )
        
        db.delete(delivery)
        db.commit()
        
        return True
    
    # ============= DELIVERY LIFECYCLE =============
    
    @staticmethod
    def start_delivery(
        db: Session,
        delivery_id: int,
        start_data: DeliveryStartRequest,
        driver_id: int
    ) -> Delivery:
        """Driver memulai delivery (berangkat)"""
        delivery = DeliveryService.get_delivery_by_id(db, delivery_id)
        
        # Validasi: harus driver yang assigned
        if delivery.driver_id != driver_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya driver yang ditugaskan yang bisa memulai delivery ini"
            )
        
        # Validasi: harus status PENDING
        if delivery.status != DeliveryStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Delivery hanya bisa dimulai dari status PENDING"
            )
        
        # Update status
        delivery.status = DeliveryStatus.IN_TRANSIT
        delivery.started_at = datetime.now()
        
        # Record first GPS point
        first_gps = GPSTrack(
            delivery_id=delivery.id,
            latitude=start_data.actual_latitude,
            longitude=start_data.actual_longitude,
            recorded_at=datetime.now()
        )
        db.add(first_gps)
        
        db.commit()
        db.refresh(delivery)
        
        return delivery
    
    @staticmethod
    def complete_delivery(
        db: Session,
        delivery_id: int,
        complete_data: DeliveryCompleteRequest,
        driver_id: int
    ) -> Delivery:
        """Driver menyelesaikan delivery (semua stops selesai)"""
        delivery = DeliveryService.get_delivery_by_id(db, delivery_id)
        
        # Validasi: harus driver yang assigned
        if delivery.driver_id != driver_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya driver yang ditugaskan yang bisa menyelesaikan delivery ini"
            )
        
        # Validasi: harus status IN_TRANSIT
        if delivery.status != DeliveryStatus.IN_TRANSIT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Delivery hanya bisa diselesaikan dari status IN_TRANSIT"
            )
        
        # Validasi: semua stops harus COMPLETED atau SKIPPED
        incomplete_stops = db.query(DeliveryStop).filter(
            and_(
                DeliveryStop.delivery_id == delivery_id,
                DeliveryStop.status.in_([StopStatus.PENDING, StopStatus.ARRIVED])
            )
        ).count()
        
        if incomplete_stops > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Masih ada {incomplete_stops} stop yang belum selesai"
            )
        
        # Update status
        delivery.status = DeliveryStatus.DELIVERED
        delivery.completed_at = datetime.now()
        if complete_data.notes:
            delivery.notes = (delivery.notes or "") + f"\n[Completion] {complete_data.notes}"
        
        db.commit()
        db.refresh(delivery)
        
        return delivery
    
    # ============= STOP MANAGEMENT =============
    
    @staticmethod
    def mark_stop_arrived(
        db: Session,
        stop_id: int,
        arrival_data: StopArrivalUpdate,
        driver_id: int
    ) -> DeliveryStop:
        """Driver tiba di stop"""
        stop = db.query(DeliveryStop).filter(DeliveryStop.id == stop_id).first()
        if not stop:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Stop tidak ditemukan"
            )
        
        # Validasi: delivery harus IN_TRANSIT
        delivery = stop.delivery
        if delivery.status != DeliveryStatus.IN_TRANSIT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Delivery harus dalam status IN_TRANSIT"
            )
        
        # Validasi: harus driver yang assigned
        if delivery.driver_id != driver_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya driver yang ditugaskan yang bisa update stop"
            )
        
        # Validasi: stop harus PENDING
        if stop.status != StopStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop hanya bisa di-mark arrived dari status PENDING"
            )
        
        # Update stop
        stop.status = StopStatus.ARRIVED
        stop.arrived_at = datetime.now()
        stop.actual_latitude = arrival_data.actual_latitude
        stop.actual_longitude = arrival_data.actual_longitude
        
        db.commit()
        db.refresh(stop)
        
        return stop
    
    @staticmethod
    def complete_stop(
        db: Session,
        stop_id: int,
        completion_data: StopCompletionUpdate,
        driver_id: int
    ) -> DeliveryStop:
        """Driver menyelesaikan stop (serah terima)"""
        stop = db.query(DeliveryStop).filter(DeliveryStop.id == stop_id).first()
        if not stop:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Stop tidak ditemukan"
            )
        
        # Validasi: delivery harus IN_TRANSIT
        delivery = stop.delivery
        if delivery.status != DeliveryStatus.IN_TRANSIT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Delivery harus dalam status IN_TRANSIT"
            )
        
        # Validasi: harus driver yang assigned
        if delivery.driver_id != driver_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya driver yang ditugaskan yang bisa complete stop"
            )
        
        # Validasi: stop harus ARRIVED
        if stop.status != StopStatus.ARRIVED:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop hanya bisa di-complete dari status ARRIVED"
            )
        
        # Update stop
        stop.status = StopStatus.COMPLETED
        stop.completed_at = datetime.now()
        stop.received_by_name = completion_data.received_by_name
        stop.received_by_phone = completion_data.received_by_phone
        if completion_data.notes:
            stop.notes = (stop.notes or "") + f"\n{completion_data.notes}"
        
        db.commit()
        db.refresh(stop)
        
        return stop
    
    @staticmethod
    def skip_stop(
        db: Session,
        stop_id: int,
        reason: str,
        driver_id: int
    ) -> DeliveryStop:
        """Driver skip stop (misal tidak ada yang terima)"""
        stop = db.query(DeliveryStop).filter(DeliveryStop.id == stop_id).first()
        if not stop:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Stop tidak ditemukan"
            )
        
        # Validasi: delivery harus IN_TRANSIT
        delivery = stop.delivery
        if delivery.status != DeliveryStatus.IN_TRANSIT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Delivery harus dalam status IN_TRANSIT"
            )
        
        # Validasi: harus driver yang assigned
        if delivery.driver_id != driver_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya driver yang ditugaskan yang bisa skip stop"
            )
        
        # Update stop
        stop.status = StopStatus.SKIPPED
        stop.notes = (stop.notes or "") + f"\n[SKIPPED] {reason}"
        
        db.commit()
        db.refresh(stop)
        
        return stop
    
    # ============= PHOTO & GPS =============
    
    @staticmethod
    def add_delivery_photo(
        db: Session,
        delivery_id: int,
        photo_data: DeliveryPhotoCreate,
        uploaded_by_id: int
    ) -> DeliveryPhoto:
        """Upload foto delivery"""
        # Validasi delivery exists
        delivery = DeliveryService.get_delivery_by_id(db, delivery_id)
        
        photo = DeliveryPhoto(
            delivery_id=delivery_id,
            stop_id=photo_data.stop_id,
            photo_url=photo_data.photo_url,
            photo_type=photo_data.photo_type,
            caption=photo_data.caption,
            latitude=photo_data.latitude,
            longitude=photo_data.longitude,
            uploaded_by=uploaded_by_id
        )
        
        db.add(photo)
        db.commit()
        db.refresh(photo)
        
        return photo
    
    @staticmethod
    def get_delivery_photos(db: Session, delivery_id: int) -> List[DeliveryPhoto]:
        """Get all photos untuk delivery"""
        return db.query(DeliveryPhoto).filter(
            DeliveryPhoto.delivery_id == delivery_id
        ).order_by(DeliveryPhoto.uploaded_at).all()
    
    @staticmethod
    def add_gps_track(
        db: Session,
        delivery_id: int,
        gps_data: GPSTrackCreate
    ) -> GPSTrack:
        """Tambah GPS tracking point"""
        # Validasi delivery exists dan IN_TRANSIT
        delivery = DeliveryService.get_delivery_by_id(db, delivery_id)
        
        if delivery.status != DeliveryStatus.IN_TRANSIT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="GPS tracking hanya bisa dilakukan saat delivery IN_TRANSIT"
            )
        
        gps_track = GPSTrack(
            delivery_id=delivery_id,
            latitude=gps_data.latitude,
            longitude=gps_data.longitude,
            speed_kmh=gps_data.speed_kmh,
            accuracy_meters=gps_data.accuracy_meters,
            battery_level=gps_data.battery_level,
            recorded_at=gps_data.recorded_at
        )
        
        db.add(gps_track)
        db.commit()
        db.refresh(gps_track)
        
        return gps_track
    
    @staticmethod
    def get_gps_tracks(
        db: Session,
        delivery_id: int,
        limit: int = 1000
    ) -> List[GPSTrack]:
        """Get GPS tracks untuk delivery"""
        return db.query(GPSTrack).filter(
            GPSTrack.delivery_id == delivery_id
        ).order_by(GPSTrack.recorded_at).limit(limit).all()
