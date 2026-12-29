"""
Warehouse API Router
Endpoints untuk warehouse management
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.warehouse import (
    WarehouseCreate,
    WarehouseUpdate,
    WarehouseResponse,
    WarehouseListResponse,
)
from app.services.warehouse_service import WarehouseService

router = APIRouter()


@router.post("/", response_model=WarehouseResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse(
    warehouse_data: WarehouseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["super_admin", "coordinator"]))
):
    """
    Create new warehouse (super_admin/coordinator only)
    """
    warehouse = WarehouseService.create_warehouse(db, warehouse_data)
    return warehouse


@router.get("/", response_model=WarehouseListResponse)
def list_warehouses(
    include_inactive: bool = Query(False),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    List warehouses (all authenticated users)
    """
    warehouses, total = WarehouseService.list_warehouses(db, include_inactive, skip, limit)
    
    return WarehouseListResponse(
        total=total,
        data=warehouses
    )


@router.get("/{warehouse_id}", response_model=WarehouseResponse)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get warehouse by ID"""
    warehouse = WarehouseService.get_warehouse_by_id(db, warehouse_id)
    if not warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Warehouse dengan ID {warehouse_id} tidak ditemukan"
        )
    return warehouse


@router.put("/{warehouse_id}", response_model=WarehouseResponse)
def update_warehouse(
    warehouse_id: int,
    warehouse_data: WarehouseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["super_admin", "coordinator"]))
):
    """
    Update warehouse (super_admin/coordinator only)
    """
    warehouse = WarehouseService.update_warehouse(db, warehouse_id, warehouse_data)
    return warehouse


@router.delete("/{warehouse_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(["super_admin"]))
):
    """
    Soft delete warehouse (super_admin only)
    """
    WarehouseService.delete_warehouse(db, warehouse_id)
    return None
