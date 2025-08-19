from fastapi import APIRouter, Depends, HTTPException
from ..schemas import StudentCreate, StudentOut
from ..db import db
from ..auth import get_current_user, require_role
import uuid

router = APIRouter(prefix="/students", tags=["students"])

@router.post("/", response_model=StudentOut)
async def create_student(payload: StudentCreate, user = Depends(require_role("admin"))):
    existing = await db.students.find_one({"student_id": payload.student_id})
    if existing:
        raise HTTPException(status_code=400, detail="student_id exists")
    doc = payload.dict()
    doc["_id"] = str(uuid.uuid4())
    await db.students.insert_one(doc)
    return {"id": doc["_id"], **payload.dict()}

@router.get("/", response_model=list[StudentOut])
async def list_students(skip: int = 0, limit: int = 50, user = Depends(get_current_user)):
    cursor = db.students.find().skip(skip).limit(limit)
    out = []
    async for doc in cursor:
        out.append({"id": doc["_id"], **{k: doc.get(k) for k in ["student_id","first_name","last_name","department_id","class_id"]}})
    return out

@router.get("/{student_id}", response_model=StudentOut)
async def get_student(student_id: str, user = Depends(get_current_user)):
    doc = await db.students.find_one({"student_id": student_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Not found")
    return {"id": doc["_id"], **{k: doc.get(k) for k in ["student_id","first_name","last_name","department_id","class_id"]}}
