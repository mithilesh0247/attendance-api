# import motor.motor_asyncio
# from .config import settings
# import logging

# logger = logging.getLogger(__name__)

# client = motor.motor_asyncio.AsyncIOMotorClient(settings.mongo_uri)
# db = client[settings.db_name]

# # create indexes if needed
# async def ensure_indexes():
#     try:
#         await db.users.create_index("email", unique=True)
#         await db.students.create_index("student_id", unique=True)
#         await db.teachers.create_index("teacher_id", unique=True)
#         logger.info("Indexes created/ensured")
#     except Exception as e:
#         logger.exception("Error creating indexes: %s", e)
from pymongo import MongoClient
from .config import settings

client = MongoClient(settings.mongo_uri)
db = client[settings.db_name]
