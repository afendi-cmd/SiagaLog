"""
User model for authentication and user management
"""
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.models.base import Base

class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    email_verified_at = Column(DateTime, nullable=True)
    password = Column(String(255), nullable=False)  # Hashed password
    
    # Additional fields
    role = Column(String(50), default="reporter")  # super_admin, coordinator, driver, reporter
    phone = Column(String(20), nullable=True)
    region = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships (akan diaktifkan setelah models lain dibuat)
    # disasters = relationship("Disaster", foreign_keys="Disaster.reported_by", back_populates="reporter")
    # deliveries = relationship("Delivery", foreign_keys="Delivery.driver_id", back_populates="driver")
    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"
