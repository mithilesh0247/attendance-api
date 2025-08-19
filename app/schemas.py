# from pydantic import BaseModel, EmailStr, Field
# from typing import Optional, List
# from datetime import datetime

# # User
# class UserCreate(BaseModel):
#     email: EmailStr
#     first_name: str
#     last_name: Optional[str] = None
#     password: str
#     role: str = Field(..., description="admin|teacher|student")

# class UserOut(BaseModel):
#     id: str
#     email: EmailStr
#     first_name: str
#     last_name: Optional[str]
#     role: str

# # Auth
# class Token(BaseModel):
#     access_token: str
#     token_type: str = "bearer"

# class LoginIn(BaseModel):
#     email: EmailStr
#     password: str

# # Student
# class StudentCreate(BaseModel):
#     student_id: str
#     first_name: str
#     last_name: Optional[str]
#     department_id: Optional[str]
#     class_id: Optional[str]

# class StudentOut(StudentCreate):
#     id: str

# # Teacher
# class TeacherCreate(BaseModel):
#     teacher_id: str
#     first_name: str
#     last_name: Optional[str]
#     department_id: Optional[str]

# class TeacherOut(TeacherCreate):
#     id: str

# # Department
# class DepartmentCreate(BaseModel):
#     name: str
#     code: Optional[str]

# class DepartmentOut(DepartmentCreate):
#     id: str

# # Class
# class ClassCreate(BaseModel):
#     name: str
#     code: Optional[str]
#     department_id: Optional[str]

# class ClassOut(ClassCreate):
#     id: str

# # Attendance
# class AttendanceCreate(BaseModel):
#     student_id: str
#     class_id: str
#     date: datetime
#     status: str = Field(..., description="present|absent|leave")
#     marked_by: Optional[str]

# class AttendanceOut(AttendanceCreate):
#     id: str

# # Leave Request
# class LeaveRequestCreate(BaseModel):
#     student_id: str
#     from_date: datetime
#     to_date: datetime
#     reason: Optional[str]
#     status: str = Field("pending", description="pending|approved|rejected")
#     requested_on: datetime = Field(default_factory=datetime.utcnow)

# class LeaveRequestOut(LeaveRequestCreate):
#     id: str
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime


# ================== User ==================
class UserCreate(BaseModel):
    email: EmailStr
    first_name: str
    last_name: Optional[str] = None
    password: str
    role: str = Field(..., description="admin|teacher|student")


class UserOut(BaseModel):
    id: str
    email: EmailStr
    first_name: str
    last_name: Optional[str]
    role: str


# ================== Auth ==================
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginIn(BaseModel):
    email: EmailStr
    password: str


# ================== Student ==================
class StudentCreate(BaseModel):
    student_id: str
    first_name: str
    last_name: Optional[str]
    department_id: Optional[str]
    class_id: Optional[str]


class StudentOut(StudentCreate):
    id: str


# ================== Teacher ==================
class TeacherCreate(BaseModel):
    teacher_id: str
    first_name: str
    last_name: Optional[str]
    department_id: Optional[str]


class TeacherOut(TeacherCreate):
    id: str


# ================== Department ==================
class DepartmentCreate(BaseModel):
    name: str
    code: Optional[str]


class DepartmentOut(DepartmentCreate):
    id: str


# ================== Class ==================
class ClassCreate(BaseModel):
    name: str
    code: Optional[str]
    department_id: Optional[str]


class ClassOut(ClassCreate):
    id: str


# ================== Attendance ==================
class AttendanceCreate(BaseModel):
    student_id: str
    class_id: str
    date: datetime
    status: str = Field(..., description="present|absent|leave")
    marked_by: Optional[str]


class AttendanceOut(AttendanceCreate):
    id: str


# ================== Leave Request ==================
class LeaveRequestCreate(BaseModel):
    student_id: str
    from_date: datetime
    to_date: datetime
    reason: Optional[str]
    status: str = Field("pending", description="pending|approved|rejected")
    requested_on: datetime = Field(default_factory=datetime.utcnow)


class LeaveRequestOut(LeaveRequestCreate):
    id: str
