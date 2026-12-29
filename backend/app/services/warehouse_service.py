"""
Warehouse Service - Business logic untuk Warehouse management
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.warehouse import Warehouse
from app.schemas.warehouse import WarehouseCreate, WarehouseUpdate


class WarehouseService:
    """Service untuk Warehouse CRUD operations"""
    
    @staticmethod
    def create_warehouse(db: Session, warehouse_data: WarehouseCreate) -> Warehouse:
        """Create new warehouse"""
        # Check if name already exists
        existing = db.query(Warehouse).filter(Warehouse.name == warehouse_data.name).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Warehouse dengan nama '{warehouse_data.name}' sudah ada"
            )
        
        warehouse = Warehouse(
            name=warehouse_data.name,
            address=warehouse_data.address,
            latitude=warehouse_data.latitude,
            longitude=warehouse_data.longitude,
            contact_person=warehouse_data.contact_person,
            phone=warehouse_data.phone,
            capacity_m3=warehouse_data.capacity_m3,
        )
        
        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)
        
        return warehouse
    
    @staticmethod
    def get_warehouse_by_id(db: Session, warehouse_id: int) -> Optional[Warehouse]:
        """Get warehouse by ID"""
        return db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    
    @staticmethod
    def list_warehouses(
        db: Session,
        include_inactive: bool = False,
        skip: int = 0,
        limit: int = 100
    ) -> tuple[List[Warehouse], int]:
        """List warehouses dengan filtering"""
        query = db.query(Warehouse)
        
        if not include_inactive:
            query = query.filter(Warehouse.is_active == 1)
        
        total = query.count()
        warehouses = query.offset(skip).limit(limit).all()
        
        return warehouses, total
    
    @staticmethod
    def update_warehouse(
        db: Session,
        warehouse_id: int,
        warehouse_data: WarehouseUpdate
    ) -> Warehouse:
        """Update warehouse"""
        warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
        if not warehouse:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Warehouse dengan ID {warehouse_id} tidak ditemukan"
            )
        
        # Check name uniqueness if name is being updated
        update_data = warehouse_data.model_dump(exclude_unset=True)
        if 'name' in update_data and update_data['name'] != warehouse.name:
            existing = db.query(Warehouse).filter(
                Warehouse.name == update_data['name'],
                Warehouse.id != warehouse_id
            ).first()
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Warehouse dengan nama '{update_data['name']}' sudah ada"
                )
        
        for field, value in update_data.items():
            setattr(warehouse, field, value)
        
        db.commit()
        db.refresh(warehouse)
        
        return warehouse
    
    @staticmethod
    def delete_warehouse(db: Session, warehouse_id: int) -> bool:
        """Soft delete warehouse"""
        warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
        if not warehouse:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Warehouse dengan ID {warehouse_id} tidak ditemukan"
            )
        
        warehouse.is_active = 0
        db.commit()
        
        return True
