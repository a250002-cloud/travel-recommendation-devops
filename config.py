import os

class Config:
    SECRET_KEY = 'mysecretkey123'

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root:vedika@host.docker.internal:3306/indian_tourism_devops_db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False