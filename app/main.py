# import logging
# from fastapi import FastAPI
from .routers import users, students, teachers, departments, classes, attendance, leaves
# from .db import ensure_indexes, db
# from .config import settings
# from .utils import hash_password
# import uuid
# import secrets

# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger("attendance_api")

# app = FastAPI(title="Attendance Management API")

# app.include_router(users.router)
# app.include_router(students.router)
# app.include_router(teachers.router)
# app.include_router(departments.router)
# app.include_router(classes.router)
# app.include_router(attendance.router)
# app.include_router(leaves.router)

# @app.on_event("startup")
# async def startup_event():
#     # ensure indexes
#     await ensure_indexes()
#     # create first admin if not exists
#     admin_email = settings.first_admin_email
#     admin = await db.users.find_one({"email": admin_email})
#     if not admin:
#         generated_password = secrets.token_urlsafe(10)
#         admin_doc = {
#             "_id": str(uuid.uuid4()),
#             "email": admin_email,
#             "first_name": "Admin",
#             "last_name": "",
#             "role": "admin",
#             "password": hash_password(generated_password)
#         }
#         await db.users.insert_one(admin_doc)
#         logger.info("First admin created: %s", admin_email)
#         logger.info("First admin password (copy this): %s", generated_password)
#     else:
#         logger.info("Admin user already exists: %s", admin_email)
from fastapi import FastAPI

# Import all routers
from app.routers import (
    users,
    students,
    teachers,
    departments,
    classes,
    attendance,
    leaves,
)

app = FastAPI(title="Attendance API 🚀")

# Register routers
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(teachers.router, prefix="/teachers", tags=["Teachers"])
app.include_router(departments.router, prefix="/departments", tags=["Departments"])
app.include_router(classes.router, prefix="/classes", tags=["Classes"])
app.include_router(attendance.router, prefix="/attendance", tags=["Attendance"])
app.include_router(leaves.router, prefix="/leaves", tags=["Leaves"])


@app.get("/")
def root():
    return {"message": "Attendance API is running 🚀"}

