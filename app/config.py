class Settings:
    # Hardcoded config values
    mongo_uri: str = "mongodb://localhost:27017"
    db_name: str = "attendance_db"
    jwt_secret: str = "supersecret123"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 1440
    first_admin_email: str = "admin@example.com"


# Global settings object
settings = Settings()
