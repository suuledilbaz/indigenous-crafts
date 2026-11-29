import os

SQLALCHEMY_DATABASE_URI = os.environ.get(
    "DATABASE_URL",
    "sqlite:///indigenous_crafts.db"
)

SQLALCHEMY_TRACK_MODIFICATIONS = False

SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "development-secret-key"
)
