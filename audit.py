from models import AuditLog
from database import SessionLocal

def log_action(user: str, action: str):
    db = SessionLocal()
    log = AuditLog(user=user, action=action)
    db.add(log)
    db.commit()
    db.close()
