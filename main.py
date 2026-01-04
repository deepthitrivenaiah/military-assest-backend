from fastapi import FastAPI, Depends
from database import Base, engine, SessionLocal
from models import *
from schemas import *
from rbac import require_role
from audit import log_action

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "Military Asset Management API Running"}

# ---------------- DASHBOARD ----------------
@app.get("/dashboard")
def dashboard(user=Depends(require_role(["Admin", "Commander"]))):
    return {
        "opening_balance": 500,
        "closing_balance": 620,
        "net_movement": 120,
        "assigned": 90,
        "expended": 30
    }

# ---------------- PURCHASE ----------------
@app.post("/purchase")
def purchase(data: PurchaseSchema,
             user=Depends(require_role(["Admin", "Logistics"]))):
    db = SessionLocal()
    p = Purchase(**data.dict())
    db.add(p)
    db.commit()
    log_action(user["username"], "PURCHASE")
    return {"message": "Purchase recorded"}

# ---------------- TRANSFER ----------------
@app.post("/transfer")
def transfer(data: TransferSchema,
             user=Depends(require_role(["Admin", "Logistics"]))):
    db = SessionLocal()
    t = Transfer(**data.dict())
    db.add(t)
    db.commit()
    log_action(user["username"], "TRANSFER")
    return {"message": "Transfer completed"}

# ---------------- ASSIGNMENT ----------------
@app.post("/assign")
def assign(data: AssignmentSchema,
           user=Depends(require_role(["Admin", "Commander"]))):
    db = SessionLocal()
    a = Assignment(**data.dict())
    db.add(a)
    db.commit()
    log_action(user["username"], "ASSIGNMENT")
    return {"message": "Asset assigned"}
