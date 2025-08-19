from fastapi import APIRouter, Depends, HTTPException
from ..schemas import LeaveRequestCreate, LeaveRequestOut
from ..db import db
from ..auth import get_current_user, require_role
import uuid

router = APIRouter(prefix="/leaves", tags=["leaves"])

@router.post("/", response_model=LeaveRequestOut)
async def request_leave(payload: LeaveRequestCreate, user=Depends(get_current_user)):
    doc = payload.dict()
    doc["_id"] = str(uuid.uuid4())
    await db.leaves.insert_one(doc)
    return {"id": doc["_id"], **payload.dict()}

@router.get("/", response_model=list[LeaveRequestOut])
async def list_leaves(user = Depends(require_role("teacher"))):
    cursor = db.leaves.find()
    out = []
    async for d in cursor:
        out.append({"id": d["_id"], **{k: d.get(k) for k in ["student_id","from_date","to_date","reason","status","requested_on"]}})
    return out

@router.patch("/{leave_id}/approve", response_model=LeaveRequestOut)
async def approve_leave(leave_id: str, user=Depends(require_role("teacher"))):
    res = await db.leaves.find_one_and_update({"_id": leave_id}, {"$set": {"status": "approved"}}, return_document=True)
    if not res:
        raise HTTPException(404, "Not found")
    return {"id": res["_id"], **{k: res.get(k) for k in ["student_id","from_date","to_date","reason","status","requested_on"]}}
