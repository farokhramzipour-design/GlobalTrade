from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog

class CRUDAudit:
    def create(
        self, 
        db: Session, 
        *, 
        user_id: int, 
        action: str, 
        ip_address: str, 
        device_info: str,
        details: str = None
    ) -> AuditLog:
        db_obj = AuditLog(
            user_id=user_id,
            action=action,
            ip_address=ip_address,
            device_info=device_info,
            details=details
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

audit = CRUDAudit()
