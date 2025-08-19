from fastapi import APIRouter, Depends, HTTPException
from ..schemas import AttendanceCreate, AttendanceOut
from ..db import db
from ..auth import get_current_user, require_role
import uuid
from datetime import datetime

router = APIRouter(prefix="/attendance", tags=["attendance"])

@router.post("/", response_model=AttendanceOut)
async def mark_attendance(payload: AttendanceCreate, user=Depends(require_role("teacher"))):
    # Prevent duplicate marking for same student/class/date
    date_only = payload.date.date()
    existing = await db.attendance.find_one({
        "student_id": payload.student_id,
        "class_id": payload.class_id,
        "date": {"$gte": datetime(date_only.year, date_only.month, date_only.day)}
    })
    doc = payload.dict()
    doc["_id"] = str(uuid.uuid4())
    doc["marked_by"] = user["_id"]
    await db.attendance.insert_one(doc)
    return {"id": doc["_id"], **payload.dict()}

@router.get("/student/{student_id}", response_model=list[AttendanceOut])
async def get_student_attendance(student_id: str, user = Depends(get_current_user)):
    cursor = db.attendance.find({"student_id": student_id})
    result = []
    async for d in cursor:
        result.append({"id": d["_id"], **{k: d.get(k) for k in ["student_id","class_id","date","status","marked_by"]}})
    return result
