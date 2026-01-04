from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    role = Column(String)
    base_id = Column(Integer)

class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True)
    base_id = Column(Integer)
    asset = Column(String)
    opening_balance = Column(Integer)
    closing_balance = Column(Integer)

class Purchase(Base):
    __tablename__ = "purchases"
    id = Column(Integer, primary_key=True)
    base_id = Column(Integer)
    asset = Column(String)
    quantity = Column(Integer)
    date = Column(DateTime, default=datetime.utcnow)

class Transfer(Base):
    __tablename__ = "transfers"
    id = Column(Integer, primary_key=True)
    from_base = Column(Integer)
    to_base = Column(Integer)
    asset = Column(String)
    quantity = Column(Integer)
    date = Column(DateTime, default=datetime.utcnow)

class Assignment(Base):
    __tablename__ = "assignments"
    id = Column(Integer, primary_key=True)
    base_id = Column(Integer)
    asset = Column(String)
    quantity = Column(Integer)
    personnel = Column(String)
    date = Column(DateTime, default=datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True)
    user = Column(String)
    action = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
