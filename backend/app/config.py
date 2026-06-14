import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(
    os.path.dirname(__file__)
)


class Config:

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL_PSYCOPG2"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY"
    )

    JWT_ACCESS_TOKEN_EXPIRES = 900
    JWT_REFRESH_TOKEN_EXPIRES = 2592000

    UPLOAD_FOLDER = os.path.join(
        BASE_DIR,
        "..",
        "uploads"
    )

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024