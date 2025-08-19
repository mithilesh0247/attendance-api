from fastapi import APIRouter, HTTPException, Depends
from ..db import db
from ..schemas import DepartmentCreate, DepartmentOut
from ..auth import get_current_user  # shim we added

router = APIRouter()

@router.post("/", response_model=DepartmentOut)
def add_department(payload: DepartmentCreate, _: dict = Depends(get_current_user)):
    if db.departments.find_one({"name": payload.name}):
        raise HTTPException(status_code=400, detail="Department already exists")
    db.departments.insert_one(payload.model_dump())
    return DepartmentOut(**payload.model_dump())

@router.get("/", response_model=list[DepartmentOut])
def list_departments(_: dict = Depends(get_current_user)):
    docs = db.departments.find({}, {"_id": 0})
    return [DepartmentOut(**d) for d in docs]
