"""
API Router untuk Delivery Management
12 endpoints lengkap untuk CRUD + lifecycle + tracking
"""
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.models.delivery import DeliveryStatus
from app.schemas.delivery import (
    DeliveryCreate, DeliveryUpdate, DeliveryResponse,
    DeliveryStopResponse, StopArrivalUpdate, StopCompletionUpdate,
    DeliveryPhotoCreate, DeliveryPhotoResponse,
    GPSTrackCreate, GPSTrackResponse,
    DeliveryStartRequest, DeliveryCompleteRequest
)
from app.services.delivery_service import DeliveryService


router = APIRouter(prefix="/api/deliveries", tags=["Deliveries"])


# ============= CRUD DELIVERIES =============

@router.post("/", response_model=DeliveryResponse, status_code=status.HTTP_201_CREATED)
def create_delivery(
    delivery_data: DeliveryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Buat delivery baru (Coordinator/Admin)
    - Delivery dengan multiple stops
    - Auto-generate delivery code: DEL-YYYY-NNN
    """
    return DeliveryService.create_delivery(db, delivery_data, current_user.id)


@router.get("/", response_model=List[DeliveryResponse])
def get_deliveries(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    status_filter: Optional[DeliveryStatus] = None,
    driver_id: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get list deliveries dengan filter
    - Filter by status (pending, in_transit, delivered, cancelled)
    - Filter by driver_id
    """
    return DeliveryService.get_deliveries(db, skip, limit, status_filter, driver_id)


@router.get("/{delivery_id}", response_model=DeliveryResponse)
def get_delivery(
    delivery_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get detail delivery by ID"""
    return DeliveryService.get_delivery_by_id(db, delivery_id)


@router.put("/{delivery_id}", response_model=DeliveryResponse)
def update_delivery(
    delivery_id: int,
    update_data: DeliveryUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update delivery info (hanya jika status masih PENDING)
    - Bisa update driver, vehicle, schedule, notes
    """
    return DeliveryService.update_delivery(db, delivery_id, update_data)


@router.delete("/{delivery_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_delivery(
    delivery_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete delivery (hanya jika status masih PENDING)"""
    DeliveryService.delete_delivery(db, delivery_id)
    return None


# ============= DELIVERY LIFECYCLE =============

@router.post("/{delivery_id}/start", response_model=DeliveryResponse)
def start_delivery(
    delivery_id: int,
    start_data: DeliveryStartRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Driver memulai delivery (berangkat dari warehouse)
    - Ubah status dari PENDING → IN_TRANSIT
    - Record GPS awal
    """
    return DeliveryService.start_delivery(db, delivery_id, start_data, current_user.id)


@router.post("/{delivery_id}/complete", response_model=DeliveryResponse)
def complete_delivery(
    delivery_id: int,
    complete_data: DeliveryCompleteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Driver menyelesaikan delivery (semua stops selesai)
    - Ubah status dari IN_TRANSIT → DELIVERED
    - Validasi semua stops sudah COMPLETED/SKIPPED
    """
    return DeliveryService.complete_delivery(db, delivery_id, complete_data, current_user.id)


# ============= STOP MANAGEMENT =============

@router.post("/stops/{stop_id}/arrive", response_model=DeliveryStopResponse)
def mark_stop_arrived(
    stop_id: int,
    arrival_data: StopArrivalUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Driver tiba di stop
    - Ubah status stop: PENDING → ARRIVED
    - Record GPS arrival
    """
    return DeliveryService.mark_stop_arrived(db, stop_id, arrival_data, current_user.id)


@router.post("/stops/{stop_id}/complete", response_model=DeliveryStopResponse)
def complete_stop(
    stop_id: int,
    completion_data: StopCompletionUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Driver menyelesaikan stop (serah terima)
    - Ubah status stop: ARRIVED → COMPLETED
    - Record penerima dan waktu
    """
    return DeliveryService.complete_stop(db, stop_id, completion_data, current_user.id)


@router.post("/stops/{stop_id}/skip", response_model=DeliveryStopResponse)
def skip_stop(
    stop_id: int,
    reason: str = Query(..., description="Alasan skip stop"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Driver skip stop (misal tidak ada yang terima)
    - Ubah status stop → SKIPPED
    """
    return DeliveryService.skip_stop(db, stop_id, reason, current_user.id)


# ============= PHOTOS & GPS TRACKING =============

@router.post("/{delivery_id}/photos", response_model=DeliveryPhotoResponse, status_code=status.HTTP_201_CREATED)
def upload_delivery_photo(
    delivery_id: int,
    photo_data: DeliveryPhotoCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Upload foto delivery (bukti terima, kondisi barang, dll)
    - Bisa link ke specific stop
    """
    return DeliveryService.add_delivery_photo(db, delivery_id, photo_data, current_user.id)


@router.get("/{delivery_id}/photos", response_model=List[DeliveryPhotoResponse])
def get_delivery_photos(
    delivery_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all photos untuk delivery"""
    return DeliveryService.get_delivery_photos(db, delivery_id)


@router.post("/{delivery_id}/gps", response_model=GPSTrackResponse, status_code=status.HTTP_201_CREATED)
def add_gps_track(
    delivery_id: int,
    gps_data: GPSTrackCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Kirim GPS tracking point (realtime tracking)
    - Driver kirim GPS setiap X detik
    - Include speed, accuracy, battery level
    """
    return DeliveryService.add_gps_track(db, delivery_id, gps_data)


@router.get("/{delivery_id}/gps", response_model=List[GPSTrackResponse])
def get_gps_tracks(
    delivery_id: int,
    limit: int = Query(1000, ge=1, le=5000),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get GPS tracks untuk delivery
    - Untuk replay route di map
    """
    return DeliveryService.get_gps_tracks(db, delivery_id, limit)
