import os

class Config:
  SQLALCHEMY_DATABASE_URI = os.getenv(
    "DB_URL", "postgresql://postgres:postgres@car_rental_db:5432/car_rental_db"
  )
  SQLALCHEMY_TRACK_MODIFICATIONS = False
  SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
