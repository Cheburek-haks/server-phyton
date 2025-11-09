import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", "postgresql://postgres:3141@localhost:5432/phyton_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
