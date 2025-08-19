# app/routers/teachers.py
from fastapi import APIRouter, Depends
from ..db import db
from ..schemas import TeacherCreate, TeacherOut
from ..auth import get_current_user  # shim we created that points to utils.auth

router = APIRouter()

@router.post("/", response_model=TeacherOut)
def add_teacher(payload: TeacherCreate, _: dict = Depends(get_current_user)):
    db.teachers.insert_one(payload.model_dump())
    return TeacherOut(**payload.model_dump())

@router.get("/", response_model=list[TeacherOut])
def list_teachers(_: dict = Depends(get_current_user)):
    docs = db.teachers.find({}, {"_id": 0})
    return [TeacherOut(**d) for d in docs]
