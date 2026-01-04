from pydantic import BaseModel

class PurchaseSchema(BaseModel):
    base_id: int
    asset: str
    quantity: int

class TransferSchema(BaseModel):
    from_base: int
    to_base: int
    asset: str
    quantity: int

class AssignmentSchema(BaseModel):
    base_id: int
    asset: str
    quantity: int
    personnel: str
