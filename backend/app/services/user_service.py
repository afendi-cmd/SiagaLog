"""
Business logic untuk user management
Admin/Super Admin can manage users
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from fastapi import HTTPException, status
from typing import List, Optional

from app.models.user import User, UserRole
from app.schemas.user import UserUpdate, UserRoleUpdate
from app.services.auth_service import get_password_hash


class UserService:
    """Service layer untuk operasi user management"""
    
    @staticmethod
    def get_users(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        role_filter: Optional[UserRole] = None,
        search: Optional[str] = None
    ) -> List[User]:
        """Get list users dengan filter"""
        query = db.query(User)
        
        # Filter by role
        if role_filter:
            query = query.filter(User.role == role_filter)
        
        # Search by name or email
        if search:
            search_pattern = f"%{search}%"
            query = query.filter(
                (User.name.ilike(search_pattern)) | 
                (User.email.ilike(search_pattern))
            )
        
        return query.order_by(desc(User.created_at)).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User:
        """Get user by ID"""
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User dengan ID {user_id} tidak ditemukan"
            )
        return user
    
    @staticmethod
    def update_user(
        db: Session,
        user_id: int,
        update_data: UserUpdate,
        current_user: User
    ) -> User:
        """Update user info (admin or self)"""
        user = UserService.get_user_by_id(db, user_id)
        
        # Authorization check
        # User can update self, or admin can update anyone
        is_admin = current_user.role in [UserRole.SUPER_ADMIN, UserRole.COORDINATOR]
        is_self = current_user.id == user_id
        
        if not (is_admin or is_self):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Anda tidak memiliki akses untuk update user ini"
            )
        
        # Update fields
        update_dict = update_data.model_dump(exclude_unset=True)
        
        # Hash password if provided
        if 'password' in update_dict and update_dict['password']:
            update_dict['password'] = get_password_hash(update_dict['password'])
        
        # Regular user cannot change their own role
        if 'role' in update_dict and not is_admin:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya admin yang bisa mengubah role"
            )
        
        for field, value in update_dict.items():
            if value is not None:  # Only update non-None values
                setattr(user, field, value)
        
        db.commit()
        db.refresh(user)
        
        return user
    
    @staticmethod
    def update_user_role(
        db: Session,
        user_id: int,
        role_data: UserRoleUpdate,
        current_user: User
    ) -> User:
        """Update user role (admin only)"""
        # Authorization check
        if current_user.role not in [UserRole.SUPER_ADMIN, UserRole.COORDINATOR]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya admin yang bisa mengubah role user"
            )
        
        user = UserService.get_user_by_id(db, user_id)
        
        # Cannot change own role
        if current_user.id == user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Tidak bisa mengubah role sendiri"
            )
        
        # Cannot change super_admin role (unless you are super_admin)
        if user.role == UserRole.SUPER_ADMIN and current_user.role != UserRole.SUPER_ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya super_admin yang bisa mengubah role super_admin lain"
            )
        
        user.role = role_data.role
        
        db.commit()
        db.refresh(user)
        
        return user
    
    @staticmethod
    def delete_user(
        db: Session,
        user_id: int,
        current_user: User
    ) -> bool:
        """Delete user (admin only, soft delete via is_active)"""
        # Authorization check
        if current_user.role not in [UserRole.SUPER_ADMIN, UserRole.COORDINATOR]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya admin yang bisa menghapus user"
            )
        
        user = UserService.get_user_by_id(db, user_id)
        
        # Cannot delete self
        if current_user.id == user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Tidak bisa menghapus akun sendiri"
            )
        
        # Cannot delete super_admin (unless you are super_admin)
        if user.role == UserRole.SUPER_ADMIN and current_user.role != UserRole.SUPER_ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya super_admin yang bisa menghapus super_admin lain"
            )
        
        # Soft delete (set is_active = False)
        user.is_active = False
        
        db.commit()
        
        return True
    
    @staticmethod
    def activate_user(
        db: Session,
        user_id: int,
        current_user: User
    ) -> User:
        """Activate deactivated user (admin only)"""
        # Authorization check
        if current_user.role not in [UserRole.SUPER_ADMIN, UserRole.COORDINATOR]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Hanya admin yang bisa mengaktifkan user"
            )
        
        user = UserService.get_user_by_id(db, user_id)
        
        if user.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User sudah aktif"
            )
        
        user.is_active = True
        
        db.commit()
        db.refresh(user)
        
        return user
    
    @staticmethod
    def get_user_stats(db: Session) -> dict:
        """Get user statistics"""
        total_users = db.query(User).count()
        active_users = db.query(User).filter(User.is_active == True).count()
        
        # Count by role
        reporters = db.query(User).filter(User.role == UserRole.REPORTER).count()
        coordinators = db.query(User).filter(User.role == UserRole.COORDINATOR).count()
        drivers = db.query(User).filter(User.role == UserRole.DRIVER).count()
        admins = db.query(User).filter(User.role == UserRole.SUPER_ADMIN).count()
        
        return {
            "total_users": total_users,
            "active_users": active_users,
            "inactive_users": total_users - active_users,
            "by_role": {
                "reporters": reporters,
                "coordinators": coordinators,
                "drivers": drivers,
                "super_admins": admins
            }
        }
