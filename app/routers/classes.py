# app/routers/classes.py
from fastapi import APIRouter, Depends
from ..db import db
from ..schemas import ClassCreate, ClassOut
from ..auth import get_current_user  # shim that points to utils.auth

router = APIRouter()

@router.post("/", response_model=ClassOut)
def add_class(payload: ClassCreate, _: dict = Depends(get_current_user)):
    db.classes.insert_one(payload.model_dump())
    return ClassOut(**payload.model_dump())

@router.get("/", response_model=list[ClassOut])
def list_classes(_: dict = Depends(get_current_user)):
    docs = db.classes.find({}, {"_id": 0})
    return [ClassOut(**d) for d in docs]
